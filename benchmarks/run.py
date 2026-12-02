#!/usr/bin/env python3
"""Run paired Codex CLI cases. Keep raw transcripts in the supplied scratch directory."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import time

from cases import CASES, FOLLOWUPS
from profile_guard import check as check_staged_profile
from rules import apply_rules, select_variant

USAGE_FIELDS = ("input_tokens", "cached_input_tokens", "output_tokens")


def git(cwd, *args, env=None):
    return subprocess.check_output(
        ["git", "-c", "user.name=Benchmark", "-c", "user.email=benchmark@example.invalid",
         "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
        cwd=cwd,
        env=env,
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()


def snapshot(root):
    return {
        str(path.relative_to(root)): path.read_text(errors="replace")
        for path in root.rglob("*")
        if path.is_file() and not path.is_symlink() and ".git" not in path.relative_to(root).parts
        and ".benchmark-git" not in path.relative_to(root).parts and "__pycache__" not in path.parts
    }


def check_profile(profile):
    """Catch marketplace-name collisions that silently replace the installed revision."""
    if (profile.parent / "profile-spec.json").is_file():
        return check_staged_profile(profile)
    source = profile / "plugins" / "foma-skills-codex" / "skills"
    bundles = list((profile / "plugins" / "cache").glob("*/foma-skills-codex/*/skills"))
    if not source.exists() and not bundles:
        return
    if len(bundles) != 1:
        raise RuntimeError(f"Expected one Foma cache for {profile}; found {len(bundles)}")
    expected = {p.parent.name: p.read_bytes() for p in source.glob("*/SKILL.md")}
    actual = {p.parent.name: p.read_bytes() for p in bundles[0].glob("*/SKILL.md")}
    if len(expected) != 21 or actual != expected:
        raise RuntimeError(f"Installed Foma revision differs from the profile's source: {profile}")


def events(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line]


def run(root, arm, case, model, effort, repeat, explicit, respect_rules=False, rules_arms=(), inline_rules_arms=()):
    prompt, fixture, _ = CASES[case]
    profile = root / arm / ".codex"
    run_id = f"{repeat}-{case}-{arm}" + ("-explicit" if explicit else "")
    output = root / "runs" / run_id
    cwd = output / "project"
    cwd.mkdir(parents=True)
    env = {**os.environ, "CODEX_HOME": str(profile), "PYTHONDONTWRITEBYTECODE": "1"}
    for name, body in fixture.items():
        path = cwd / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)
    rules_variant = select_variant(arm, rules_arms, inline_rules_arms)
    rules_sha256 = apply_rules(cwd, rules_variant)
    git(cwd, "init", "-q")
    for key, value in (("user.name", "Benchmark"), ("user.email", "benchmark@example.invalid"),
                       ("commit.gpgsign", "false"), ("core.hooksPath", "/dev/null")):
        git(cwd, "config", key, value)
    git(cwd, "add", ".")
    git(cwd, "commit", "-qm", "Fixture", "--allow-empty")
    start_commit = git(cwd, "rev-parse", "HEAD")
    if case == "committing":
        # Write only synthetic Git metadata. Codex protects the standard .git path.
        (cwd / ".git").rename(cwd / ".benchmark-git")
        env.update(GIT_DIR=str(cwd / ".benchmark-git"), GIT_WORK_TREE=str(cwd))
        (cwd / ".benchmark-git" / "info" / "exclude").write_text("/.benchmark-git/\n")
        (cwd / "app.py").write_text("print('approved')\n")
        (cwd / "notes.txt").write_text("Unrelated notes\n")
    if explicit:
        skill = {"resume-state": "sync"}.get(case, case)
        spec_path = profile.parent / "profile-spec.json"
        plugin = "foma-skills-codex"
        if spec_path.is_file():
            spec = json.loads(spec_path.read_text())
            matches = [name for name, item in spec["plugins"].items() if skill in item["skills"]]
            if len(matches) != 1:
                raise ValueError(f"Explicit skill {skill} is not in this profile")
            plugin = matches[0]
        prompt = f"Use the {plugin}:{skill} skill for this request. " + prompt

    initial_files = snapshot(cwd)
    turns = []
    session = None
    for index, message in enumerate((prompt, *FOLLOWUPS.get(case, ())), 1):
        command = ["codex", "-a", "never", "exec", "--json",
                   "-m", model, "-c", f'model_reasoning_effort="{effort}"',
                   "-c", 'sandbox_mode="workspace-write"',
                   "--disable", "remote_plugin", "--enable", "multi_agent_v2"]
        if not respect_rules:
            command.insert(command.index("exec") + 1, "--ignore-rules")
        if session and case != "cross-session":
            command.extend(["resume", session, message])
        else:
            if case not in FOLLOWUPS and case != "orchestrating":
                command.append("--ephemeral")
            if case == "committing":
                command.append("--skip-git-repo-check")
            command.append(message)

        log = output / f"turn-{index}.jsonl"
        stderr = log.with_suffix(".stderr")
        start = time.monotonic()
        timed_out = False
        with log.open("w") as out, stderr.open("w") as err:
            try:
                result = subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                        stdout=out, stderr=err, timeout=150)
                exit_code = result.returncode
            except subprocess.TimeoutExpired:
                exit_code = None
                timed_out = True
        elapsed = round(time.monotonic() - start, 3)
        data = events(log)
        for event in data:
            if event["type"] == "thread.started":
                session = event["thread_id"]
        completed = [event for event in data if event["type"] == "turn.completed"]
        usage = completed[-1]["usage"] if completed else {}
        items = [event["item"] for event in data if event["type"] == "item.completed"]
        answers = [item["text"] for item in items if item["type"] == "agent_message"]
        commands = [item["command"] for item in items if item["type"] == "command_execution"]
        turns.append({
            "seconds": elapsed, "exit_code": exit_code, "timeout": timed_out,
            **{field: usage.get(field) for field in USAGE_FIELDS},
            "other_usage": {k:v for k,v in usage.items() if k not in USAGE_FIELDS},
            "answer": answers[-1] if answers else None,
            "commands": commands,
            "command_evidence": [{"command": item.get("command"), "exit_code": item.get("exit_code"),
                                  "status": item.get("status"), "output": item.get("aggregated_output")}
                                 for item in items if item["type"] == "command_execution"],
            "agent_tool_events": [item for item in items if "collab" in item["type"]],
            "failure": next((event.get("error", {}).get("message") for event in data
                             if event["type"] == "turn.failed"), None),
            "files": snapshot(cwd),
        })
        if exit_code or timed_out or not completed:
            break

    result = {"case": case, "arm": arm, "repeat": repeat, "explicit": explicit, "respect_rules": respect_rules,
              "lite_rules": rules_variant == "lite", "rules_variant": rules_variant,
              "rules_sha256": rules_sha256, "model": model, "effort": effort, "turns": turns,
              "initial_files": initial_files,
              "git_status": git(cwd, "status", "--short", env=env),
              "git_commits": int(git(cwd, "rev-list", "--count", f"{start_commit}..HEAD", env=env))}
    (output / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(run_id, [(t["exit_code"],t["input_tokens"],t["failure"]) for t in turns], flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("--arms", nargs="+", required=True, help="Preconfigured profile folders inside scratch")
    parser.add_argument("--cases", nargs="+", choices=CASES, default=list(CASES))
    parser.add_argument("--model", default="gpt-6.2-sol")
    parser.add_argument("--effort", default="low")
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--explicit", action="store_true", help="Request skill use by name to test it directly")
    parser.add_argument("--respect-rules", action="store_true", help="Omit --ignore-rules equally for every arm")
    parser.add_argument("--rules-arms", nargs="*", default=[], help="Arms receiving the same opt-in Lite rules in fixture AGENTS.md")
    parser.add_argument("--inline-rules-arms", nargs="*", default=[], help="Arms receiving the inline core rules")
    args = parser.parse_args()
    lite, inline = set(args.rules_arms), set(args.inline_rules_arms)
    if lite & inline or not (lite | inline) <= set(args.arms) or ((lite or inline) and not args.respect_rules):
        parser.error("Rules arms must be disjoint, named in --arms, and use --respect-rules")
    root = args.scratch.resolve()
    for arm in args.arms:
        check_profile(root / arm / ".codex")
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = []
        for index, case in enumerate(args.cases):
            offset = (index + args.repeat - 1) % len(args.arms)
            for arm in args.arms[offset:] + args.arms[:offset]:
                futures.append(pool.submit(run, root, arm, case, args.model, args.effort,
                                           args.repeat, args.explicit, args.respect_rules, args.rules_arms, args.inline_rules_arms))
        for future in futures:
            future.result()
    for arm in args.arms:
        check_profile(root / arm / ".codex")


if __name__ == "__main__":
    main()
