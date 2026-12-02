#!/usr/bin/env python3
"""Offline staging and cache-guard tests, no model calls."""
import json
import shutil
import sys
import tempfile
from pathlib import Path

from stage_profiles import stage, CORE

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmarks"))
from profile_guard import check

with tempfile.TemporaryDirectory() as temp:
    root = Path(temp)
    for mode, count in (("clean", 0), ("lite", 5), ("extended", 20), ("full", 21)):
        home = root / mode
        market = "foma-eval-" + mode
        spec = stage(home, mode, market)
        names = [name for item in spec["plugins"].values() for name in item["skills"]]
        assert len(names) == len(set(names)) == count
        if mode == "lite":
            assert set(names) == CORE
        if mode != "full":
            assert "communicating" not in names
        config = []
        for name, item in spec["plugins"].items():
            source = home / ".codex/plugins" / name
            cache = home / ".codex/plugins/cache" / market / name / item["version"]
            cache.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(source, cache)
            config += [f'[plugins."{name}@{market}"]', "enabled = true"]
        (home / ".codex/config.toml").write_text("\n".join(config) + "\n")
        assert check(home / ".codex") == spec
        # Manual skills can change model-visible context without changing plugin hashes.
        for manual in (home / ".agents/skills", home / ".codex/skills"):
            duplicate = manual / "shaping/SKILL.md"
            duplicate.parent.mkdir(parents=True)
            duplicate.write_text("unmanaged instructions")
            try:
                check(home / ".codex")
            except RuntimeError:
                pass
            else:
                raise AssertionError("Accepted unmanaged manual skill")
            shutil.rmtree(manual)
        before = (home / "profile-spec.json").read_bytes()
        try:
            stage(home, mode, market)
        except ValueError:
            pass
        else:
            raise AssertionError("Overwrote profile")
        assert (home / "profile-spec.json").read_bytes() == before
        if names:
            name, item = next(iter(spec["plugins"].items()))
            file = home / ".codex/plugins/cache" / market / name / item["version"] / "skills" / next(iter(item["skills"])) / "SKILL.md"
            file.write_text("wrong revision")
            try:
                check(home / ".codex")
            except RuntimeError:
                pass
            else:
                raise AssertionError("Accepted corrupt cache")
print("Offline profile checks passed.")
