#!/usr/bin/env python3
"""Register the reviewed local package in a personal Codex marketplace."""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "foma-skills-codex"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--home", type=Path, default=Path.home(), help="Home directory; use a temporary home for tests")
args = parser.parse_args()
home = args.home.expanduser().resolve()
target = home / ".codex/plugins" / NAME
catalog = home / ".agents/plugins/marketplace.json"
entry = {
    "name": NAME,
    "source": {"source": "local", "path": "./.codex/plugins/" + NAME},
    "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
    "category": "Productivity",
}
subprocess.run([sys.executable, str(ROOT / "scripts/validate.py")], check=True)

if catalog.is_symlink() or target.is_symlink():
    sys.exit("Refusing to overwrite symlinks.")
if catalog.exists():
    data = json.loads(catalog.read_text(encoding="utf-8"))
else:
    data = {"name": "personal-local", "interface": {"displayName": "Personal local plugins"}, "plugins": []}
if not isinstance(data, dict) or not isinstance(data.get("name"), str) or not isinstance(data.get("plugins"), list):
    sys.exit("Existing marketplace has an unexpected format; no files changed.")
if any(not isinstance(p, dict) for p in data["plugins"]):
    sys.exit("Unexpected marketplace entry; no files changed.")
existing = [p for p in data["plugins"] if p.get("name") == NAME]
if existing and existing != [entry]:
    sys.exit("Conflicting marketplace entry; resolve it manually.")
if target.exists():
    sys.exit("Plugin directory already exists; no files overwritten. Use a fresh test home or review the existing installation.")
manual = home / ".agents/skills"
overlap = [p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and ((manual / p.name).exists() or (manual / p.name).is_symlink())]
if overlap:
    sys.exit("Manual skills with the same names exist: " + ", ".join(sorted(overlap)) + ". Resolve duplicates before installing.")
if not existing:
    data["plugins"].append(entry)

target.parent.mkdir(parents=True, exist_ok=True)
catalog.parent.mkdir(parents=True, exist_ok=True)
created = False
tmp = None
try:
    target.mkdir()
    created = True
    for name in ("skills", ".codex-plugin"):
        shutil.copytree(ROOT / name, target / name)
    for name in ("plugin.json", "README.md"):
        shutil.copy2(ROOT / name, target / name)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=catalog.parent, delete=False) as f:
        tmp = Path(f.name)
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    tmp.replace(catalog)
except Exception:
    if tmp is not None and tmp.exists():
        tmp.unlink()
    if created:
        shutil.rmtree(target)
    raise
print("Registered:", target)
print("Restart Codex desktop, open Plugins, select the local marketplace and install the plugin.")
print("Project AGENTS.md defaults are not installed automatically.")
