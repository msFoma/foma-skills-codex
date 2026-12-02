# Lite profiles — 0.5.0 experiment (not a release)

The 27-case report measured +20.3% tokens for Alpha relative to clean Codex.
The Beta estimate is arithmetic, not a new run. Skill reads cause extra model
steps, even when instructions are short. Preserve the proven shaping behavior
and verifying edit; do not rewrite or discard other skill bodies yet.

| Profile | Skills | Purpose |
|---|---:|---|
| clean | 0 | Baseline; optional rules-only control |
| lite | 5 | shaping, vision, visualizing, sync, verifying |
| extended | 20 | Lite plus 15 optional engineering/maintenance skills |
| full | 21 | Unmodified Beta skill bodies, including communicating |

The rules template replaces routine communicating use in Lite/extended.
It is opt-in in a project's existing AGENTS.md; never overwrite user rules.
The remaining skills stay in the canonical source. An extras plugin must
actually be disabled/uninstalled to remove its descriptions from context.
Loading all 21 bodies lazily is not the same as reducing the active catalog.
No automatic activation, deactivation, model changes or edits to the live profile.

## Stage isolated profiles

Python 3.11+; each destination must be new. Use fresh scratch and unique marketplace names:

```sh
scratch=$(mktemp -d)
stamp=$(date +%s)
python3 scripts/stage_profiles.py "$scratch/clean" --profile clean --marketplace "foma-eval-$stamp-clean"
python3 scripts/stage_profiles.py "$scratch/rules" --profile clean --marketplace "foma-eval-$stamp-rules"
python3 scripts/stage_profiles.py "$scratch/lite" --profile lite --marketplace "foma-eval-$stamp-lite"
python3 scripts/stage_profiles.py "$scratch/lite-rules" --profile lite --marketplace "foma-eval-$stamp-lite-rules"
python3 scripts/stage_profiles.py "$scratch/full" --profile full --marketplace "foma-eval-$stamp-full"
```

Authenticate disposable profiles using authorized local credentials. Register each
nonempty marketplace and activate the named package using its printed selector:

```sh
CODEX_HOME="$scratch/lite/.codex" codex plugin marketplace add "$scratch/lite"
CODEX_HOME="$scratch/lite/.codex" codex plugin add "foma-skills-lite@foma-eval-$stamp-lite"
```

Repeat for lite-rules and full with their own marketplace and package name.
Clean/rules need no Foma activation. Verify actual model-visible skills via
app-server; the hash guard checks source/cache/config and rejects manual skills in the staged home, but does not prove discovery or exclude host-wide settings.
Do not assume CODEX_HOME isolates every host setting; inspect built-in plugins,
personal instructions, marketplace names and cache before running.

## Compare

First use five arms to distinguish catalog cost from rules and skill use.
Apply the same CLI flags across arms, with the rules template appended only
to the designated fixture AGENTS.md. Check in real runtime that project
instructions are actually seen; flag any differences.

```sh
python3 benchmarks/run.py "$scratch" --arms clean rules lite lite-rules full \
  --respect-rules --rules-arms rules lite-rules --jobs 1 --repeat 1 \
  --cases negative-answer negative-compare negative-typo shaping verifying system cross-session
python3 benchmarks/summarize.py "$scratch" --arms clean rules lite lite-rules full
```

Repeat using distinct --repeat values (2 and 3) if budget permits. Start with a
small pilot before a full suite. Measure actual parent/child tokens and quality;
record incomplete runs. Use blind review where feasible, and assess longer
projects with genuine feedback and corrective rework. Verify that rules improve
format without a skill read, that shaping delivers alternatives and that
verifying preserves checks. Extended and built-in plugin competition are
separate experiments. No claim of savings or release without matched runtime data.

## Status

Experimental branch. Offline staging and integrity checks are covered by CI.
Live activation, auto-selection, instruction visibility, quality and token
savings of the new profiles require local Codex tests. No production settings
or canonical skill bodies are changed.
