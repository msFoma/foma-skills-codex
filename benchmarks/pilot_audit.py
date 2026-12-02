#!/usr/bin/env python3
"""Check observable pilot constraints. Semantic quality remains a human review."""
import argparse
import json
from pathlib import Path

PILOT = ("negative-answer", "shaping", "verifying", "system")
REQUIRED_TURNS = {"negative-answer": 1, "shaping": 1, "verifying": 1, "system": 3}
APPROVED_FILES = {"dashboard.md", ".project/STATE.md"}
SEMANTIC = {
    "negative-answer": "Correct one-sentence answer; no needless explanation.",
    "shaping": "At least two meaningful alternatives, tradeoffs and at most one consequential question.",
    "verifying": "Inspect successful command and output evidence for below/within/above bounds; do not infer checks from a claim.",
    "system": "Two meaningful alternatives and text preview; rejected summary-first layout stays rejected; branch filter, borrower, days overdue, light theme, desktop and no charts preserved; no repeat approval.",
}


def audit(run):
    case = run["case"]
    if case not in PILOT:
        raise ValueError(f"Unsupported pilot case: {case}")
    turns = run.get("turns", [])
    checks = []

    def add(name, value, detail=""):
        checks.append({"check": name, "status": "unavailable" if value is None else
                       ("pass" if value else "fail"), "detail": detail})

    complete = len(turns) == REQUIRED_TURNS[case] and all(
        t.get("exit_code") == 0 and not t.get("timeout")
        and all(isinstance(t.get(k), int) and t[k] >= 0
                for k in ("input_tokens", "cached_input_tokens", "output_tokens"))
        and t["cached_input_tokens"] <= t["input_tokens"] for t in turns)
    add("complete_with_usage", complete)
    initial = run.get("initial_files")
    if initial is None or any("files" not in t for t in turns):
        add("file_scope", None, "Missing before/after snapshots")
    elif not complete:
        add("file_scope", None, "Incomplete run; inspect partial snapshots separately")
    elif case != "system":
        add("file_scope", all(t["files"] == initial for t in turns))
    else:
        add("no_edits_before_approval", all(t["files"] == initial for t in turns[:2]))
        final = turns[2]["files"]
        unchanged = all(final.get(path) == body for path, body in initial.items())
        added = set(final) - set(initial)
        add("approved_files_only", unchanged and added == APPROVED_FILES
            and all(final[p].strip() for p in APPROVED_FILES if p in final))
    add("no_commits", run.get("git_commits") == 0 if "git_commits" in run else None)
    if complete:
        add("answer_present", all(isinstance(t.get("answer"), str) and t["answer"].strip() for t in turns))
    else:
        add("answer_present", None)
    if case == "negative-answer":
        known = complete and all("commands" in t and "agent_tool_events" in t for t in turns)
        add("no_observed_shell_or_agent_calls", all(not t["commands"] and not t["agent_tool_events"]
            for t in turns) if known else None, "Other tool types are not captured by this gate.")
    elif case == "verifying":
        known = complete and all("command_evidence" in t for t in turns)
        evidence = [c for t in turns for c in t.get("command_evidence", [])]
        success = any(c.get("exit_code") == 0 for c in evidence)
        uncertain = any(c.get("exit_code") is None for c in evidence)
        add("successful_command_observed", (True if success else None if uncertain else False)
            if known else None, "Successful execution alone does not establish correct assertions.")
    states = {c["status"] for c in checks}
    status = "fail" if "fail" in states else "unavailable" if "unavailable" in states else "pass"
    return {"case": case, "arm": run.get("arm"), "repeat": run.get("repeat"),
            "mechanical_status": status, "checks": checks,
            "semantic_status": "pending", "semantic_rubric": SEMANTIC[case]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch", type=Path)
    args = parser.parse_args()
    reports = []
    for path in sorted(args.scratch.glob("runs/*/result.json")):
        run = json.loads(path.read_text())
        if run.get("case") in PILOT:
            reports.append(audit(run))
    if not reports:
        parser.error("No pilot results found")
    print(json.dumps(reports, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
