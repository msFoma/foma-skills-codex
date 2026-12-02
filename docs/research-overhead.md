# Follow-up research: model-step overhead (2026-12-02)

Scope: historical matrix only; no new Codex model calls. The underlying data are
27 selected complete matched cases per arm, one repeat per case, manual unblinded
rubrics. The active branch remains an experiment, not a release.

## Measured historical results

| Profile | Total recorded tokens | Parent commands | Parent turns |
|---|---:|---:|---:|
| Clean | 1,707,538 | 54 | 30 |
| Alpha | 2,054,267 | 85 | 30 |
| Trial | 2,180,108 | 84 | 30 |

Alpha minus Clean = 346,729 tokens. The breakdown by observed command counts:

| Alpha relative to Clean | Cases | Token delta | Command delta |
|---|---:|---:|---:|
| More commands | 18 | +295,013 | +33 |
| Same number | 8 | +47,496 | 0 |
| Fewer commands | 1 | +4,220 | -2 |

85.1% of the aggregate extra usage lies in the more-command group. This is
descriptive association, not causal attribution. Commands are not identical to
model steps, and different tasks/agent behavior can change both counts. On the
26 cases with equal manual rubric outcome, Alpha used 330,074 additional tokens
(+19.5% relative to 1,689,283 clean tokens). Shaping was the one different rubric
outcome. Orchestrating was the only Alpha case with lower total recorded usage.

## Cache sensitivity (hypothetical index, not cost)

Keep uncached input and output at weight 1; vary the weight of cached input.
Include recorded child usage once. These weights are illustrative, not actual
pricing, quota rules or token savings.

| Cached weight | Clean | Alpha | Trial |
|---|---:|---:|---:|
| 0 | 339,090 | 406,011 | 357,132 |
| 0.1 | 475,935 | 570,837 | 539,430 |
| 0.25 | 681,202 | 818,075 | 812,876 |
| 1 | 1,707,538 | 2,054,267 | 2,180,108 |

Alpha is more expensive on every illustrated index. Trial can rank differently
from Alpha when cached input is discounted. Do not equate aggregate tokens with
actual money or subscription limits. No child usage is imputed.

## Next experiment: rules-first, then Lite

The previous full-vs-Lite proposal confounds catalog size with extra instruction
reads. Compare clean, rules-only, Lite-only, Lite+rules and full on matched
fixtures, retaining all failed attempts. Run a small pilot first (negative-answer,
shaping, verifying, system), then repeat and expand only if needed. Rules-only
is a serious candidate, not merely a control. Predeclare rubric and use blinded
quality review where possible. Record actual observed instruction reads, command
counts, parent/child usage, cached input, and corrective rework on longer tasks.
Never infer model-call count from command count or infer a skill read from style.

The exact tokenizer for the live model was unavailable in the chat environment.
Description character counts are measured file properties (Full 2249, Lite 591),
not measured model tokens. The rules template adds 787 characters.

Reproduce:
```sh
python3 benchmarks/overhead_analysis.py benchmarks/results/2026-12-02.json --check-historical
```
