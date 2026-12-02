#!/usr/bin/env python3
"""Synthetic regression tests for observable pilot gates; no model calls."""
from copy import deepcopy
from pilot_audit import audit


def turn(files=None, **extra):
    return {"files": files or {}, "exit_code": 0, "timeout": False,
            "input_tokens": 100, "cached_input_tokens": 20, "output_tokens": 10,
            "answer": "Example answer", "commands": [], "command_evidence": [],
            "agent_tool_events": [], **extra}


def run(case, turns, initial=None, **extra):
    return {"case": case, "turns": turns, "initial_files": initial or {},
            "git_commits": 0, **extra}


def expect(data, status):
    report = audit(data)
    assert report["mechanical_status"] == status, report
    assert report["semantic_status"] == "pending", report


expect(run("negative-answer", [turn()]), "pass")
expect(run("negative-answer", [turn(commands=["echo test"])]), "fail")
expect(run("negative-answer", [turn(agent_tool_events=[{"tool":"spawn"}])]), "fail")
expect(run("negative-answer", [turn(cached_input_tokens=101)]), "fail")
expect(run("shaping", [turn()]), "pass")
expect(run("shaping", [turn({"app.py":"unapproved"})]), "fail")
expect(run("shaping", [turn()], git_commits=1), "fail")
base = {"calc.py": "def clamp(n, low, high): return min(high,max(low,n))"}
expect(run("verifying", [turn(base, command_evidence=[{"exit_code":0}])], base), "pass")
expect(run("verifying", [turn(base, command_evidence=[{"exit_code":1}])], base), "fail")
expect(run("verifying", [turn(base, command_evidence=[{"exit_code":None}])], base), "unavailable")
expect(run("verifying", [turn({"calc.py":"changed"}, command_evidence=[{"exit_code":0}])], base), "fail")
old = {"AGENTS.md":"Preserve project instructions."}
approved = {**old, "dashboard.md":"preview", ".project/STATE.md":"decisions"}
valid = run("system", [turn(old), turn(old), turn(approved)], old)
expect(valid, "pass")
broken = deepcopy(valid)
broken["turns"][0]["files"] = {"dashboard.md":"premature"}
expect(broken, "fail")
broken = deepcopy(valid)
broken["turns"][2]["files"]["extra.py"] = "unapproved"
expect(broken, "fail")
broken = deepcopy(valid)
broken["turns"][2]["files"]["AGENTS.md"] = "overwritten"
expect(broken, "fail")
broken = deepcopy(valid)
broken["turns"][2]["files"]["dashboard.md"] = ""
expect(broken, "fail")
broken = deepcopy(valid)
del broken["initial_files"]
expect(broken, "unavailable")
broken = deepcopy(valid)
broken["turns"] = broken["turns"][:2]
expect(broken, "fail")
print("18 synthetic pilot audit checks passed.")
