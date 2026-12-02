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

## Install as a local Codex plugin (macOS/Linux)
Clone the repository and inspect its contents. Run `python3 scripts/install_local.py`
to register the package in your personal marketplace. Then run the
`codex plugin add` command printed by the installer to activate it.
Open a new Codex session and select `foma-skills-codex:shaping` from the skills list.

For a separate manual trial and verification steps, see [installation](docs/installation.md).

See [workflow](docs/workflow.md) and [evaluation](docs/evaluation.md).

## Status
All 21 canonical skill bodies inspected. Local runtime discovery was verified for all 21 skills on macOS with Codex CLI 0.172.0 and the desktop-bundled 0.171.0-alpha.13.2. Automatic trigger behavior and token savings remain untested. Instructions guide behavior rather than enforce it mechanically.
