"""Report changes in the Agent Skills specification since the commit our checks follow.

Prints a Markdown report, or nothing if there is nothing to review. Used by spec-watch.yml.
Reads only the list of changed files from the GitHub API; downloads and runs no upstream code.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

UPSTREAM = "agentskills/agentskills"
WATCHED = ("docs/specification.mdx", "docs/skill-creation/", "skills-ref/src/")


def reviewed_commit(root):
    text = (root / "tests/agent_skills.py").read_text(encoding="utf-8")
    match = re.search(r'^SPEC_COMMIT = "([0-9a-f]{40})"$', text, re.M)
    if not match:
        raise SystemExit("tests/agent_skills.py: SPEC_COMMIT with a full SHA not found")
    return match[1]


def report(commit, comparison):
    # GitHub also serves commits of forks by SHA, so being able to open one proves nothing.
    # Only "identical" or "ahead" means that the commit is part of the upstream main branch.
    if comparison["status"] not in ("identical", "ahead"):
        return (
            f"The reviewed commit `{commit}` is not in the history of `{UPSTREAM}` main "
            f"(status: {comparison['status']}). The history was rewritten or the commit is not "
            "from this repository. Find out why before trusting it.\n"
        )
    names = {
        name
        for file in comparison["files"]
        for name in (file["filename"], file.get("previous_filename", ""))
        if name.startswith(WATCHED)
    }
    # The API returns at most 300 files, so a longer list may hide a watched one.
    if not names and len(comparison["files"]) < 300:
        return ""
    # shortcut: one API page is 250 commits; after more, the next run reports the rest.
    newest = comparison["commits"][-1]["sha"]
    files = "".join(f"- `{name.replace('`', '')}`\n" for name in sorted(names))
    return (
        "The Agent Skills specification changed after the commit our checks follow.\n\n"
        f"[Review the changes](https://github.com/{UPSTREAM}/compare/{commit}...{newest})\n\n"
        f"{files or '- more than 300 files changed, see the link'}\n"
        "Then update the checks in `tests/agent_skills.py` if a rule changed, and set:\n\n"
        f'```python\nSPEC_COMMIT = "{newest}"\n```\n'
    )


if __name__ == "__main__":
    commit = reviewed_commit(Path(__file__).resolve().parents[2])
    result = subprocess.run(
        ["gh", "api", f"repos/{UPSTREAM}/compare/{commit}...main"],
        check=True,
        stdout=subprocess.PIPE,
        text=True,
    )
    sys.stdout.write(report(commit, json.loads(result.stdout)))
