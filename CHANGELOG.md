# Changelog

## 0.4.0 Beta

- Add a paired Codex benchmark for all 21 skills, negative controls and
  multi-turn project workflows. Keep every attempt, publish the reviewed matrix
  and the full report.
- Add `benchmarks/analyze.py` to validate the matrix and reproduce matched
  totals, including child usage.
- Revert the trial routing edits in shaping, vision, orchestrating, documenting
  and reviewing. The trial cost 6.1% more total tokens than 0.3.0 Alpha on 27
  matched cases with equal quality.
- Keep the verifying edit: 57,517 tokens versus 90,119 for Alpha on the verifying
  case (−36.2%), with the same three checks.
- Add `scripts/install_local.py --update` with a package backup, managed-file
  replacement and preservation of unrelated files, the marketplace entry and
  `config.toml`.
- Document local plugin activation, cache refresh, rollback, built-in skill
  overlap, the benchmark result and the remaining limitations.
- Include the installation, workflow, evaluation, test-case, compatibility and
  decision guides in the package.

Known limitation: the 2026-12-02 series is one repeat per case, manually and
unblinded. The account usage limit stopped the post-release rerun. The 0.4.0
composition is arithmetic over matched rows, not a fresh end-to-end series.

## 0.3.0 Alpha

- Package 21 workflow skills for Codex.
- Add structural validation and an offline local marketplace installer test.
