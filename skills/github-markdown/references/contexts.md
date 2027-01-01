# Where things work

Facts come from GitHub Docs, read on 2027-01-02, unless marked *tested*: those were rendered with GitHub's Markdown API on the same day.

## By place

"Comments" means the text of issues, pull requests and discussions, and the comments on them.

| Feature | Files | Comments | Wikis |
|---|---|---|---|
| Newline inside a paragraph | Ignored | Line break | Not documented |
| Diagrams, maps, 3D models, math | Yes | Yes | Yes |
| Footnotes | Yes | Yes | No |
| Color sample for `` `#0969DA` `` | No | Yes | No |
| `#123`, `GH-123`, commit SHAs become links | No | Yes | No |
| `@name` notifies | No | Yes | No |
| Checkboxes can be clicked | No | Yes | No |
| Permalink to lines shows the code | No | Yes, same repository only | No |
| Relative links and images | Yes | Images through `../blob/`, see `references/syntax.md` | Use full URLs |

If a place is not listed, such as release notes or a project description, check by rendering or say that it is not verified.

Markdown also does not work in the titles of issues and pull requests, and a backslash is shown there as is.

Sources: [basic syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax), [autolinks](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/autolinked-references-and-urls), [permalinks](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-a-permanent-link-to-a-code-snippet).

## References in comments

| Write | Links to |
|---|---|
| `#26`, `GH-26` | Issue, pull request or discussion here |
| `octo-org/octo-repo#26` | The same in another repository |
| Full SHA, `octocat@SHA`, `octo-org/octo-repo@SHA` | Commit, shortened |
| `@octocat`, `@octo-org/team` | Person or team; notified only with read access |
| `@octo-org/ent:team-slug` | Enterprise team |

- In a list, a reference to an issue or pull request shows its title and state. Put it alone in the item: `- #26`, without repeating the title by hand.
- To link without leaving a backlink in the other issue, replace `github.com` with `redirect.github.com` in the URL.
- To mention a number without a link, put it in backticks.
- Link code by commit, not by branch: press <kbd>y</kbd> on the file page, then select lines. The URL ends in `#L5-L10`. For a Markdown file add `?plain=1` before `#L5`.

## Closing issues from a pull request

`close`, `closes`, `closed`, `fix`, `fixes`, `fixed`, `resolve`, `resolves`, `resolved`, in any case, with an optional colon.

- Repeat the word for every issue: `Closes #10, closes #11`. In `Closes #10, #11` only the first is closed.
- Put it in the description. In a commit message it closes the issue but does not link the pull request.
- It works only when the pull request targets the default branch. Otherwise GitHub ignores it.
- Write `Part of #10` when work remains.

Source: [linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue).

## Attachments

Files are attached in the browser, by dragging or pasting. GitHub puts the link into the text.

| Type | Limit |
|---|---|
| Images and GIFs | 10 MB |
| Video (`.mp4`, `.mov`, `.webm`; H.264 plays most widely) | 10 MB, or 100 MB if the repository owner has a paid plan |
| Everything else | 25 MB |

In a public repository anyone can open an attachment without signing in. In a private one, only people with access.

Source: [attaching files](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files).

## Files GitHub looks for

- README: shown from `.github/`, then the root, then `docs/`. The first one found wins, so a README in `.github/` hides the one in the root. Content beyond 500 KiB is cut off.
- Community files (`CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md`, `ACCESSIBILITY.md`): the same three places. If a repository has none, GitHub uses the one from the owner's public repository named `.github`.
- Templates work only from the default branch.

Sources: [READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes), [default community files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file).

## What you may remember wrong

| Outdated or never true | Now |
|---|---|
| A fenced `[tasklist]` block | [Retired](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/about-tasklists). Use a plain `- [ ]` list or sub-issues |
| Image URLs ending in `#gh-dark-mode-only` | Use `<picture>`, see `references/syntax.md` |
| Issue forms cannot take files | They have an [`upload` field](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema#upload) |
| Nowhere to state accessibility | [`ACCESSIBILITY.md`](https://github.blog/changelog/2026-10-01-accessibility-statements-highlighted-on-repository-overview/) is shown on the repository page since October 2026. GitHub Enterprise Server: from 3.24 |
| Alerts can have a custom title or sit in `<details>` | They cannot (*tested*) |
| Footnotes do not work in alerts or tables | They do (*tested*) |

GitHub Enterprise Server gets features later. If the user is on it, switch the documentation page to their version.
