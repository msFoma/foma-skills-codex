# Runtime evaluation

The benchmark compares clean Codex, the released Foma skills, and a candidate using
the same CLI, model, effort, synthetic project files, and user prompts in each arm.
It starts each case in a fresh repository. The system case uses two scripted
follow-ups in the same conversation, and the handoff case starts a separate
conversation with only the saved project state.

## Latest result

The 2026-12-02 series measured `clean`, `alpha` and `optimized` on 27 matched
cases. It found that Foma Alpha costs 20.3% more total tokens than clean and
that the trial routing edits cost 6.1% more than Alpha with equal quality. The
only measured quality win was shaping (clean developed one direction). The
release keeps Alpha behavior plus the verified `verifying` edit. Full tables,
quality findings and limitations are in
[2026-12-02.md](../benchmarks/results/2026-12-02.md). The machine-readable matrix
is [2026-12-02.json](../benchmarks/results/2026-12-02.json).

This is a single repeat per case and arm, manually and unblinded. Do not cite it
as a general token-saving result or as a substitute for a new series.


## Run

Use separate disposable Codex profiles. Authenticate each profile using an
authorized account. Enable only the intended revision of Foma in each plugin
profile. The clean profile has no Foma config or installed cache. Do not copy
project or personal instructions to the profiles.

Each profile must be at `<scratch>/<arm>/.codex`. To stage an arm from a checked-out
Foma revision, run these commands from that revision, with `scratch` an absolute
scratch directory and `arm` the profile name. Choose a unique marketplace
name for every arm: Codex can discover the host's personal marketplace even
with a separate `CODEX_HOME` and refresh a same-named cache from it:

```sh
mkdir -p "$scratch/$arm/.agents/plugins"
printf '{"name":"foma-eval-%s","plugins":[]}\n' "$arm" > "$scratch/$arm/.agents/plugins/marketplace.json"
python3 scripts/install_local.py --home "$scratch/$arm"
CODEX_HOME="$scratch/$arm/.codex" codex plugin marketplace add "$scratch/$arm"
CODEX_HOME="$scratch/$arm/.codex" codex plugin add "foma-skills-codex@foma-eval-$arm"
```

From the benchmark checkout:

```sh
python3 benchmarks/run.py "$scratch" --arms clean alpha candidate --jobs 1
python3 benchmarks/run.py "$scratch" --arms clean alpha candidate --jobs 1 --repeat 2
```

Use `--cases` to select cases. Use `--explicit` with a positive case and a plugin
profile to exercise explicit routing separately. Keep every attempt and record
CLI version, model, effort, revision, concurrency, failures and which cases were
paired. Use multiple repeats before claiming a general improvement.

Validate and aggregate a reviewed matrix with:

```sh
python3 benchmarks/analyze.py benchmarks/results/2026-12-02.json --check --markdown
```

The CLI `turn.completed.usage` counters are cumulative for the turn, including
every model call made after a tool result. A skill read therefore appears as a
step-sized increase, not as the size of the skill file. Cached input is a subset
of input. Child usage is reported separately and added once to total cost.

## Score

The case prompts, fixtures and acceptance rubrics are in
`benchmarks/cases.py` in the repository. Check command logs and file
snapshots against the rubric before assigning pass, fail or unavailable.
A Foma skill is observed when a successful tool result exposes its actual
package instructions. A model announcing a skill does not establish a read.
An explicit-use result is separate from auto-selection and negative controls.

- Use the `turn.completed.usage` counters. Cached input is a subset of input.
  Sum matching cases and all scripted turns. Keep wall time separate from usage.
- Count user-directed clarification requests and distinguish a requested approval
  from repeated approval of a settled decision.
- Record user-requested revisions and distinguish a scripted change of direction
  from rework due to an error. When there is no feedback channel, resulting
  corrective rework is unavailable.
- Use collaboration events to establish whether agents were launched, worked
  independently and returned usable evidence. Report metered child totals only
  if exposed separately or if child-level counters can be linked unambiguously.
- Pair only completed cases with equivalent outcomes; record incomplete cases
  and regressions independently. Preserve raw logs outside Git and publish only
  evidence suitable for sharing.
