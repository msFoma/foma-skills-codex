#!/usr/bin/env python3
"""Explicit opt-in: append one managed Adaptive block to a project's AGENTS.md."""
import argparse
import os
import stat
import tempfile
from pathlib import Path

RULES = Path(__file__).resolve().parents[1] / "profiles/ADAPTIVE_RULES.md"
START = b"<!-- foma-adaptive:start -->"
END = b"<!-- foma-adaptive:end -->"


def enable(project):
    project = project.expanduser().resolve(strict=True)
    if not project.is_dir():
        raise ValueError("Project must be an existing directory")
    target = project / "AGENTS.md"
    override = project / "AGENTS.override.md"
    if target.is_symlink() or override.exists() or override.is_symlink():
        raise ValueError("Symlink or AGENTS.override.md present; merge rules manually")
    original = target.read_bytes() if target.exists() else b""
    block = START + b"\n" + RULES.read_bytes().rstrip(b"\n") + b"\n" + END + b"\n"
    if START in original or END in original:
        if original.count(START) == original.count(END) == 1 and block in original:
            return False
        raise ValueError("Existing managed block differs; review and merge manually")
    if b"Foma Lite rules" in original or b"Foma Inline rules" in original:
        raise ValueError("Older Foma rules detected; review and replace manually to avoid duplication")
    new = original + (b"\n\n" if original else b"") + block
    mode = stat.S_IMODE(target.stat().st_mode) if target.exists() else 0o644
    with tempfile.NamedTemporaryFile(dir=project, delete=False) as handle:
        temp = Path(handle.name)
        handle.write(new)
    try:
        os.chmod(temp, mode)
        if target.is_symlink() or (target.read_bytes() if target.exists() else b"") != original:
            raise ValueError("Project guidance changed during setup")
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True)
    args = parser.parse_args()
    print("Adaptive rules added." if enable(args.project) else "Adaptive rules already present.")


if __name__ == "__main__":
    main()
