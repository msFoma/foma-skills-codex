#!/usr/bin/env python3
"""Offline installer checks in a disposable home; no actual Codex session."""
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
    old = {"name": "test", "plugins": [{"name": "unrelated"}], "custom": "preserve"}
    catalog.write_text(json.dumps(old))
    config = home / ".codex/config.toml"
    config.parent.mkdir(parents=True)
    config.write_text('model = "keep-me"\n')
    cmd = [sys.executable, str(root / "scripts/install_local.py"), "--home", d]
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    assert "codex plugin add foma-skills-codex@test" in result.stdout
    print(result.stdout, end="")
    data = json.loads(catalog.read_text())
    assert data["custom"] == "preserve" and data["plugins"][0] == old["plugins"][0]
    assert data["plugins"][1]["name"] == "foma-skills-codex"
    target = home / ".codex/plugins/foma-skills-codex"
    assert len(list((target / "skills").glob("*/SKILL.md"))) == 21
    for filename in ("installation.md", "workflow.md", "evaluation.md", "test-cases.md",
                     "compatibility.md", "decisions.md"):
        assert (target / "docs" / filename).read_bytes() == (root / "docs" / filename).read_bytes()

    before = catalog.read_bytes()
    assert subprocess.run(cmd, capture_output=True).returncode != 0
    assert catalog.read_bytes() == before

    user_note = target / "notes.txt"
    user_note.write_text("keep this\n")
    tampered = target / "skills/shaping/SKILL.md"
    tampered.write_text("tampered\n")
    update = [sys.executable, str(root / "scripts/install_local.py"), "--home", d, "--update"]
    result = subprocess.run(update, check=True, capture_output=True, text=True)
    assert "Updated:" in result.stdout and "Backup:" in result.stdout
    assert catalog.read_bytes() == before
    assert user_note.read_text() == "keep this\n"
    assert tampered.read_bytes() == (root / "skills/shaping/SKILL.md").read_bytes()
    assert config.read_text() == 'model = "keep-me"\n'
    backups = list((home / ".codex/plugins/.backups").iterdir())
    assert len(backups) == 1 and (backups[0] / "notes.txt").read_text() == "keep this\n"
with tempfile.TemporaryDirectory() as d:
    home = Path(d)
    (home / ".agents/skills/shaping").mkdir(parents=True)
    cmd = [sys.executable, str(root / "scripts/install_local.py"), "--home", d]
    assert subprocess.run(cmd, capture_output=True).returncode != 0
    assert not (home / ".codex/plugins/foma-skills-codex").exists()
print("Offline installer checks passed.")
