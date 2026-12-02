#!/usr/bin/env python3
"""Offline tests of rule injection and identity; no model calls."""
import hashlib
import tempfile
from pathlib import Path
from rules import apply_rules, select_variant, VARIANTS, PROFILES

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    for variant, name in VARIANTS.items():
        project = root / variant
        project.mkdir()
        original = b"# Existing project rules\nPreserve CLI flags.\n"
        target = project / "AGENTS.md"
        target.write_bytes(original)
        digest = apply_rules(project, variant)
        rules = (PROFILES / name).read_bytes()
        assert target.read_bytes() == original + b"\n\n" + rules
        assert digest == hashlib.sha256(rules).hexdigest()
    clean = root / "clean"
    clean.mkdir()
    assert apply_rules(clean, None) is None
    assert not (clean / "AGENTS.md").exists()
    assert select_variant("rules", ["rules"], ["inline"]) == "lite"
    assert select_variant("inline", ["rules"], ["inline"]) == "inline"
    assert select_variant("clean", ["rules"], ["inline"]) is None
    try:
        select_variant("both", ["both"], ["both"])
    except ValueError:
        pass
    else:
        raise AssertionError("Accepted conflicting rules variants")
    fresh = root / "fresh"
    fresh.mkdir()
    assert apply_rules(fresh, "inline")
    assert (fresh / "AGENTS.md").read_bytes() == (PROFILES / "INLINE_RULES.md").read_bytes()
    linked = root / "linked"
    linked.mkdir()
    (linked / "AGENTS.md").symlink_to(root / "lite" / "AGENTS.md")
    try:
        apply_rules(linked, "inline")
    except ValueError:
        pass
    else:
        raise AssertionError("Accepted symlinked fixture instructions")
print("Offline rules injection checks passed.")
