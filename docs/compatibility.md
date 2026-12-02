# Compatibility with other installed skills

The benchmark isolates Foma in a disposable Codex profile. A real profile can
expose other skills with similar triggers. This audit used the host profile's
`skills/list` response on 2026-12-02; it reported no errors and no name
collisions with the 21 Foma skills.

## Observed neighbours

| Skill | Source | Closest Foma skill | Risk |
|---|---|---|---|
| `plan` | `openai-bundled` | shaping, vision, planning | Duplicate questions, briefs or approval loops on the same idea |
| `visualize` | `openai-bundled` | visualizing | A request for a wireframe becomes an interactive artifact instead of a cheap text preview |
| `review-agent` | Codex system | reviewing | Two defect-first reviews, or a delegated review where the user asked for one |
| `skill-creator` | Codex system | writing-skills | Two procedures for authoring a skill |
| `skill-installer` | Codex system | skill-finder | Complementary: assess versus install; low risk if the install gate is kept |
| `openai-docs` | Codex system | documenting | Low: OpenAI product docs versus project documentation |
| `create-statusline`, `imagegen` | Codex system | — | None observed |

## Recommended profiles

Choose one discovery stack per project rather than invoking both:

- **Foma-first.** Use Foma shaping → vision → visualizing for product work.
  Do not also invoke `@Plan` on the same request. If `plan` auto-triggers and
  duplicates the brief, disable `plan@openai-bundled` in that profile; this
  guide does not change it automatically because it is a user setting.
- **Built-in-first.** Use `plan`/`visualize` for an in-conversation brief or an
  interactive artifact. Invoke Foma only for the parts it uniquely adds, such
  as the compact `.project/STATE.md` handoff or the delivery checks.

For review, ask for either a Foma review or a delegated `review-agent` run, not
both. For skill authoring, use Foma `writing-skills` for repository workflow
skills and the built-in `skill-creator` for general Codex skill authoring.

## What was and was not measured

The 2026-12-02 series measured only the Foma arms. Cross-plugin competition was
not measured because the disposable profiles intentionally contained one
revision of Foma and no host plugins. Treat the recommendations above as
informed guidance, not measured routing results.

## Uninstall and rollback

The installer writes only the personal marketplace entry and
`~/.codex/plugins/foma-skills-codex`. It does not edit `config.toml`, project
instructions or other plugins. `--update` keeps a copy of the previous package
under `~/.codex/plugins/.backups/`, so a bad update can be restored without
touching user settings.
