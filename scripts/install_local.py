#!/usr/bin/env python3
"""Register or update the reviewed local package in a personal Codex marketplace."""
import argparse
import json
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "foma-skills-codex"
MANAGED = ("skills", ".codex-plugin", "docs", "plugin.json", "README.md")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--home", type=Path, default=Path.home(), help="Home directory; use a temporary home for tests")
parser.add_argument("--update", action="store_true", help="Replace the managed files of an existing installation")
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
if target.exists() and not args.update:
    sys.exit("Plugin directory already exists; no files overwritten. Use --update or review the existing installation.")
if target.exists():
    try:
        installed = json.loads((target / "plugin.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        sys.exit(f"Existing installation has no readable plugin.json: {exc}")
    if installed.get("name") != NAME:
        sys.exit("Existing directory is not this plugin; no files changed.")
manual = home / ".agents/skills"
overlap = [p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and ((manual / p.name).exists() or (manual / p.name).is_symlink())]
if overlap:
    sys.exit("Manual skills with the same names exist: " + ", ".join(sorted(overlap)) + ". Resolve duplicates before installing.")
if not existing:
    data["plugins"].append(entry)

target.parent.mkdir(parents=True, exist_ok=True)
catalog.parent.mkdir(parents=True, exist_ok=True)
backup = None
created = False
tmp = None


def copy_package(destination):
    for name in ("skills", ".codex-plugin", "docs"):
        shutil.copytree(ROOT / name, destination / name)
    for name in ("plugin.json", "README.md"):
        shutil.copy2(ROOT / name, destination / name)


try:
    if target.exists():
        old_version = installed.get("version", "unknown")
        backups = target.parent / ".backups"
        backups.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        backup = backups / f"{NAME}-{old_version}-{stamp}"
        suffix = 1
        while backup.exists():
            backup = backups / f"{NAME}-{old_version}-{stamp}-{suffix}"
            suffix += 1
        shutil.copytree(target, backup)
        for name in MANAGED:
            path = target / name
            if path.is_dir() and not path.is_symlink():
                shutil.rmtree(path)
            elif path.exists() or path.is_symlink():
                path.unlink()
    else:
        target.mkdir()
        created = True
    copy_package(target)
    if not existing:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=catalog.parent, delete=False) as f:
            tmp = Path(f.name)
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        tmp.replace(catalog)
except Exception:
    if tmp is not None and tmp.exists():
        tmp.unlink()
    if backup is not None:
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(backup, target)
    elif created and target.exists():
        shutil.rmtree(target)
    raise
if backup is not None:
    print("Updated:", target)
    print("Backup:", backup)
else:
    print("Registered:", target)
selector = shlex.quote(f"{NAME}@{data['name']}")
print(f"To activate in the user profile: codex plugin add {selector}")
print("For a disposable --home, test activation against that home's Codex profile.")
print("In ChatGPT desktop, refresh the app and open the local marketplace in Plugins.")
print("Project AGENTS.md defaults are not installed automatically.")
