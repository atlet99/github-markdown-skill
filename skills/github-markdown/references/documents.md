# Documents

Contents: [README](#readme), [style](#style), [accessibility](#accessibility), [community files](#community-files), [issues](#issues), [issue forms](#issue-forms), [pull requests](#pull-requests), [release notes](#release-notes), [profile page](#profile-page)

## README

A visitor asks, in this order: what is it, is it for me, how do I try it, where is the rest. Answer in that order.

1. **Name and one sentence**: what it does and for whom. No slogans: "Converts CSV files to SQLite databases" and not "A blazing fast, modern data solution".
2. **Something to see**: a screenshot, a short example or its output.
3. **Install and first run**: requirements with versions, then commands that work when pasted into a clean environment.
4. **Usage**: the two or three most common tasks.
5. **Links**: documentation, changelog, contributing, security, where to ask.
6. **License**: the name and a link to the file.

Before writing, collect facts from the project: the package manifest (name, version, scripts, license), the entry point and `--help`, CI (supported versions, real test commands), environment variables in the code. If something is missing, ask, or leave it out and say so. Do not fill the gap with a guess.

- Keep it short enough to read. Move details to `docs/` and link to them.
- Badges: only those that help a decision, such as build status, version and license. Three or four at most.
- State limits and the status of the project honestly: experimental, maintained, archived.
- A table of contents by hand is useful only in a long file. GitHub has an outline for every file.
- When you improve an existing README, keep what is correct. Say what you removed and why.

## Style

- Start with the main thing: a busy reader takes the first lines and the headings.
- Headings name the content: "Install on Windows", not "Notes".
- Short sentences, active voice, "you". One term for one thing in the whole document.
- Write sentence case in headings: "Run the tests".
- Cut filler: "simply", "just", "easily", "powerful", "seamless", "in order to".
- Show placeholders in uppercase and explain each one: `https://github.com/OWNER/REPO`.
- Dates as `2027-01-02`. No "recently" and "new": they go stale.

## Accessibility

- Link text makes sense on its own: "installation guide", not "here" or a bare URL.
- Every image has alt text. For a diagram or chart, give its conclusion in the text.
- Heading levels go in order. Bold text is not a heading.
- Real lists with `-` or `1.`, not lines that start with an emoji or a dash typed by hand.
- Few emoji, and never as the only carrier of meaning: a screen reader reads out the name of each. Write "Yes" and "No" in tables, or add a word to the symbol.
- Do not rely on color or position: "the button on the right" needs its name too.

Source: [tips for an accessible README](https://github.blog/developer-skills/github/5-tips-for-making-your-github-profile-page-accessible/).

## Community files

| File | Answers |
|---|---|
| `CONTRIBUTING.md` | How to set up, test and submit a change |
| `SECURITY.md` | Supported versions and a private way to report |
| `CODE_OF_CONDUCT.md` | Rules of behavior and a contact that somebody reads |
| `SUPPORT.md` | Where to ask questions |
| `ACCESSIBILITY.md` | Goals, supported environments, known barriers, how to report one |

Create only those the user asked for or the project can keep. A contact that nobody reads is worse than no file. Where GitHub looks for them: `references/contexts.md`.

## Issues

- Title: the specific problem, without Markdown: "Login fails with a 500 when the email contains a plus sign".
- Bug: steps, expected result, actual result, version and environment. Logs go into a `text` block, long ones into `<details>`.
- Request: the problem first, then the proposal.
- One issue, one topic. Break large work into sub-issues.

## Issue forms

A form is `.github/ISSUE_TEMPLATE/NAME.yml` on the default branch. Required keys: `name`, `description`, `body`. Optional: `title`, `labels`, `assignees`, `type` (an issue type of the organization) and `projects` (`OWNER/NUMBER`).

| Field | For |
|---|---|
| `markdown` | Text that is not submitted |
| `input` | One line |
| `textarea` | Long text; `render: text` makes the answer a code block |
| `dropdown` | One answer, or several with `multiple: true` |
| `checkboxes` | Confirmations; `required` is set on each option |
| `upload` | Files; limit the types with `accept: ".png,.log"` |

- GitHub silently drops a label that does not exist in the repository.
- A `textarea` with `render` does not accept attachments or Markdown.
- Each `id` must be unique, and so must each `label`. Without an `id`, labels that differ only in punctuation (`Name` and `Name?`) collide.
- Put `"Yes"`, `"No"`, `"on"` and the like in quotes: YAML turns them into true and false, and GitHub rejects the form.
- At least one field must not be `markdown`. No `---` between the header and `body`.
- The chooser sorts templates by file name, `.yml` before `.md`. Number them to set the order: `1-bug.yml`, or `01-` from ten on.
- Require only what you cannot work without. Every required field costs reports.
- `config.yml` in the same directory sets `blank_issues_enabled` and links in `contact_links`.

A form for private vulnerability reports is `.github/VULNERABILITY_REPORT.yml`. It has the same syntax without `upload`, and `min_length` can require a minimum of text. Source: [vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository#customizing-the-vulnerability-reporting-form).

A discussion form has the same fields. It is `.github/DISCUSSION_TEMPLATE/CATEGORY_SLUG.yml`, with `body` required and only `title` and `labels` as other keys.

Sources: [form schema](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema), [issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms), [validation errors](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/common-validation-errors-when-creating-issue-forms), [discussion forms](https://docs.github.com/en/discussions/managing-discussions-for-your-community/syntax-for-discussion-category-forms).

## Pull requests

- First line: `Closes #10` if there is an issue. Keywords: `references/contexts.md`.
- Then what changes for the user and why. The diff already shows how.
- Say how it was checked and what was not.
- For visual changes, a table with "Before" and "After" images.
- Do not wrap lines: every newline is a break in a description.
- The template is `.github/pull_request_template.md`. Keep it to a few questions: long ones are deleted unread. Several templates go into `.github/PULL_REQUEST_TEMPLATE/`, and a link chooses one: `references/contexts.md`.

## Release notes

- Group by what it means to the reader: breaking changes first, then added, fixed, security.
- Write about the effect: "Large files no longer run out of memory", not "Refactor buffer".
- For every breaking change, say what to do.
- Link pull requests, and the full comparison: `https://github.com/OWNER/REPO/compare/v1.0.0...v1.1.0`.
- GitHub can generate a list of pull requests by label. `.github/release.yml` sets its groups (`changelog.categories`, with `"*"` as the label of the last one) and what to leave out (`changelog.exclude`). Source: [generated notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes).

## Profile page

The README in the root of a public repository named exactly like the account is shown on the profile. For an organization it is `profile/README.md` in its public `.github` repository. Widgets with statistics load images from third parties, which can break or slow down the page.
