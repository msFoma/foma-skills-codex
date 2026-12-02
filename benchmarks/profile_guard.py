#!/usr/bin/env python3
"""Verify a staged experimental profile against its declared source and cache."""
import hashlib
import json
import tomllib
from pathlib import Path


def hashes(directory):
    return {p.parent.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(directory.glob("*/SKILL.md"))}


def check(profile):
    spec = json.loads((profile.parent / "profile-spec.json").read_text())
    # A disposable profile must not discover unmanaged manual skills.
    for directory in (profile.parent / ".agents/skills", profile / "skills"):
        if directory.is_symlink() or any(directory.rglob("SKILL.md")):
            raise RuntimeError(f"Unmanaged manual skills in isolated profile: {directory}")
    expected = spec["plugins"]
    market = spec["marketplace"]
    config_path = profile / "config.toml"
    config = tomllib.loads(config_path.read_text()) if config_path.is_file() else {}
    enabled = {k for k, v in config.get("plugins", {}).items()
               if isinstance(v, dict) and v.get("enabled") is True
               and k.split("@")[0].startswith("foma-skills-")}
    wanted = {name + "@" + market for name in expected}
    if enabled != wanted:
        raise RuntimeError(f"Foma activation mismatch: {enabled} != {wanted}")
    sources = {p.name for p in (profile / "plugins").glob("foma-skills-*") if p.is_dir()}
    if sources != set(expected):
        raise RuntimeError("Unexpected Foma source directories")
    caches = {p.resolve() for p in (profile / "plugins/cache").glob("*/foma-skills-*/*/skills")}
    wanted_caches = set()
    seen = set()
    for name, item in expected.items():
        source = profile / "plugins" / name / "skills"
        cache = profile / "plugins/cache" / market / name / item["version"] / "skills"
        wanted_caches.add(cache.resolve())
        if not source.is_dir() or not cache.is_dir() or hashes(source) != item["skills"] or hashes(cache) != item["skills"]:
            raise RuntimeError(f"Foma source/cache mismatch: {name}")
        names = set(item["skills"])
        if seen & names:
            raise RuntimeError("Duplicate skill names across experimental packages")
        seen.update(names)
    if caches != wanted_caches:
        raise RuntimeError("Unexpected Foma cache; possible marketplace collision")
    return spec
