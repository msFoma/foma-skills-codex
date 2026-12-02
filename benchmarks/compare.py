#!/usr/bin/env python3
"""Aggregate a reviewed matrix of case results. Cached input is a subset of input."""
import argparse
from collections import defaultdict
import json
from pathlib import Path

FIELDS = ("input_tokens", "cached_input_tokens", "output_tokens")


def aggregate(rows):
    parent = {field: sum(turn[field] for row in rows for turn in row["turns"]) for field in FIELDS}
    child = {field: sum((row["child_usage_from_rollout"] or {}).get(field, 0) for row in rows)
             for field in FIELDS}
    return {
        "cases": len(rows),
        "parent": parent,
        "recorded_children": child,
        "input_plus_output_including_recorded_children": (
            parent["input_tokens"] + parent["output_tokens"] + child["input_tokens"] + child["output_tokens"]
        ),
        "summed_elapsed_seconds": round(sum(turn["seconds"] for row in rows for turn in row["turns"]), 3),
        "clarifications": sum(row["clarifications"] for row in rows),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("measurements", type=Path)
    args = parser.parse_args()
    rows = json.loads(args.measurements.read_text())["measurements"]
    complete = defaultdict(dict)
    for row in rows:
        if row["selected"] and row["complete"]:
            if row["arm"] in complete[row["case"]]:
                raise ValueError(f"Multiple selected attempts for {row['case']}/{row['arm']}")
            complete[row["case"]][row["arm"]] = row
    arms = sorted({row["arm"] for row in rows})
    matched = [matrix for matrix in complete.values()
               if set(matrix) == set(arms) and all(row["quality"] == "pass" for row in matrix.values())]
    print(json.dumps({arm: aggregate([matrix[arm] for matrix in matched]) for arm in arms}, indent=2))


if __name__ == "__main__":
    main()
