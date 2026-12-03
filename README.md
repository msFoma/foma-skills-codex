<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img alt="Foma Skills for Codex — Think before building" src="assets/hero-light.svg" width="1200">
  </picture>
</p>

<h1 align="center">Think before building.</h1>

<p align="center">Foma Skills for Codex · Vision-first development · Evidence over assumptions</p>
<p align="center"><a href="#01--profiles">Profiles</a> &nbsp;·&nbsp; <a href="#02--evidence">Evidence</a> &nbsp;·&nbsp; <a href="#03--run">Run</a> &nbsp;·&nbsp; <a href="#04--skill-library">Skills</a></p>

---

**0.5 / RESEARCH EXPERIMENT** &nbsp;·&nbsp; Base package: 0.4.0-beta

Foma separates understanding the idea from implementation. This branch tests how much of that behavior can be achieved with fewer active skills and fewer additional model steps.

## 01 / Profiles

| Configuration | Active Foma skills | Role |
| :--- | ---: | :--- |
| Clean | 0 | Baseline |
| Rules | 0 | Compact instructions, 787 characters |
| Inline | 0 | Core behavior inline, 1346 characters |
| Lite | 5 | Shaping · Vision · Visualizing · Sync · Verifying |
| Extended | 20 | Lite + 15 optional skills |
| Full | 21 | Canonical package |

**73.7% fewer description characters** in Lite (591 vs 2249). This is a file measurement, not a runtime token saving.

[Inline rules](profiles/INLINE_RULES.md) · [Short rules](profiles/LITE_RULES.md) · [Profile architecture](docs/lite-experiment.md)

## 02 / Evidence

Historical benchmark · 27 matched cases · one selected repeat per case

| Configuration | Recorded tokens | Δ vs clean |
| :--- | ---: | ---: |
| Clean | 1,707,538 | — |
| Alpha 0.3.0 | 2,054,267 | +20.3% |
| Trial | 2,180,108 | +27.7% |
| Beta composition* | 2,021,665 | +18.4% |

*Beta is arithmetic over historical rows, not a fresh end-to-end run. Lite and Inline have no new model measurements.

The shaping case improved quality in the manual rubric. The retained verifying edit reduced recorded tokens by 36.2% against Alpha on that case. The evaluation is single-repeat and unblinded. More commands are associated with higher usage, not proven to cause it.

[Full report](benchmarks/results/2026-12-02.md) · [Matrix](benchmarks/results/2026-12-02.json) · [Overhead research](docs/research-overhead.md) · [Decisions](docs/decisions.md)

## 03 / Run

Use disposable profiles for experiments. Do not replace your working installation.

```sh
python3 scripts/validate.py
python3 scripts/test_profiles.py
python3 benchmarks/test_rules.py
python3 benchmarks/test_pilot_audit.py
```

For the actual model pilot, follow the [rules-only protocol](docs/rules-pilot.md) and [isolated profile setup](docs/lite-experiment.md). Live activation, auto-selection, behavior, and token savings of Lite and Inline still need confirmation.

The canonical 21-skill package can be installed with `python3 scripts/install_local.py`. For an existing installation use `--update`; it creates a backup. Follow the installer’s activation command. [Installation and rollback](docs/installation.md).

## 04 / Skill library

| 01 / Discovery | `shaping` · `vision` · `visualizing` |
| :--- | :--- |
| 02 / Delivery | `planning` · `executing` · `orchestrating` · `verifying` |
| 03 / Project memory | `sync` · `documenting` · `learning` · `groundwork` |
| 04 / Engineering | `debugging` · `tdd` · `refactoring` · `reviewing` · `committing` |
| 05 / Maintenance | `tidying` · `skill-finder` · `writing-skills` · `tuning` |
| 06 / Communication | `communicating` |

Built-in Codex plugins may overlap with these skills. The installer does not disable them automatically. [Compatibility](docs/compatibility.md) · [Workflow](docs/workflow.md) · [Test cases](docs/test-cases.md)

---

Inspired by [Foma Skills](https://github.com/msFoma/foma-skills). This is an independent compact adaptation for Codex, not a byte-for-byte port or a product affiliated with Nothing.

## Adaptive · 0.6.0 experiment

[Install and use Foma Adaptive](docs/adaptive.md). One project rules block plus an optional five-skill companion. No measured Adaptive token savings yet.
