#!/usr/bin/env python3
"""Stage isolated experimental Foma packages. Never modifies the active profile."""
import argparse
import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = frozenset(("shaping", "vision", "visualizing", "sync", "verifying"))
VERSION = "0.5.0-experiment"


def hashes(directory):
    return {p.parent.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(directory.glob("*/SKILL.md"))}


def stage(destination, profile, market):
    destination = destination.expanduser().absolute()
    if destination.exists() or destination.is_symlink():
        raise ValueError("Destination must be new; no existing profile is modified.")
    if not re.fullmatch(r"foma-eval-[a-z0-9-]+", market):
        raise ValueError("Use a unique marketplace name starting with foma-eval-.")
    canonical = set(hashes(ROOT / "skills"))
    if len(canonical) != 21 or not CORE < canonical or "communicating" not in canonical:
        raise ValueError("Unexpected canonical skill inventory.")
    extras = canonical - CORE - {"communicating"}
    profiles = {
        "clean": {},
        "lite": {"foma-skills-lite": CORE},
        "extended": {"foma-skills-lite": CORE, "foma-skills-extras": extras},
        "full": {"foma-skills-full": canonical},
    }
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".foma-stage-", dir=destination.parent) as temp:
        staging = Path(temp) / "profile"
        staging.mkdir()
        catalog = {"name": market, "interface": {"displayName": market}, "plugins": []}
        spec = {"profile": profile, "marketplace": market, "plugins": {}}
        for name, names in profiles[profile].items():
            target = staging / ".codex/plugins" / name
            (target / ".codex-plugin").mkdir(parents=True)
            description = "Experimental Foma " + name.removeprefix("foma-skills-") + " profile."
            portable = {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
                        "name": name, "version": VERSION, "description": description,
                        "repository": "https://github.com/msFoma/foma-skills-codex"}
            codex = {k: v for k, v in portable.items() if k != "$schema"}
            codex.update(skills="./skills/", interface={"displayName": name,
                         "shortDescription": description, "longDescription": description})
            for path, data in ((target / "plugin.json", portable),
                               (target / ".codex-plugin/plugin.json", codex)):
                path.write_text(json.dumps(data, indent=2) + "\n")
            for skill in sorted(names):
                shutil.copytree(ROOT / "skills" / skill, target / "skills" / skill)
            catalog["plugins"].append({"name": name, "source": {"source": "local",
                                       "path": "./.codex/plugins/" + name},
                                       "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                                       "category": "Productivity"})
            spec["plugins"][name] = {"version": VERSION, "skills": hashes(target / "skills")}
        (staging / ".codex").mkdir(exist_ok=True)
        path = staging / ".agents/plugins/marketplace.json"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(catalog, indent=2) + "\n")
        (staging / "profile-spec.json").write_text(json.dumps(spec, indent=2) + "\n")
        if destination.exists() or destination.is_symlink():
            raise ValueError("Destination appeared during staging.")
        staging.rename(destination)
    return spec


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--profile", required=True, choices=("clean", "lite", "extended", "full"))
    parser.add_argument("--marketplace", required=True)
    args = parser.parse_args()
    spec = stage(args.destination, args.profile, args.marketplace)
    print("Staged:", args.destination)
    print("Skill count:", sum(len(x["skills"]) for x in spec["plugins"].values()))
    print("Marketplace:", spec["marketplace"])
    for name in spec["plugins"]:
        print("Activate in isolated profile:", name + "@" + spec["marketplace"])


if __name__ == "__main__":
    main()
