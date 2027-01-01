# Example: fixing a broken README

[`before.md`](before.md) was written for this example with common mistakes. [`after.md`](after.md) is what the agent produced, unedited. Links inside them lead to files of the example project, so they do not work here.

| | |
| :--- | :--- |
| Date | 2027-01-02 |
| Agent | Claude Code subagent, Claude Sonnet, one run |
| Skill | 1.0.0, shortly before its release |
| Project | A small Python command-line tool: `pyproject.toml`, one module, `docs/formats.md`, `LICENSE` and a CI workflow |
| Request | “Fix README.md: half of it renders wrong on GitHub. Keep it short.” |

## Result

Checked with `check.py` inside the example project:

| | Before | After |
| :--- | ---: | ---: |
| Errors | 9 | 0 |
| Warnings | 2 | 0 |

## Limits

- This shows a result with the skill. It is not a comparison with an agent without it.
- The agent was told to read the skill. It read `SKILL.md` and a part of `references/documents.md`.
- The agent removed the link to issue 12 and the missing screenshot, and said so in its report. The address of the repository was not available to it.
- After this run two sentences were added to `SKILL.md`: what to do with links to missing files, and how to call the script.
