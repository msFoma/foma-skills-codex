"""Opt-in guidance for benchmark fixtures only."""
import hashlib
from pathlib import Path

PROFILES = Path(__file__).resolve().parents[1] / "profiles"
VARIANTS = {"lite": "LITE_RULES.md", "inline": "INLINE_RULES.md"}


def apply_rules(project, variant):
    if variant is None:
        return None
    content = (PROFILES / VARIANTS[variant]).read_bytes()
    target = project / "AGENTS.md"
    if target.is_symlink():
        raise ValueError("Refusing to edit a symlinked fixture AGENTS.md")
    original = target.read_bytes() if target.exists() else b""
    target.write_bytes(original + (b"\n\n" if original else b"") + content)
    return hashlib.sha256(content).hexdigest()


def select_variant(arm, lite_arms, inline_arms):
    if arm in lite_arms and arm in inline_arms:
        raise ValueError("Arm cannot receive two rules variants")
    if arm in lite_arms:
        return "lite"
    if arm in inline_arms:
        return "inline"
    return None
