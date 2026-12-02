# Foma Skills for Codex — v0.2.0 alpha

**Идея → прогрев → видение → визуализация → согласование → реализация → проверка.**

Vision-first, token-conscious workflows for Codex. Inspired by [Foma Skills](https://github.com/msFoma/foma-skills); this is a separate implementation, not a full port.

## Skills
| Skill | Purpose |
|---|---|
| shaping | Develop the idea |
| vision | Agree on the intended result |
| visualizing | Demonstrate concepts before building |
| sync | Preserve compact project state |
| planning | Plan proportionately |
| executing | Implement agreed scope |
| orchestrating | Delegate selectively |
| verifying | Verify acceptance criteria |

## Manual trial (macOS/Linux)
Clone the repository, inspect the skill files, then copy individual skill directories into ~/.agents/skills. Avoid overwriting existing skills. Start a new Codex session and invoke $shaping. The plugin manifest is experimental; plugin installation has not been tested.

See [workflow](docs/workflow.md) and [evaluation](docs/evaluation.md).

## Status
Eight skill instructions and a draft plugin manifest. No runtime tests or measured token savings yet. Rules guide agent behavior; they are not hard enforcement. Full upstream migration remains pending.
