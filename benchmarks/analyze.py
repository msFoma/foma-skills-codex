#!/usr/bin/env python3
"""Validate a reviewed benchmark matrix and summarize matched case/arm pairs.

Cached input is a subset of input and is reported as a share, not added to cost.
Total cost is parent input + parent output + recorded child input + child output.
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path
import statistics

FIELDS = ("input_tokens", "cached_input_tokens", "output_tokens")


def load(path):
    data = json.loads(Path(path).read_text())
    rows = data["measurements"]
    selected = [row for row in rows if row.get("selected") and row.get("complete")]
    by_case = defaultdict(dict)
    for row in selected:
        key = (row["case"], row["arm"])
        if row["arm"] in by_case[row["case"]]:
            raise ValueError(f"Multiple selected attempts for {key}")
        by_case[row["case"]][row["arm"]] = row
    arms = sorted({row["arm"] for row in selected})
    matched = sorted(case for case, matrix in by_case.items() if set(matrix) == set(arms))
    return data, rows, by_case, arms, matched


def validate(rows):
    problems = []
    for row in rows:
        if not row.get("selected"):
            continue
        turns = row.get("turns") or []
        if row.get("complete") and not turns:
            problems.append(f"{row['case']}/{row['arm']}: selected complete row has no turns")
        for turn in turns:
            for field in FIELDS:
                value = turn.get(field)
                if value is not None and (not isinstance(value, int) or value < 0):
                    problems.append(f"{row['case']}/{row['arm']}: invalid {field}")
            if turn.get("cached_input_tokens") is not None and turn.get("input_tokens") is not None:
                if turn["cached_input_tokens"] > turn["input_tokens"]:
                    problems.append(f"{row['case']}/{row['arm']}: cached input exceeds input")
        if row.get("complete") and row.get("quality") not in ("pass", "fail"):
            problems.append(f"{row['case']}/{row['arm']}: complete selected row has no quality")
    return problems


def aggregate(cases, by_case, arms):
    result = {}
    for arm in arms:
        rows = [by_case[case][arm] for case in cases]
        turns = [turn for row in rows for turn in row["turns"]]
        child = [row.get("child_usage_from_rollout") or {} for row in rows]
        parent_input = sum(turn.get("input_tokens") or 0 for turn in turns)
        parent_output = sum(turn.get("output_tokens") or 0 for turn in turns)
        cached = sum(turn.get("cached_input_tokens") or 0 for turn in turns)
        child_input = sum(value.get("input_tokens") or 0 for value in child)
        child_output = sum(value.get("output_tokens") or 0 for value in child)
        seconds = [turn.get("seconds") or 0 for turn in turns]
        result[arm] = {
            "cases": len(rows),
            "parent_input_tokens": parent_input,
            "cached_input_tokens": cached,
            "cached_share": round(cached / parent_input, 4) if parent_input else None,
            "parent_output_tokens": parent_output,
            "child_input_tokens": child_input,
            "child_output_tokens": child_output,
            "child_threads": sum(value.get("threads") or 0 for value in child),
            "total_tokens": parent_input + parent_output + child_input + child_output,
            "elapsed_seconds": round(sum(seconds), 3),
            "turn_seconds_median": round(statistics.median(seconds), 3) if seconds else None,
            "clarifications": sum(row.get("clarifications") or 0 for row in rows),
            "approval_requests": sum(row.get("approval_requests") or 0 for row in rows),
            "repeat_approvals": sum(row.get("repeat_approvals") or 0 for row in rows),
            "quality": dict(
                pass_=sum(row["quality"] == "pass" for row in rows),
                fail=sum(row["quality"] == "fail" for row in rows),
            ),
        }
    return result


def table(header, rows):
    widths = [len(str(cell)) for cell in header]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(str(cell)))
    lines = ["| " + " | ".join(str(cell).ljust(widths[index]) for index, cell in enumerate(header)) + " |"]
    lines.append("|" + "|".join("-" * (width + 2) for width in widths) + "|")
    for row in rows:
        lines.append("| " + " | ".join(str(cell).ljust(widths[index]) for index, cell in enumerate(row)) + " |")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--check", action="store_true", help="Exit non-zero on validation problems")
    parser.add_argument("--json", action="store_true", help="Print machine-readable summary")
    parser.add_argument("--markdown", action="store_true", help="Print Markdown tables")
    args = parser.parse_args()
    data, rows, by_case, arms, matched = load(args.results)
    problems = validate(rows)
    summary = {
        "model": data.get("model"),
        "effort": data.get("effort"),
        "matched_cases": len(matched),
        "cases": matched,
        "arms": aggregate(matched, by_case, arms),
    }
    if args.json:
        print(json.dumps(summary, indent=2))
    elif args.markdown:
        print(f"Matched cases: {len(matched)}; arms: {', '.join(arms)}\n")
        header = ["arm", "cases", "parent input", "cached", "parent output", "child input",
                  "child output", "total", "seconds", "clar.", "approvals", "pass/fail"]
        totals = []
        for arm in arms:
            value = summary["arms"][arm]
            totals.append([arm, value["cases"], f"{value['parent_input_tokens']:,}",
                           f"{value['cached_share']:.1%}" if value["cached_share"] is not None else "-",
                           f"{value['parent_output_tokens']:,}", f"{value['child_input_tokens']:,}",
                           f"{value['child_output_tokens']:,}", f"{value['total_tokens']:,}",
                           f"{value['elapsed_seconds']:.1f}", value["clarifications"],
                           value["approval_requests"], f"{value['quality']['pass_']}/{value['quality']['fail']}"])
        print(table(header, totals))
        print("\nPer-case total tokens (parent plus recorded children):\n")
        header = ["case"] + arms
        body = []
        for case in matched:
            values = []
            for arm in arms:
                row = by_case[case][arm]
                child = row.get("child_usage_from_rollout") or {}
                total = (sum((turn.get("input_tokens") or 0) + (turn.get("output_tokens") or 0)
                             for turn in row["turns"])
                         + (child.get("input_tokens") or 0) + (child.get("output_tokens") or 0))
                values.append(f"{total:,}")
            body.append([case] + values)
        print(table(header, body))
    else:
        print(json.dumps({"matched_cases": len(matched), "arms": summary["arms"]}, indent=2))
    if problems:
        for problem in problems:
            print("ERROR:", problem)
        if args.check:
            raise SystemExit(1)
    elif args.check:
        print("Validation passed.")


if __name__ == "__main__":
    main()
