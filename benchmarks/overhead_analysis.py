#!/usr/bin/env python3
"""Descriptive analysis of paired historical runs; never estimate new runtime usage."""
import argparse
import json
from pathlib import Path

ARMS = ("clean", "alpha", "optimized")


def usage(row):
    turns = row["turns"]
    child = row.get("child_usage_from_rollout")
    result = {
        "input": sum(t["input_tokens"] for t in turns),
        "cached": sum(t["cached_input_tokens"] for t in turns),
        "output": sum(t["output_tokens"] for t in turns),
        "child": (child["input_tokens"] + child["output_tokens"]) if child else 0,
        "child_cached": child["cached_input_tokens"] if child else 0,
        "commands": sum(t["command_count"] for t in turns),
    }
    result["total"] = result["input"] + result["output"] + result["child"]
    return result


def analyze(data):
    complete = {}
    for row in data["measurements"]:
        if row["selected"] and row["complete"] and row["arm"] in ARMS:
            key = row["case"], row["arm"]
            if key in complete:
                raise ValueError(f"Duplicate selected case and arm: {key}")
            complete[key] = row
    cases = sorted({case for case, _ in complete
                    if all((case, arm) in complete for arm in ARMS)})
    pairs = [(case, usage(complete[case, "clean"]), usage(complete[case, "alpha"]))
             for case in cases]
    totals = {}
    for arm in ARMS:
        values = [usage(complete[case, arm]) for case in cases]
        totals[arm] = {key: sum(v[key] for v in values)
                       for key in ("input", "cached", "output", "child",
                                   "child_cached", "commands", "total")}
    groups = {}
    for label, relation in (("more", lambda a,b: a>b), ("same", lambda a,b: a==b),
                            ("fewer", lambda a,b: a<b)):
        group = [(case, a, b) for case,a,b in pairs if relation(b["commands"], a["commands"])]
        groups[label] = {"cases": len(group),
                         "token_delta": sum(b["total"]-a["total"] for _,a,b in group),
                         "command_delta": sum(b["commands"]-a["commands"] for _,a,b in group)}
    same_quality = [(case,a,b) for case,a,b in pairs
                    if complete[case,"clean"]["quality"] == complete[case,"alpha"]["quality"]]
    return {"matched_cases":len(cases), "totals":totals, "command_groups":groups,
            "equal_rubric_quality":{"cases":len(same_quality),
                                    "token_delta":sum(b["total"]-a["total"] for _,a,b in same_quality),
                                    "clean_tokens":sum(a["total"] for _,a,_ in same_quality)},
            "cache_sensitivity":[{"cached_weight":w,
                                  **{arm: round(t["total"]-(1-w)*(t["cached"]+t["child_cached"]))
                                     for arm,t in totals.items()}}
                                  for w in (0,0.1,0.25,1)],
            "notes":["Command counts are not model-call counts; association is not causation.",
                     "Cache sensitivity is a hypothetical weighted token index, not billing or quota.",
                     "Only recorded child usage is included; missing child usage is not proof of zero cost.",
                     "Quality ratings are historical, manual and unblinded."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("matrix", type=Path)
    parser.add_argument("--check-historical", action="store_true")
    args = parser.parse_args()
    data = analyze(json.loads(args.matrix.read_text()))
    if args.check_historical:
        assert data["matched_cases"] == 27
        assert data["totals"]["clean"]["total"] == 1707538
        assert data["totals"]["alpha"]["total"] == 2054267
        assert data["totals"]["optimized"]["total"] == 2180108
        assert data["command_groups"]["more"]["token_delta"] == 295013
        assert sum(g["token_delta"] for g in data["command_groups"].values()) == 346729
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
