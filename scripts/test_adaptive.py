#!/usr/bin/env python3
"""Offline Adaptive package and project guidance checks."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from enable_adaptive import enable, RULES, START, END

ROOT = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as temp:
    home = Path(temp)
    config = home / ".codex/config.toml"
    config.parent.mkdir()
    config.write_text('[plugins."foma-skills-codex@personal-local"]\nenabled = true\n')
    cmd = [sys.executable, str(ROOT / "scripts/install_local.py"), "--adaptive", "--home", temp]
    failed = subprocess.run(cmd, capture_output=True, text=True)
    assert failed.returncode and "overlapping" in failed.stderr
    config.write_text('[plugins."foma-skills-codex@personal-local"]\nenabled = false\n')
    before = config.read_bytes()
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    target = home / ".codex/plugins/foma-skills-adaptive"
    assert "codex plugin add foma-skills-adaptive@personal-local" in result.stdout
    assert {p.parent.name for p in target.glob("skills/*/SKILL.md")} == {
        "shaping", "vision", "visualizing", "sync", "verifying"}
    assert json.loads((target / "plugin.json").read_text())["version"] == "0.6.0-experiment"
    assert json.loads((target / ".codex-plugin/plugin.json").read_text())["name"] == "foma-skills-adaptive"
    assert (target / "docs/ADAPTIVE_RULES.md").read_bytes() == RULES.read_bytes()
    assert config.read_bytes() == before
    assert subprocess.run(cmd, capture_output=True).returncode
    (target / "notes.txt").write_text("preserve")
    subprocess.run(cmd + ["--update"], check=True, capture_output=True)
    assert (target / "notes.txt").read_text() == "preserve"
    assert config.read_bytes() == before
    project = home / "project"
    project.mkdir()
    guidance = project / "AGENTS.md"
    original = b"# Existing project\nKeep CLI flags.\r\n"
    guidance.write_bytes(original)
    assert enable(project)
    result = guidance.read_bytes()
    assert result.startswith(original) and result.count(START) == result.count(END) == 1
    assert RULES.read_bytes().rstrip(b"\n") in result
    assert not enable(project) and guidance.read_bytes() == result
    guidance.write_bytes(result.replace(START, b"<!-- broken -->"))
    try:
        enable(project)
    except ValueError:
        pass
    else:
        raise AssertionError("Accepted damaged managed block")
    guidance.write_bytes(original)
    (project / "AGENTS.override.md").write_text("Override")
    try:
        enable(project)
    except ValueError:
        pass
    else:
        raise AssertionError("Accepted shadowed instructions")
    assert guidance.read_bytes() == original
print("Offline Adaptive checks passed.")
