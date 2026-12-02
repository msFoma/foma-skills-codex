#!/usr/bin/env python3
"""Offline structural checks; does not execute Codex."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skills = root / "skills"
errors = []
names = set()
total = 0
for folder in sorted(skills.iterdir()):
    if not folder.is_dir():
        continue
    f = folder / "SKILL.md"
    if not f.is_file():
        errors.append(f"Missing {f.relative_to(root)}")
        continue
    content = f.read_text(encoding="utf-8")
    match = re.match(r"^---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n", content)
    if not match:
        errors.append(f"Invalid frontmatter: {folder.name}")
        continue
    name, description = match.groups()
    if name != folder.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append(f"Invalid name: {name}")
    if name in names:
        errors.append(f"Duplicate: {name}")
    names.add(name)
    if not description.strip() or len(description) > 250:
        errors.append(f"Description budget exceeded: {name}")
    total += len(description)
    if not content[match.end():].strip():
        errors.append(f"Empty body: {name}")
if len(names) != 21:
    errors.append(f"Expected 21 canonical skills, got {len(names)}")
for f in root.glob(".agents/skills/*/SKILL.md"):
    if f.parent.name in names:
        errors.append(f"Duplicate local skill: {f.relative_to(root)}")
manifests = []
for path in ("plugin.json", ".codex-plugin/plugin.json"):
    try:
        manifests.append(json.loads((root / path).read_text()))
    except (OSError, ValueError) as exc:
        errors.append(f"{path}: {exc}")
if len(manifests) == 2:
    for key in ("name", "version"):
        if manifests[0].get(key) != manifests[1].get(key):
            errors.append(f"Manifest mismatch: {key}")
print(f"Skills: {len(names)}; description characters: {total}")
print("Approximate description tokens (chars/4, NOT measured):", round(total / 4))
for err in errors:
    print("ERROR:", err)
raise SystemExit(bool(errors))
