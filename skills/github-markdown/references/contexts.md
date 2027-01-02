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

More places that take Markdown:

- **Job summary of a workflow:** append to `$GITHUB_STEP_SUMMARY` with `>>`; a single `>` erases what the step wrote before. At most 1 MiB per step, or the upload fails. Source: [workflow commands](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#adding-a-job-summary).
- **Milestone descriptions, project READMEs and project status updates.**
- **Forms:** the text of `markdown` fields and the descriptions of other fields.
- **Release notes:** everyone mentioned with `@` appears in the Contributors section.

If a place is not listed, such as the description of a repository, check by rendering or say that it is not verified.

The text of an issue, pull request or comment can have up to 65536 characters. GitHub's documentation does not say so; the API answers ["Body is too long"](https://github.com/ArtiomTr/jest-coverage-report-action/issues/404). Put long logs into an attachment.

**Front matter:** a block between two `---` lines at the start of a file is shown as a table above the text (*tested*). In a comment it becomes a line and a large heading, so leave it out there.

**Other sites:** a README is often shown by a package registry too, with another renderer. If the project is published, use full URLs for images and links in it, and do not rely on alerts, Mermaid or `<picture>`. How that site shows it is not verified: say so.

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
- `Duplicate of #26` as a new comment marks the issue as a duplicate. It needs write access. Source: [duplicates](https://docs.github.com/en/issues/tracking-your-work-with-issues/administering-issues/marking-issues-or-pull-requests-as-a-duplicate).
- `JIRA-123` and the like become links if an administrator has set up [autolinks](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/configuring-autolinks-to-reference-external-resources). An administrator sees them with `gh repo autolink list`.
- To mention a number without a link, put it in backticks.
- Link code by commit, not by branch: press <kbd>y</kbd> on the file page, then select lines. The URL ends in `#L5-L10`. For a Markdown file add `?plain=1` before `#L5`.

## Closing issues from a pull request

`close`, `closes`, `closed`, `fix`, `fixes`, `fixed`, `resolve`, `resolves`, `resolved`, in any case, with an optional colon.

- Repeat the word for every issue: `Closes #10, closes #11`. In `Closes #10, #11` only the first is closed.
- Put it in the description. In a commit message it closes the issue but does not link the pull request.
- It works only when the pull request targets the default branch. Otherwise GitHub ignores it.
- Write `Part of #10` when work remains.

Source: [linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue).

## Links that fill in a form

For a "Report a bug" link in a README, or a pull request with its own template:

- `https://github.com/OWNER/REPO/issues/new?template=1-bug.yml&title=Crash+on+start`. Also `labels`, `assignees`, `milestone`, `projects` and `body`. In an issue form, the `id` of a text field is a parameter too.
- `https://github.com/OWNER/REPO/compare/main...BRANCH?quick_pull=1&template=release.md`. The template is in `.github/PULL_REQUEST_TEMPLATE/`.

Use `+` or `%20` for a space and `%0A` for a new line. A parameter that the reader has no permission for, such as `labels`, gives a 404, so leave those out of public links. Sources: [issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue#creating-an-issue-from-a-url-query), [pull requests](https://docs.github.com/en/pull-requests/reference/using-query-parameters-to-create-a-pull-request).

## Attachments

In the browser, drag or paste a file and GitHub puts the link into the text. Images and videos can also be attached with `gh issue` and `gh pr` (`create`, `edit`, `comment`), which needs push access:

```bash
gh pr comment 12 --body-file report.md --attach shots/before.png
```

If the text already contains `![Before](shots/before.png)`, `gh` replaces the path with the uploaded address. Otherwise the file goes to the end; `--attach 'a.png#Alt text'` sets its alt text. A video becomes a player only as `![](demo.mp4)` in a paragraph of its own.

| Type | Limit |
|---|---|
| Images and GIFs | 10 MB |
| Video (`.mp4`, `.mov`, `.webm`; H.264 plays most widely) | 10 MB, or 100 MB if the repository owner has a paid plan |
| Everything else | 25 MB |

In a public repository anyone can open an attachment without signing in. In a private one, only people with access.

Sources: [attaching files](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files), [with `gh`](https://docs.github.com/en/github-cli/github-cli/attaching-files-with-github-cli).

## Artifacts of issues and pull requests

Public preview as of January 2027, so check the documentation before use. Publishing one is posting: ask first.

- **Issue:** a Markdown document, plan, link or HTML page kept next to the issue, with version history. It suits a plan or research that would get lost in comments. `gh issue artifact` needs GitHub CLI 2.103.0 or newer. Deleting one also deletes its history. Source: [issue artifacts](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/using-artifacts-with-issues).
- **Pull request:** a Markdown or HTML report in the Artifacts tab, such as test results or screenshots, tied to a commit. It needs the `github/gh-pr-artifact` extension. Source: [pull request artifacts](https://docs.github.com/en/pull-requests/reference/pull-request-artifacts).

## Wikis

- A wiki is a separate repository, `OWNER/REPO.wiki.git`. Only its default branch is shown.
- The file name is the page title. Do not use `\ / : * ? " < > |` in it. `_Sidebar.md` and `_Footer.md` appear on every page.
- Search engines index only wikis that have at least 500 stars and do not allow public editing. For documentation that must be found, use files or GitHub Pages.

Source: [wikis](https://docs.github.com/en/communities/documenting-your-project-with-wikis/about-wikis).

## Files GitHub looks for

- README: shown from `.github/`, then the root, then `docs/`. The first one found wins, so a README in `.github/` hides the one in the root. Content beyond 500 KiB is cut off.
- Community files (`CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md`, `ACCESSIBILITY.md`): the same three places. If a repository has none, GitHub uses the one from the owner's public repository named `.github`.
- Markdown and Mermaid previews: normally up to 2 MB, and complex files may time out earlier ([limits](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits)).
- `CITATION.cff` in the root adds "Cite this repository" with APA and BibTeX ([format](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files)). `.github/FUNDING.yml` adds the Sponsor button.
- There is no default for `LICENSE`: every repository needs its own.
- Templates work only from the default branch. If a repository has anything valid in `.github/ISSUE_TEMPLATE/`, nothing from the default one is used.

Sources: [READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes), [default community files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file).

## What you may remember wrong

| Outdated or never true | Now |
|---|---|
| A fenced `[tasklist]` block | [Retired](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/about-tasklists). Use a plain `- [ ]` list or sub-issues |
| Image URLs ending in `#gh-dark-mode-only` | Use `<picture>`, see `references/syntax.md` |
| Issue forms cannot take files | They have an [`upload` field](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema#upload) |
| Nowhere to state accessibility | [`ACCESSIBILITY.md`](https://github.blog/changelog/2026-10-01-accessibility-statements-highlighted-on-repository-overview/) is shown on the repository page since October 2026. GitHub Enterprise Server: from 3.24 |
| Alerts can have a custom title or sit in `<details>` | They cannot (*tested*) |
| `` $`...`$ `` and `math` are the same as `$...$` and `$$` | Markdown damages the latter, see `references/diagrams-and-math.md` |
| Mermaid on GitHub is years behind | It was 12.4.1 on 2027-01-02 (*tested*) |
| Footnotes do not work in alerts or tables | They do (*tested*) |

GitHub Enterprise Server gets features later. If the user is on it, switch the documentation page to their version.
