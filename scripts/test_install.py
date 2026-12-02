#!/usr/bin/env python3
"""Offline installer test in a disposable home; no actual Codex session."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
    home = Path(d)
    catalog = home / ".agents/plugins/marketplace.json"
    catalog.parent.mkdir(parents=True)
    old = {"name":"test", "plugins":[{"name":"unrelated"}], "custom":"preserve"}
    catalog.write_text(json.dumps(old))
    cmd = [sys.executable, str(root / "scripts/install_local.py"), "--home", d]
    subprocess.run(cmd, check=True)
    data = json.loads(catalog.read_text())
    assert data["custom"] == "preserve" and data["plugins"][0] == old["plugins"][0]
    assert data["plugins"][1]["name"] == "foma-skills-codex"
    target = home / ".codex/plugins/foma-skills-codex"
    assert len(list((target / "skills").glob("*/SKILL.md"))) == 21
    before = catalog.read_bytes()
    assert subprocess.run(cmd, capture_output=True).returncode != 0
    assert catalog.read_bytes() == before
with tempfile.TemporaryDirectory() as d:
    home = Path(d)
    (home / ".agents/skills/shaping").mkdir(parents=True)
    cmd = [sys.executable, str(root / "scripts/install_local.py"), "--home", d]
    assert subprocess.run(cmd, capture_output=True).returncode != 0
    assert not (home / ".codex/plugins/foma-skills-codex").exists()
print("Offline installer checks passed.")
