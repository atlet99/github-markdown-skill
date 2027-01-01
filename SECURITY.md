# Security

## Reporting a vulnerability

Use [private vulnerability reporting](https://github.com/atlet99/github-markdown-skill/security/advisories/new). Please do not open a public issue.

## What the skill does on your machine

The skill is instructions plus one script. The script does not modify your files, and the skill ships no hooks, MCP servers or bundled dependencies.

| Component | Runs | Network |
| --- | --- | --- |
| `scripts/check.py` | Reads the Markdown files you name and checks that the files they link to exist. Starts no other programs | None |
| [`opencode.js`](opencode.js), only in OpenCode 2 | Reads `SKILL.md` and registers the skill. Runs inside OpenCode, without dependencies or install scripts | None |
| `SKILL.md`, `references/` | Nothing by themselves. They suggest `gh api markdown` to see how GitHub renders a fragment; it sends that text to GitHub with your existing credentials | Links to GitHub documentation, for reference only |

The skill tells the agent to edit documents when you ask for it, to get your consent before posting anything to GitHub, and to ask before sending private text for rendering. These are instructions to a model, not an enforced boundary: keep your agent's own permission prompts and sandbox on.

The skill does not request pre-approved tools (`allowed-tools`).

## Automated checks

[`tests/security_check.py`](tests/security_check.py) runs on every push and pull request, and weekly. It fails if the skill contains:

- hidden or control characters, encoded blobs, HTML comments in Markdown, binary files or symlinks;
- prompt injection phrases, commands that run when the skill loads, or references to agent memory and settings files;
- downloads piped to a shell, reverse shells, destructive commands, credential paths or secrets;
- links to hosts outside a short allowlist, or templates with actions not pinned to a full commit SHA;
- Python that imports anything outside an allowlist without network or subprocess modules, or evaluates dynamic code;
- an OpenCode plugin that imports anything except two Node.js file modules, uses the network or adds npm scripts or dependencies;
- new plugin components (hooks, MCP servers, commands, agents) or unknown frontmatter and manifest fields.

CI also verifies every action pinned in the workflows: the SHA must match its tag, and the version must have no known advisory. The weekly run catches new advisories.

CI also runs `ruff` with its security rules, and `zizmor` on the workflows. The tools are installed from hash-pinned wheels.

[`spec-watch.yml`](.github/workflows/spec-watch.yml) compares the Agent Skills specification with the commit our checks follow every week. It opens an issue if the specification changed, or if that commit is no longer in the upstream history. It does the same for the GitHub documentation pages the skill is based on, by comparing file hashes. It reads only file names and hashes and runs no upstream code.

These checks catch mistakes and obvious attacks. They do not replace a human review of each change.

## Installing safely

- Read `SKILL.md`, `references/` and `scripts/` before installing.
- Pin to a [version](docs/install.md#about-versions) you have reviewed, and review the diff before updating.
- Verify the release. GitHub signs each immutable release, and the release workflow signs the package with a short-lived Sigstore certificate issued to that workflow. This proves where the files came from, not that they are safe.

## Guidance followed

The skill was written with these documents in mind. This is a self-assessment, not a certification:

- [Agent Skills specification](https://agentskills.io/specification)
- [OWASP Agentic Skills Top 10](https://owasp.org/projects/agentic-skills-top-10)
- [OWASP AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

The OWASP Universal Skill Format manifest, including its signature and content hash, is not provided: it is still a proposal and does not define how to compute or verify them.
