# Contributing

Corrections, new facts and better wording are welcome. Agents act on this text in other people's repositories, so every claim needs a source and every change gets a review.

| You want to | Do this |
| :--- | :--- |
| Report outdated advice, a bug or an install problem | [Open an issue](https://github.com/atlet99/github-markdown-skill/issues/new/choose) |
| Fix something small | Open a pull request |
| Add a topic, template or script | Open an issue first, so that no work is wasted |
| Report a vulnerability | Use [private reporting](https://github.com/atlet99/github-markdown-skill/security/advisories/new), not an issue |

## Set up

You need Python 3.13, `git` and [GitHub CLI](https://cli.github.com). Fork the repository, clone your fork, then:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --require-hashes --only-binary :all: -r requirements.txt
```

## Make a change

1. Create a branch from a fresh `main`, one topic per branch: `fix/emoji-anchors`, `docs/wiki-links`.
2. Edit. The skill is in [`skills/github-markdown`](skills/github-markdown): mandatory rules go to `SKILL.md`, details to `references/`. Write in English, and only what an agent would get wrong without it.
3. Run the same checks as CI:

   ```bash
   source .venv/bin/activate
   python tests/security_check.py
   python tests/validate.py
   python -m unittest discover -s tests
   python skills/github-markdown/scripts/check.py ./*.md .github docs/install.md docs/example/README.md skills/github-markdown/SKILL.md skills/github-markdown/references
   python .github/scripts/resolve_action.py --verify .github skills
   ruff check .
   ruff format --check .
   zizmor .github
   ```

4. Commit. Every commit must be [signed](https://docs.github.com/en/authentication/managing-commit-signature-verification/signing-commits).
5. Open a pull request titled `[TYPE] - description;`, for example `[FIX] - fix anchors of headings with emoji in checker;`. The types are listed in [AGENTS.md](AGENTS.md#commit-messages). The title becomes the changelog entry.

Labels and the assignee are set automatically. The maintainer merges by squash.

The release notes thank everyone whose commits are in the release, co-authors included. To credit someone you worked with, add a [`Co-authored-by`](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/creating-a-commit-with-multiple-authors) line to the commit.

> [!NOTE]
> Merging a change to `skills/github-markdown/`, `opencode.js` or `package.json` publishes a release that cannot be undone. Do not raise the version, create tags or edit `CHANGELOG.md` by hand.

## Facts and links you can trust

**Link to the source.** Use GitHub documentation or the GitHub changelog, and put the link in the pull request. A blog post, a forum answer or a model's memory is a hint, not a source. If you checked something in practice, say how. If you could not check it, say that too.

**Link to a commit, not a branch.** A branch link shows different text tomorrow. Press <kbd>y</kbd> on a GitHub file page to get a permanent link with the full 40-character SHA.

**Check that the commit belongs to the repository.** GitHub also opens commits of forks under the address of the original repository, so a link that works proves nothing. Compare the commit with the main branch:

```bash
gh api repos/agentskills/agentskills/compare/83021e2be457a9b6679148719c1f6074f0ad975e...main --jq .status
```

`identical` or `ahead` means the commit is in the history of `main`. `diverged` means it is not: do not rely on it.

**Check how GitHub renders it.** Documentation does not cover every case. Render a fragment with GitHub's own engine and mark the fact as *tested* in the references:

```bash
gh api markdown -f mode=gfm -f text="> [!NOTE] Title"
```

**Never type the SHA of an action from memory.** For the workflows of this repository, let the script find a safe version:

```bash
python3 .github/scripts/resolve_action.py actions/checkout
```

## What is checked

| What | How | When |
| :--- | :--- | :--- |
| Format by the [Agent Skills specification](https://agentskills.io/specification) | [`tests/agent_skills.py`](tests/agent_skills.py), with the checklist at the top | Every pull request |
| Dangerous content, unknown files, hosts and imports | [`tests/security_check.py`](tests/security_check.py) | Every pull request, weekly |
| Broken links and markup in our own documents | [`check.py`](skills/github-markdown/scripts/check.py) | Every pull request, weekly |
| Pinned actions: SHA matches the tag, no known advisories | `resolve_action.py --verify` | Every pull request, weekly |
| New versions of CI actions and tools | Dependabot | Weekly |
| Changes in the specification itself | [`spec-watch.yml`](.github/workflows/spec-watch.yml) opens an issue | Weekly |
| Changes in the GitHub documentation the skill is based on | The same workflow opens an issue with the changed pages | Weekly |
| Clear text, and whether the skill activates when needed | You, see below | When you change them |

The security check works by allowlist. If it rejects something legitimate, extend the list in the same pull request and explain why.

### Size

`SKILL.md` must stay under 500 lines and about 5000 tokens. Tokens are estimated as 4 characters each, because every model counts differently. The file is at about a third of the limit, so the estimate is precise enough; near the limit, move details to `references/`.

### Activation

An agent decides whether to load the skill by its `description` alone. If you change it, test it with [`tests/trigger_queries.json`](tests/trigger_queries.json): ten requests that need the skill and ten similar ones that do not.

1. Install your version of the skill in an agent.
2. Send each request in a new session and note whether the skill was loaded.
3. Repeat a few times: models do not answer the same way every time.
4. Put the result in the pull request, with the agent and model you used.

Fix the description in general terms. Do not copy words from a failed request into it. The specification has a [guide](https://agentskills.io/skill-creation/optimizing-descriptions) on this.

### Clarity

Give an agent a real task that your change affects, once with the old text and once with the new one. Read what it did, not only the result: skipped or misread steps show which sentence to fix.

## Issues

Every issue starts from a form. Then [`issues.yml`](.github/workflows/issues.yml) adds labels from the answers, fills in the latest release if the version is empty, and points to similar issues. It never closes anything: a maintainer decides.

| Label | Meaning | Expires |
| :--- | :--- | :--- |
| `needs triage` | Not reviewed yet. A maintainer removes it, or it goes away with any label below | Never |
| `needs info` | Waiting for the author. Removed when the author comments | Stale after 14 days, closed 14 days later |
| `confirmed`, `help wanted`, `good first issue`, `keep open`, or any assignee | Accepted | Never |
| None of these | Reviewed, but not confirmed | Stale after 60 days, closed 14 days later |

The comment on a `stale` issue gives the closing date. Any comment cancels it, and a comment by the author reopens an expired issue.

### From an issue to a release

1. A maintainer adds `confirmed` and an assignee, so the issue does not expire.
2. The work goes into a branch from a fresh `main`.
3. The pull request description starts with `Closes #16`. GitHub then [links the two](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue): the issue shows the pull request under **Development**.
4. Merging into `main` closes the issue, and triage removes its status labels.
5. If the change is released, the version is in the [changelog](CHANGELOG.md).

| In the description | Effect |
| :--- | :--- |
| `Closes #16` (also `Fixes`, `Resolves`) | Closes the issue on merge |
| `Closes #16, closes #17` | Closes both; the word is needed before each number |
| `Part of #16` | Only a mention: the issue stays open |

Put the keyword in the description, not in the title or a commit: the title becomes the changelog entry, and a keyword in a commit does not link the pull request. It works only for pull requests into `main`.

### Duplicates and labels

To close a duplicate, choose **Close as duplicate**: the `duplicate` label is added by itself. Labels are listed in [`labels.json`](.github/labels.json); edit that file, not the repository settings.

## Releases

The [release workflow](.github/workflows/release.yml) runs after a merge that changed `skills/github-markdown/`, `opencode.js` or `package.json`:

1. picks the version: `[FEATURE]` or `[ADD]` raises the minor version, anything else the patch version;
2. writes it to `SKILL.md`, the manifests, both marketplaces, the README and `docs/install.md`, and runs the checks;
3. signs the package, updates `CHANGELOG.md`, creates the tag and publishes the release.

For a major version, the maintainer sets the number by hand in all of these files and runs `claude plugin validate . --strict` first. Mistakes are fixed in the next version.

To preview the next changelog entry:

```bash
.venv/bin/git-cliff --unreleased
```

## License

Your contribution is published under the [MIT license](LICENSE).
