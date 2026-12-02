# Foma Skills for Codex — v0.3.0 alpha

**Идея → прогрев → видение → визуализация → согласование → реализация → проверка.**

Vision-first, token-conscious workflows for Codex. Inspired by [Foma Skills](https://github.com/msFoma/foma-skills); separate compact adaptation, not a byte-for-byte port.

## 21 skills
- Discovery: shaping, vision, visualizing.
- Delivery: planning, executing, orchestrating, verifying.
- Project knowledge: sync, documenting, learning, groundwork.
- Engineering: debugging, tdd, refactoring, reviewing, committing.
- Maintenance: tidying, skill-finder, writing-skills, tuning.
- Communication: communicating.

## Manual trial (macOS/Linux)
Clone the repository, inspect the skill files, then copy selected directories from skills/ into ~/.agents/skills without overwriting existing skills. Start a new Codex session and invoke $shaping. For default communication and routing in a target project, merge relevant guidance from AGENTS.md into that project's existing instructions; never overwrite them.
The plugin manifest is experimental. Do not install the same skills both manually and through the plugin.

See [workflow](docs/workflow.md) and [evaluation](docs/evaluation.md).

## Status
All 21 canonical skill bodies inspected. Runtime installation, automatic trigger behavior, and token savings remain untested. Instructions guide behavior rather than enforce it mechanically.
