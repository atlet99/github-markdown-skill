# AGENTS.md

Guidance for coding agents that work in this repository. Claude Code reads it through the `.claude/CLAUDE.md` link: the plugin validator warns about a `CLAUDE.md` in the root.

## What this is

A public Agent Skill about GitHub Flavored Markdown, packaged as a plugin for several coding agents. The product is Markdown instructions in `skills/github-markdown/`; the Python in `tests/` only checks it. The repository is both the plugin and its own marketplace: the catalog is read from `main`, but its `source` points at the released tag, so users get everything in the repository as of that tag.

## Commands

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --require-hashes --only-binary :all: -r requirements.txt

.venv/bin/python tests/security_check.py                # skill security
.venv/bin/python tests/validate.py                      # specification and manifests
.venv/bin/python -m unittest discover -s tests          # unit tests
.venv/bin/python tests/test_security_check.py ScanText.test_bad_lines   # a single test
.venv/bin/ruff check . && .venv/bin/ruff format --check .
python3 skills/github-markdown/scripts/check.py ./*.md .github docs/install.md docs/example/README.md skills/github-markdown/SKILL.md skills/github-markdown/references
python3 .github/scripts/resolve_action.py --verify .github skills   # needs network
.venv/bin/zizmor .github                                # add --offline without network access
claude plugin validate . --strict                       # before a release; not in CI
```

`requirements.txt` is generated. Edit `requirements.in`, then run the `uv pip compile` command in its header.

## Workflow

Never commit to `main` directly. Every change goes through a branch and a pull request:

1. `git switch main && git pull --ff-only`
2. `git switch -c <type>/<short-name>`, for example `feature/agent-marketplaces` or `fix/emoji-anchors`. One topic per branch.
3. Make the change, run the checks above, and commit only the files it needs. Every commit must be signed.
4. Check the signatures: `git log --format='%G? %h %s' origin/main..HEAD` must show `G` on every line. Then `git push -u origin HEAD` and `gh pr create`. Title: commit format. Body: `Closes #N` on the first line if there is an issue (`Part of #N` if work remains), then a few bullets on what changed and why, plus anything not verified. No diff retelling, no filler.
5. Wait for CI and fix failures in the same branch. The user merges, by squash: the title becomes the commit and the changelog entry.
6. After the merge, return to step 1 and delete the local branch.

Never commit, push or open a pull request without signatures, and never use `--no-gpg-sign` or `commit.gpgsign=false` here. If signing fails, stop and tell the user.

The only direct commit to `main` is the version and changelog from the release workflow.

## Architecture

- `SKILL.md` is the entry point an agent loads in full; it routes to `references/*.md`, which are read on demand. Keep mandatory rules in `SKILL.md` and details in the references, one level deep.
- Paths inside the skill are relative to the skill directory (`scripts/check.py`). Do not use `${CLAUDE_SKILL_DIR}`: only Claude Code substitutes it.
- Manifests: `.claude-plugin/` (Claude Code; Copilot reads its marketplace too; `icon.png` is for the plugin directory), `.agents/plugins/marketplace.json` (Codex), root `plugin.json` (Codex, Copilot, Antigravity), `gemini-extension.json` (Gemini CLI), `package.json` with `opencode.js` (OpenCode 2 plugin; npm installs it from the tag). Pi reads `skills/` from the repository without a manifest. Every other agent installs the bare skill with `gh skill install`.
- `tests/security_check.py` works by allowlist: file types, frontmatter and manifest keys, URL hosts and Python imports. A legitimate addition therefore needs a deliberate change there.

## Rules that are easy to break

- `name`, `version` and `description` must match in all four manifests (`package.json` included), and `metadata.version` in `SKILL.md` must equal that version. So must `ref` in both `marketplace.json` files and every tag in `README.md` and `docs/install.md`.
- Merging a change to `skills/github-markdown/`, `opencode.js` or `package.json` publishes an immutable, signed release through `release.yml`; it cannot be undone or reissued. The workflow picks the version from the commit types (`FEATURE` and `ADD`: minor, otherwise patch) and writes it everywhere with `.github/scripts/bump_version.py`. Never raise the version in a pull request, except for a major one. Do not create tags by hand.
- `CHANGELOG.md` is generated from commit messages by git-cliff and committed by the release workflow. `.github/scripts/add_contributors.py` adds the people to thank, without the owner, bots and AI assistants. Do not edit it; a new commit type needs a group in `cliff.toml`.
- A release needs at least two assets: Gemini CLI treats a single one as an extension archive and fails to install.
- Skill text is in English.
- `CONTRIBUTING.md` explains checks, sources and releases to people: keep it in step with this file. After changing the skill `description`, test it with `tests/trigger_queries.json`.
- `README.md` shows only the main install commands; `docs/install.md` has all agents, updates and rollback. Change both together. Command blocks in them are for pasting: one task per block, no `#` comments (zsh runs them as commands) and no placeholders. The release workflow updates the tags in them.
- A line that explains something the scanner looks for (such as HTML comments) trips it. Its exact text is listed in `REVIEWED`, so editing that line means updating the entry too.
- Every new entry in `PATTERNS` needs a case in `ScanText.test_bad_lines`; the test fails otherwise.
- `tests/agent_skills.py` holds the Agent Skills specification as checks; its docstring is the checklist. `spec-watch.yml` compares `SPEC_COMMIT` with upstream weekly and opens an issue on changes: review them, update the checks and their cases in `tests/test_agent_skills.py`, then raise `SPEC_COMMIT`.
- `spec-watch.yml` also runs `.github/scripts/check_docs.py`: it compares the GitHub Docs pages in `WATCHED` with `DOCS_COMMIT` and opens an issue on changes. Review them, correct the references, then raise `DOCS_COMMIT`. A new source page in `references/` goes into `WATCHED` too.
- Every file in `scripts/`, `references/` and `assets/` must be named in `SKILL.md` by its path from the skill root, and every script must support `--help`. External actions must be pinned as `@<40-character SHA> # vX.Y.Z`. Get the value from `python3 .github/scripts/resolve_action.py owner/repo`, never from memory.
- `.github/scripts/resolve_action.py` is a copy from `atlet99/github-actions-skill` and serves only the workflows here. Fix it there first, then copy it with its test.
- Facts in `references/` have a date or a source. Facts marked *tested* were rendered with `gh api markdown -f mode=gfm`, and those about Mermaid and math commands on a file page in the browser, because the API does not draw them (formulas in Chrome, Firefox and Safari: each draws MathML differently): render again before changing them, and keep `tests/test_check.py` in step. Platform changes are collected in `references/contexts.md`; update the month in the skill `description` after a full review.
- `check.py` only reads files: no subprocess, no network, standard library only. `tests/security_check.py` enforces this. The anchors in `tests/test_check.py` come from GitHub's renderer, not from our own rules.
- `docs/example/before.md` is broken on purpose, and `after.md` links to files of another project, so neither is checked.
- `SECURITY.md` describes what the scripts run, which hosts they contact and what CI checks. Update it when any of that changes.
- `triage.yml` labels pull requests by title type and changed paths: update its patterns when files move. It runs with a write token, so it must never use code from a pull request.
- Labels live in `.github/labels.json`; `labels.yml` creates them after a merge. GitHub silently drops unknown labels in issue forms, so add new ones to that file (a test checks this). `version: X.Y.Z` labels are created by `triage_issue.py`.
- `issues.yml` runs `.github/scripts/triage_issue.py` on untrusted text with a write token: take labels only from its tables, never repeat issue text in comments. Its `ANSWER_LABELS` must match the fields and options of the issue forms. `stale.yml` sets the expiry periods; `CONTRIBUTING.md` and `labels.json` repeat them.
- `*.skill` is a packed archive, ignored by git and not the source.

## Commit messages

One line only, with no body, footer or trailers: `[TYPE] - description;`. The only exception is `Co-authored-by` for another person: release notes credit contributors by it, so keep it when squashing.

- English, imperative mood, at most 130 characters including the final `;`. Exactly one space on each side of the hyphen, nothing after the semicolon.
- Name the real change (feature, module, behavior), not a list of files or a generic word like "changes". Join at most two closely related themes with "and".
- No scope, quotes, backticks, Markdown or emojis.

| TYPE | Use for |
| --- | --- |
| `ADD` | New file, module, config or resource |
| `UPD` | Change to existing config, data or dependency list |
| `FIX` | Small correction of wrong behavior |
| `BUGFIX` | Clear defect with a known cause (race, crash, leak) |
| `FEATURE` | New user-facing capability |
| `REFACTOR` | Restructuring without behavior change |
| `STYLE` | Formatting, naming or import order only |
| `LINT` | Linter or static analysis configuration and fixes |
| `RULE` | Validation, policy or business rule |
| `CI` | Pipelines, workflows, build automation |
| `INIT` | First commit, project scaffolding |
| `DOCS` | Documentation only |
| `TEST` | Tests only; if source changed too, choose by the source |

Choose the type and description from the substantive change, judged by meaning and not by line count. Do not mention noise when anything substantive is present. Noise is: version bumps, generated `requirements.txt`, `CHANGELOG.md`, `README.md`, `.gitignore`, whitespace and formatting.

If everything in the diff is noise:

- version bump, alone or with the changelog or lock file: `[UPD] - bump version to X.Y.Z;`
- only the lock file: `[UPD] - update lockfile;`
- only `CHANGELOG.md` or `.gitignore`: `[UPD] - bump CHANGELOG;`, `[UPD] - bump gitignore;`
- only `README.md`: `[DOCS] - <what changed in readme>;`
- only generated files: `[UPD] - regenerate <what>;`

Examples:

```text
[FIX] - fix anchors of headings with emoji in checker;
[RULE] - add security check for hidden characters in skill files;
[CI] - add weekly zizmor audit of workflows;
```
