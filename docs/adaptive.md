# Foma Adaptive · 0.6.0-experiment

Adaptive is a behavioral routing candidate, not an automatic runtime profile switch.
The December 3 report found Rules passed four pilot gates at 221,416 recorded
tokens, versus Inline at 262,736 and Clean at 251,643 (3/4 gates). Inline showed
richer previews and acceptance checks on repeated shaping briefs. No Adaptive
runtime or cost result exists yet.

## Architecture

1. A single always-visible project rules block selects depth inside the ordinary
   response: direct for clear tasks; options, preview and acceptance checks for
   substantial unclear ideas. No separate routing tool or mandatory skill read.
2. Five optional specialist procedures: shaping, vision, visualizing, sync,
   verifying. Their descriptions are still visible when the companion is enabled.
3. The canonical 21-skill library is retained in the repository. Do not activate
   overlapping Foma packages simultaneously. For zero Foma skill descriptors,
   use only the project rules and leave the companion disabled.

No hooks, automatic mode switching, global instruction edits or automatic push.

## Install on macOS/Linux

Python 3.11+, a local Codex CLI, and an existing trusted project.
Disable/uninstall the old Foma plugin using the plugin manager before installing.
Do not delete the whole marketplace, config, or skills folder.

```sh
git clone --branch experiment/adaptive https://github.com/msFoma/foma-skills-codex.git foma-adaptive
cd foma-adaptive
python3 scripts/validate.py
python3 scripts/test_adaptive.py
python3 scripts/install_local.py --adaptive
```

Run the activation command printed by the installer, normally:

```sh
codex plugin add foma-skills-adaptive@personal-local
codex plugin list
```

The installer reuses the established marketplace format, checks overlapping
enabled Foma packages in user config and conflicting manual core skill folders,
and preserves unrelated entries. Project-level config and built-in plugin
overlap still require inspection. It does not activate the rules automatically.

Enable Adaptive in the existing project separately:

```sh
python3 scripts/enable_adaptive.py --project "/absolute/path/to/your/project"
```

This appends a marked block without replacing existing bytes, refuses a
different existing block, older known Foma rule headings, symlinks or an
AGENTS.override.md. Review project-specific instructions for semantic conflicts,
including nested overrides. Restart desktop and start a fresh project session.
Check five skills under foma-skills-adaptive and verify the project rules are
recognized. For updates use install_local.py --adaptive --update and refresh the
plugin using the printed command. To remove the rules, remove only the marked
block from the project AGENTS.md after reviewing the diff. No live project
activation was tested in the chat environment.

## Trial in an actual project

Read existing decisions and current files; identify the next useful step. For
clear work execute directly. For unresolved design decisions show alternatives
and a concrete preview without production edits. Track actual usage when
available, corrective rework, accepted/rejected decisions and results. Compare
against Rules-only on independent matched tasks before asserting savings.
