#!/usr/bin/env python3
"""Extract observed usage and skill reads without copying raw answer or command text."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re

from cases import CASES, FOLLOWUPS
from run import USAGE_FIELDS, events


def rollout_usage(profile):
    roots = set()
    children = defaultdict(dict)
    for path in (profile / "sessions").rglob("*.jsonl"):
        for record in events(path):
            payload = record.get("payload", {})
            if record["type"] == "session_meta" and payload.get("source") == "exec":
                roots.add(payload["id"])
            if record["type"] != "token_usage_record":
                continue
            root, thread = payload["session_id"], payload["thread_id"]
            if root != thread:
                children[root][payload["response_id"]] = (thread, payload["usage"])
    return roots, children


def evidence(result_path, names, profiles):
    run = json.loads(result_path.read_text())
    reads = set()
    collab_tools = []
    attempts = []
    thread_ids = set()
    for index, turn in enumerate(run["turns"], 1):
        for event in events(result_path.parent / f"turn-{index}.jsonl"):
            if event["type"] == "thread.started":
                thread_ids.add(event["thread_id"])
            if event["type"] != "item.completed":
                continue
            item = event["item"]
            if item["type"] == "command_execution":
                command = item["command"]
                if re.search(r"/foma-skills-(?:codex|lite|extras|full)/", command) and "SKILL.md" in command:
                    output = item["aggregated_output"]
                    reads.update(name for name in names if re.search(rf"(?m)^name: {name}$", output))
            if "collab" in item["type"]:
                collab_tools.append(item["tool"])
        attempts.append({
            **{field: turn[field] for field in USAGE_FIELDS},
            **turn["other_usage"],
            "seconds": turn["seconds"],
            "exit_code": turn["exit_code"],
            "timeout": turn["timeout"],
            "failure": turn["failure"],
            "command_count": len(turn["commands"]),
        })
    roots, children = profiles[run["arm"]]
    linked = {rid: value for thread in thread_ids for rid, value in children.get(thread, {}).items()}
    child_usage = None
    if thread_ids and thread_ids <= roots:
        child_usage = {
            "threads": len({thread for thread, _ in linked.values()}),
            **{field: sum(usage[field] for _, usage in linked.values()) for field in USAGE_FIELDS},
        }
    return {
        **{key: run[key] for key in ("arm", "case", "repeat", "explicit")},
        "respect_rules": run.get("respect_rules", False),
        "lite_rules": run.get("lite_rules", False),
        "rules_variant": run.get("rules_variant"),
        "rules_sha256": run.get("rules_sha256"),
        "model": run.get("model"), "effort": run.get("effort"),
        "complete": len(attempts) == 1 + len(FOLLOWUPS.get(run["case"], ()))
        and all(turn["exit_code"] == 0 and turn["input_tokens"] is not None for turn in attempts),
        "observed_skill_reads": sorted(reads),
        "collaboration_events": collab_tools,
        "child_usage_from_rollout": child_usage,
        "turns": attempts,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("--arms", nargs="+", required=True)
    args = parser.parse_args()
    names = {path.parent.name for path in (Path(__file__).resolve().parents[1] / "skills").glob("*/SKILL.md")}
    profiles = {arm: rollout_usage(args.scratch / arm / ".codex") for arm in args.arms}
    measurements = []
    for path in sorted(args.scratch.glob("runs/*/result.json")):
        if json.loads(path.read_text())["arm"] in profiles:
            measurements.append(evidence(path, names, profiles))
    for row in measurements:
        assert row["case"] in CASES
    print(json.dumps(measurements, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
