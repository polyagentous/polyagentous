# Releasing

Purpose: the steps that keep the pinned start prompt working, for the maintainer.

The start prompt points to SKILL.md at one fixed commit. These steps make sure that commit stays on main and matches the skill.

1. **Regenerate the parts.** If the skill changed, update the date under "metadata" in SKILL.md, then run `python3 tools/copy_and_paste.py` and commit.
2. **Pin.** Run `python3 tools/copy_and_paste.py --pin`, which also adds the commit to RELEASES.md, and commit both. The automatic check must pass on the pull request.
3. **Merge with a merge commit.** Use the green "Merge pull request" button. Never "Squash and merge" or "Rebase and merge": they drop the pinned commit from main.
4. **Check main first, before anything else.** The automatic check runs again on main and confirms the pinned commit is in main's history. **If it fails, or a squash or rebase happened anyway, run `--pin` on main and commit the README before announcing anything,** then wait for the check to pass.
5. **Check the README on a phone.** Open it on GitHub's mobile view and confirm the diagram's three flows stack and read well.
6. **Before announcing,** once the repository is public, open the start prompt's raw address in a private browser window and confirm it shows SKILL.md.

**If a release turns out unsafe,** add an advisory at the top of "Start here" in the README and re-pin. To withdraw a version, delete its line from RELEASES.md; agents then refuse that commit. If it's the pinned version, also fix the skill and re-pin, which adds the new commit; `--pin` never removes entries, so delete the line yourself. The release check allows deletions, so the pull request passes without a ruleset bypass. A signed tag per release is optional.

**Account and repository settings:** a passkey or hardware key for two-factor login; a ruleset on main that requires a pull request and the automatic check, and blocks force pushes and deletion; immutable releases, if you publish GitHub releases. Never rename the organisation or the repository. CODEOWNERS names the maintainer for the files agents rely on; code-owner review isn't required while there's one maintainer.

**Release gate:** before the first public release, the cold test must pass, including creating, editing in place and appending in Markdown on every storage route the README names. A route that fails is dropped.
