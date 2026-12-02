# Runtime evaluation

The benchmark compares clean Codex, the released Foma skills, and a candidate using
the same CLI, model, effort, synthetic project files, and user prompts in each arm.
It starts each case in a fresh repository. The system case uses two scripted
follow-ups in the same conversation, and the handoff case starts a separate
conversation with only the saved project state.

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
