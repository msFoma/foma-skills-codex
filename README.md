# Foma Skills for Codex — v0.4.0 Beta

**Idea → warm-up → vision → visualization → agreement → implementation → verification.**

Vision-first, token-conscious workflows for Codex. Inspired by [Foma Skills](https://github.com/msFoma/foma-skills); a separate compact adaptation, not a byte-for-byte port.

## 21 skills

- Discovery: shaping, vision, visualizing.
- Delivery: planning, executing, orchestrating, verifying.
- Project knowledge: sync, documenting, learning, groundwork.
- Engineering: debugging, tdd, refactoring, reviewing, committing.
- Maintenance: tidying, skill-finder, writing-skills, tuning.
- Communication: communicating.

## Install or update

Clone the repository and inspect its contents.

```sh
python3 scripts/install_local.py
```

Then run the `codex plugin add` command printed by the installer. For an
existing installation use `python3 scripts/install_local.py --update`; it keeps
a backup and does not touch `config.toml`, project instructions or other
plugins. See [installation](docs/installation.md) for activation, cache refresh
and rollback.

## Measured status

The 2026-12-02 paired series ran clean Codex, 0.3.0 Alpha and a trial revision on
27 matched cases with the same CLI, model, effort and fixtures.

- Alpha cost 20.3% more total tokens than clean and passed one more case
  (shaping). The suite buys consistency, not token savings, on this set.
- The trial cost 6.1% more than Alpha with equal quality. Its shaping, vision,
  orchestrating, documenting and reviewing edits were reverted.
- The verifying edit is the measured win: 57,517 tokens versus 90,119 for Alpha
  on that case (−36.2%), with the same checks.
- The 0.4.0 composition is 2,021,665 tokens over the same cases: −1.6% versus
  Alpha and −7.3% versus the trial. This is arithmetic over matched rows, not a
  new end-to-end series.

The result is a single repeat per case, manually and unblinded. Do not treat it
as a general token-saving claim. See the [full report](benchmarks/results/2026-12-02.md),
[matrix](benchmarks/results/2026-12-02.json), [evaluation rules](docs/evaluation.md)
and [decisions](docs/decisions.md).

## Working with a crowded profile

Built-in `plan`, `visualize`, `review-agent`, `skill-creator` and
`skill-installer` overlap with Foma skills. Choose one discovery and review
stack per project; the installer does not disable other plugins. See
[compatibility](docs/compatibility.md).

## Status

All 21 canonical skill bodies are structurally validated. Local runtime
discovery was verified for all 21 skills on macOS with Codex CLI 0.172.0 and the
desktop-bundled 0.171.0-alpha.13.2. Positive prompts were observed for all 21
skills, and negative controls produced no skill reads. Instructions guide
behavior rather than enforce it mechanically. The combined 0.4.0 revision still
needs a fresh runtime series; the account usage limit stopped the post-release
rerun.

See [workflow](docs/workflow.md) and [test cases](docs/test-cases.md).

## Experimental Lite profiles

See [Lite experiment](docs/lite-experiment.md). The canonical 21-skill package stays unchanged; isolated 5-skill Lite and optional extras packages are staged separately for comparison. No measured Lite savings yet.
