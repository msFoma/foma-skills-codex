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
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ("shaping", "vision", "visualizing", "sync", "verifying")
NAME = "foma-skills-codex"
MANAGED = ("skills", ".codex-plugin", "docs", "plugin.json", "README.md")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--home", type=Path, default=Path.home(), help="Home directory; use a temporary home for tests")
parser.add_argument("--update", action="store_true", help="Replace the managed files of an existing installation")
parser.add_argument("--adaptive", action="store_true", help="Register the experimental five-skill Adaptive companion")
args = parser.parse_args()
if args.adaptive:
    NAME = "foma-skills-adaptive"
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

if args.adaptive:
    config = home / ".codex/config.toml"
    if config.exists():
        enabled = tomllib.loads(config.read_text()).get("plugins", {})
        conflicts = [key for key, value in enabled.items() if key.split("@")[0] in {
            "foma-skills-codex", "foma-skills-lite", "foma-skills-full", "foma-skills-extras"
        } and isinstance(value, dict) and value.get("enabled") is True]
        if conflicts:
            sys.exit("Disable or uninstall overlapping Foma plugins first: " + ", ".join(conflicts))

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
names = CORE if args.adaptive else tuple(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
overlap = [name for name in names for directory in (manual, home / ".codex/skills")
           if (directory / name).exists() or (directory / name).is_symlink()]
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
    if args.adaptive:
        for name in CORE:
            shutil.copytree(ROOT / "skills" / name, destination / "skills" / name)
        (destination / ".codex-plugin").mkdir()
        (destination / "docs").mkdir()
        description = "Adaptive Foma workflow with five optional specialist procedures."
        portable = {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
                    "name": NAME, "version": "0.6.0-experiment", "description": description,
                    "repository": "https://github.com/msFoma/foma-skills-codex"}
        codex = {k: v for k, v in portable.items() if k != "$schema"}
        codex.update(skills="./skills/", interface={"displayName": "Foma Adaptive",
                     "shortDescription": description, "longDescription": description})
        for path, data in ((destination / "plugin.json", portable),
                           (destination / ".codex-plugin/plugin.json", codex)):
            path.write_text(json.dumps(data, indent=2) + "\n")
        shutil.copy2(ROOT / "profiles/ADAPTIVE_RULES.md", destination / "docs/ADAPTIVE_RULES.md")
        shutil.copy2(ROOT / "docs/adaptive.md", destination / "README.md")
        return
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
if args.adaptive:
    print("Enable the rules in the intended project with scripts/enable_adaptive.py --project PATH.")
