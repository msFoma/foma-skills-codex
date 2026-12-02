<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img alt="Foma Skills for Codex — Think before building" src="assets/hero-light.svg" width="1200">
  </picture>
</p>

<h1 align="center">Think before building.</h1>

<p align="center">Foma Skills for Codex · Vision-first development · Evidence over assumptions</p>
<p align="center"><a href="#01--system">System</a> &nbsp;·&nbsp; <a href="#02--install">Install</a> &nbsp;·&nbsp; <a href="#03--research">Research</a> &nbsp;·&nbsp; <a href="#04--reference">Reference</a></p>

---

**VERSION 0.3.0 / ALPHA** &nbsp;·&nbsp; 21 skills &nbsp;·&nbsp; 4 workflow modes

Foma helps Codex develop an idea, show what it intends to build, agree on the result, and then implement and verify it. Straightforward tasks skip unnecessary ceremony.

## 01 / System

`IDEA` → `SHAPE` → `VISION` → `PREVIEW` → `AGREE` → `BUILD` → `VERIFY`

| 01 / Discovery | `shaping` · `vision` · `visualizing` |
| :--- | :--- |
| 02 / Delivery | `planning` · `executing` · `orchestrating` · `verifying` |
| 03 / Project memory | `sync` · `documenting` · `learning` · `groundwork` |
| 04 / Engineering | `debugging` · `tdd` · `refactoring` · `reviewing` · `committing` |
| 05 / Maintenance | `tidying` · `skill-finder` · `writing-skills` · `tuning` |
| 06 / Communication | `communicating` |

Simple tasks go straight to execution and proportional checks. Complex projects preserve decisions and use specialized skills only when useful.

## 02 / Install

Review the package before installing it.

```sh
git clone https://github.com/msFoma/foma-skills-codex.git
cd foma-skills-codex
python3 scripts/validate.py
python3 scripts/install_local.py
codex plugin add foma-skills-codex@personal-local
```

Open a new Codex session and select `foma-skills-codex:shaping`. The selector above assumes the default `personal-local` marketplace; if the installer uses a different marketplace, select its actual name. Do not install the same skills manually and as a plugin.

[Installation notes](docs/installation.md) · [Workflow](docs/workflow.md)

## 03 / Research

The default branch is the Alpha baseline. The initial local installation report confirmed discovery of all 21 skills. Subsequent controlled experiments are maintained separately:

| Branch | Status |
| :--- | :--- |
| [0.3.0 Alpha](https://github.com/msFoma/foma-skills-codex/tree/main) | Public baseline |
| [0.4.0 Beta candidate](https://github.com/msFoma/foma-skills-codex/tree/codex/installer-and-evaluation) | Installation and historical evaluation |
| [0.5 / Lite & Inline](https://github.com/msFoma/foma-skills-codex/tree/experiment/lite-profiles) | Reduced-catalog and rules-only experiments |

The historical paired evaluation found that Alpha used **20.3% more recorded tokens** than clean Codex while passing one additional case. Reduced-profile savings have not been measured. [Read the evidence](https://github.com/msFoma/foma-skills-codex/blob/codex/installer-and-evaluation/benchmarks/results/2026-12-02.md).

## 04 / Reference

[Skills](skills/) · [Evaluation](docs/evaluation.md) · [Test cases](docs/test-cases.md) · [CI](https://github.com/msFoma/foma-skills-codex/actions)

Instructions guide model behavior; they do not mechanically enforce every decision.

---

Inspired by [Foma Skills](https://github.com/msFoma/foma-skills). This is an independent compact adaptation for Codex, not a byte-for-byte port or a product affiliated with Nothing.
