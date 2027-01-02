# GitHub Markdown Skill

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner-dark.svg">
  <img src="docs/images/banner-light.svg" width="880" alt="Changes the skill makes: an alert that renders, a working anchor, an escaped pipe in a table">
</picture>

[![Validate](https://github.com/atlet99/github-markdown-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/atlet99/github-markdown-skill/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/atlet99/github-markdown-skill)](https://github.com/atlet99/github-markdown-skill/releases/latest)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-specification-informational.svg)](https://agentskills.io/specification)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

An [Agent Skill](https://agentskills.io) that teaches coding agents to write, review and fix Markdown for GitHub.

Broken Markdown gives no error: an alert turns into a quote, a link leads nowhere, a table loses a cell. The same text also renders differently in a file, a comment and a wiki. With this skill your agent knows what works where and checks the result.

[Ask](#what-can-i-ask-for) · [Example](#before-and-after) · [Install](#install) · [First check](#run-a-first-check) · [What it covers](#what-it-covers) · [Security](#security) · [Contribute](#contributing)

## What can I ask for?

Ask in plain words. The skill activates by itself.

| You have | Ask your agent | You get |
| :--- | :--- | :--- |
| A project without a README | “Write a README for this project” | A short one, with commands and versions taken from your code |
| A document that looks wrong on GitHub | “Fix README.md, half of it renders wrong” | Working alerts, tables, anchors and links |
| A process that is hard to explain | “Draw how a release works” | A Mermaid diagram that fits the page, and its point in the text |
| Empty bug reports | “Add a bug report form” | An issue form with the current field types, file upload included |
| A list of commits | “Write release notes for v2.0” | Notes about what changed for users, breaking changes first |

The agent edits the files, runs the checker and reports what it could not check. The skill tells it not to invent facts, and to ask you before posting anything to GitHub.

## Before and after

One request to Claude Sonnet with the skill: “Fix README.md: half of it renders wrong on GitHub. Keep it short.” An excerpt of the result:

```diff
-> [!WARNING] Python
-> Needs Python 3.8 or newer.
+You need Python 3.11 or later.

-| Option | Default | Meaning |
-|---|---|
-| --rows | 5 | Rows to show |
-| --delimiter | , | Separator, `;` or `|` |
+| Option | Default | Meaning |
+| :--- | :--- | :--- |
+| `--rows` | `5` | Rows to show |
+| `--delimiter` | `,` | Separator, for example `;` or `\|` |

-See **formats** [here](docs/format.md).
+More about separators: [formats](docs/formats.md).
```

Before, the table was not a table, the alert was a plain quote, and the links led nowhere. The agent also found the real Python version in `pyproject.toml`. The checker reported 9 errors before and none after. See [both files and how this was made](docs/example/README.md).

## Install

Claude Code:

```bash
claude plugin marketplace add atlet99/github-markdown-skill
claude plugin install github-markdown-skill@github-markdown-skill
```

Codex:

```bash
codex plugin marketplace add atlet99/github-markdown-skill
codex plugin add github-markdown-skill@github-markdown-skill
```

OpenCode 2:

```bash
opencode plugin add 'github:atlet99/github-markdown-skill#semver:*'
```

Cursor, Antigravity, Cline and Amp, with [GitHub CLI](https://cli.github.com) in your project:

```bash
gh skill install atlet99/github-markdown-skill github-markdown --agent universal
```

**[All agents, updates and rollback](docs/install.md)**: also GitHub Copilot CLI, VS Code, Gemini CLI, Pi, Kiro, Roo Code and installation without GitHub CLI.

You get the latest [release](https://github.com/atlet99/github-markdown-skill/releases). What changed is in the [changelog](CHANGELOG.md).

## Run a first check

The agent runs this script by itself, but you can also start it by hand. In a project where the skill is in `.agents/skills/`:

```bash
python3 .agents/skills/github-markdown/scripts/check.py .
```

It finds broken links and anchors, and markup that GitHub shows as plain text. It works offline and changes no files. It does not check external links or the syntax of diagrams.

| Exit code | Meaning |
| :--- | :--- |
| 0 | No errors; there may be warnings |
| 1 | Errors found, see the output |
| 2 | Nothing was checked: no Markdown files here |

## What it covers

| Topic | What your agent gets |
| :--- | :--- |
| [Contexts](skills/github-markdown/references/contexts.md) | What works in files, comments and wikis, autolinks, closing keywords, attachments, artifacts, job summaries, wikis, recent platform changes |
| [Syntax](skills/github-markdown/references/syntax.md) | Anchors, lists, tables, images for dark mode, alerts, footnotes, HTML, and the trap in each |
| [Code](skills/github-markdown/references/code.md) | Inline code and blocks, languages, diffs, terminal colors, code in tables and side by side |
| [Diagrams and math](skills/github-markdown/references/diagrams-and-math.md) | Mermaid types and what breaks them, maps, 3D models, formulas that survive Markdown, and the LaTeX commands GitHub supports |
| [Documents](skills/github-markdown/references/documents.md) | README, community files, issue forms, pull requests, release notes, style and accessibility |
| [Templates](skills/github-markdown/assets/templates) | README, pull request template, issue form |
| [Script](skills/github-markdown/scripts/check.py) | `check.py` finds what GitHub would show wrong, common mistakes in formulas and Mermaid included. With `--comment` it checks the text of an issue, pull request or release |

The script needs only `python3`. [`gh`](https://cli.github.com) is optional: with it the agent can render a fragment exactly as GitHub does.

## Security

> [!IMPORTANT]
> A skill runs with your agent's permissions. Read it before installing, and pin it to a version you have reviewed.

Releases are immutable and signed by GitHub Actions, without long-lived keys. Check one before installing:

```bash
gh release verify v1.1.2 --repo atlet99/github-markdown-skill
```

<details>
<summary>Verify the downloaded package</summary>

```bash
gh release download v1.1.2 --repo atlet99/github-markdown-skill --pattern github-markdown.skill
gh attestation verify github-markdown.skill --repo atlet99/github-markdown-skill --signer-workflow atlet99/github-markdown-skill/.github/workflows/release.yml
```

</details>

[SECURITY.md](SECURITY.md) lists what the scripts run, which hosts they contact, what CI checks and how to report a vulnerability.

## Contributing

Found outdated advice? [Open an issue](https://github.com/atlet99/github-markdown-skill/issues/new/choose) with a link to the source. To change something yourself, read [CONTRIBUTING.md](CONTRIBUTING.md).

## Star history

<a href="https://star-history.com/#atlet99/github-markdown-skill&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=atlet99/github-markdown-skill&type=Date&theme=dark">
    <img src="https://api.star-history.com/svg?repos=atlet99/github-markdown-skill&type=Date" width="600" alt="Chart of GitHub stars over time">
  </picture>
</a>

## License

[MIT](LICENSE) © Abdurakhman Rakhmankulov ([@atlet99](https://github.com/atlet99))
