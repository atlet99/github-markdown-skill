"""Report changes in the GitHub documentation pages that the skill is based on.

Prints a Markdown report, or nothing if there is nothing to review. Used by spec-watch.yml.
Compares only the hashes of files through the GitHub API; downloads and runs nothing from upstream.
"""

import json
import subprocess
import sys

UPSTREAM = "github/docs"
# The commit of 2026-12-31 up to which the skill was reviewed.
DOCS_COMMIT = "42fad8b6b5dc797ce1d89824228c5ef51e6b315e"

WRITING = "content/get-started/writing-on-github"
TEMPLATES = "content/communities/using-templates-to-encourage-useful-issues-and-pull-requests"
# A directory is watched with the files directly in it, so new pages are noticed too.
# Left out: the page about workflow commands, which changes often and gives us one fact.
WATCHED = (
    f"{WRITING}/getting-started-with-writing-and-formatting-on-github",
    f"{WRITING}/working-with-advanced-formatting",
    TEMPLATES,
    "content/communities/documenting-your-project-with-wikis",
    "content/discussions/managing-discussions-for-your-community/"
    "syntax-for-discussion-category-forms.md",
    "content/github-cli/github-cli/attaching-files-with-github-cli.md",
    "content/code-security/how-tos/report-and-fix-vulnerabilities/"
    "configure-vulnerability-reporting/configure-for-a-repository.md",
    "content/issues/tracking-your-work-with-issues/administering-issues/"
    "marking-issues-or-pull-requests-as-a-duplicate.md",
    "content/issues/tracking-your-work-with-issues/using-issues/creating-an-issue.md",
    "content/issues/tracking-your-work-with-issues/using-issues/"
    "linking-a-pull-request-to-an-issue.md",
    "content/issues/tracking-your-work-with-issues/using-issues/using-artifacts-with-issues.md",
    "content/pull-requests/reference/pull-request-artifacts.md",
    "content/pull-requests/reference/using-query-parameters-to-create-a-pull-request.md",
    "content/repositories/creating-and-managing-repositories/repository-limits.md",
    "content/repositories/managing-your-repositorys-settings-and-features/"
    "customizing-your-repository/about-readmes.md",
    "content/repositories/managing-your-repositorys-settings-and-features/"
    "customizing-your-repository/about-citation-files.md",
    "content/repositories/managing-your-repositorys-settings-and-features/"
    "managing-repository-settings/configuring-autolinks-to-reference-external-resources.md",
    "content/repositories/releasing-projects-on-github/automatically-generated-release-notes.md",
    "content/repositories/working-with-files/using-files/working-with-non-code-files.md",
    "data/reusables/form-schema",
    "data/reusables/getting-started/math-and-diagrams.md",
    "data/reusables/getting-started/picture-element-example.md",
)


def query(commit):
    """Ask for the hashes of all watched paths at the reviewed commit and on main."""
    fields = "".join(
        f"{side}{index}: object(expression: {json.dumps(f'{ref}:{path}')}) "
        "{ oid ... on Tree { entries { name oid } } }\n"
        for side, ref in (("old", commit), ("new", "main"))
        for index, path in enumerate(WATCHED)
    )
    owner, name = UPSTREAM.split("/")
    return (
        f'{{ repository(owner: "{owner}", name: "{name}") {{\n'
        f'main: object(expression: "main") {{ oid }}\n{fields}}} }}'
    )


def files(path, found):
    """Return {path: hash} for a file, or for every file in a directory."""
    if not found:
        return {}
    if "entries" in found:
        return {f"{path}/{entry['name']}": entry["oid"] for entry in found["entries"]}
    return {path: found["oid"]}


def report(status, repository):
    # GitHub also serves commits of forks by SHA. Only these two mean that it is part of main.
    if status not in ("identical", "ahead"):
        return (
            f"The reviewed commit `{DOCS_COMMIT}` is not in the history of `{UPSTREAM}` main "
            f"(status: {status}). Find out why before trusting it.\n"
        )
    lines, missing = [], []
    for index, path in enumerate(WATCHED):
        old = files(path, repository[f"old{index}"])
        new = files(path, repository[f"new{index}"])
        if not new:
            missing.append(f"- `{path}` is gone: find where it moved and update `WATCHED`\n")
            continue
        for name in sorted(old.keys() | new.keys()):
            if old.get(name) != new.get(name):
                change = "changed" if name in old and name in new else "added"
                change = change if name in new else "removed"
                name = name.replace("`", "")
                history = f"https://github.com/{UPSTREAM}/commits/main/{name}"
                lines.append(f"- [`{name.rpartition('/')[2]}`](<{history}>) {change}\n")
    if not lines and not missing:
        return ""
    return (
        "GitHub changed documentation pages that the skill is based on.\n\n"
        f"{''.join(missing + lines)}\n"
        f"Each link opens the history of the page. Review the commits after `{DOCS_COMMIT[:12]}`, "
        "render what is doubtful, and correct `skills/github-markdown/`. "
        "Then set in `.github/scripts/check_docs.py`:\n\n"
        f'```python\nDOCS_COMMIT = "{repository["main"]["oid"]}"\n```\n'
    )


def api(*arguments):
    command = ["gh", "api", *arguments]
    result = subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True)
    return json.loads(result.stdout)


if __name__ == "__main__":
    comparison = api(f"repos/{UPSTREAM}/compare/{DOCS_COMMIT}...main?per_page=1")
    answer = api("graphql", "-f", f"query={query(DOCS_COMMIT)}")
    sys.stdout.write(report(comparison["status"], answer["data"]["repository"]))
