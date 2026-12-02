# Installation

## Install the plugin

From a reviewed clone, run `python3 scripts/install_local.py`. This registers the
package in the personal marketplace. Run the `codex plugin add` command printed
by the installer to enable the registered plugin. In a new Codex session, check
the skills list for the 21 entries prefixed with `foma-skills-codex:`.

The installer writes only:

- the marketplace entry in `~/.agents/plugins/marketplace.json`;
- the package in `~/.codex/plugins/foma-skills-codex`.

It does not edit `~/.codex/config.toml`, project instructions or other plugins.

## Update the plugin

Review the new revision first, then run:

```sh
python3 scripts/install_local.py --update
```

`--update` copies the previous package to
`~/.codex/plugins/.backups/foma-skills-codex-<version>-<timestamp>/`, replaces
only the managed package files (`skills/`, `docs/`, `.codex-plugin/`,
`plugin.json`, `README.md`) and leaves unrelated files in the package directory
alone. The marketplace entry and `config.toml` are not rewritten. If the copy
fails, the previous package is restored.

Refresh the installed plugin cache after an update:

```sh
codex plugin add foma-skills-codex@personal-local
codex plugin list
```

`codex plugin list` should show the new version as `installed, enabled`. Open a
new Codex session and check the skills list. If a stale cache remains, remove
only the cached version under `~/.codex/plugins/cache/personal-local/`, then add
the plugin again. Do not remove the marketplace or unrelated plugins.

## Manual installation trial

Use a fresh clone and inspect the contents before installing. The following commands are for macOS/Linux. They install only the canonical skill directories, skip existing names, and never run downloaded scripts automatically.

```sh
git clone https://github.com/msFoma/foma-skills-codex.git
cd foma-skills-codex
python3 scripts/validate.py
mkdir -p "$HOME/.agents/skills"
for dir in skills/*/; do
  name=$(basename "$dir")
  dest="$HOME/.agents/skills/$name"
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    printf 'Skipped existing: %s\n' "$name"
  else
    cp -R "$dir" "$dest"
    printf 'Installed: %s\n' "$name"
  fi
done
```

Open a new Codex session, inspect available skills, and explicitly invoke $shaping for a test idea. Merge the relevant communication defaults into the target project's AGENTS.md rather than replacing existing guidance. Global installation of skills alone does not install default project instructions.

Test one project first if desired: replace the destination base with that project's .agents/skills. Do not install the same skill through multiple mechanisms.

To uninstall a manual trial, remove only directories you installed and have not independently modified. Never remove the entire shared skills directory.

## Choose one discovery stack

Codex and the host profile may also expose built-in `plan`, `visualize`,
`review-agent` and `skill-creator` skills. They overlap with Foma discovery,
visualization, review and skill authoring. Pick one stack per project; see
[compatibility](compatibility.md). The installer does not disable other skills.
