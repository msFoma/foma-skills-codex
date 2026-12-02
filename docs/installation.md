# Installation

## Install the plugin

From a reviewed clone, run `python3 scripts/install_local.py`. This registers the
package in the personal marketplace. Run the `codex plugin add` command printed
by the installer to enable the registered plugin. In a new Codex session, check
the skills list for the 21 entries prefixed with `foma-skills-codex:`.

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
