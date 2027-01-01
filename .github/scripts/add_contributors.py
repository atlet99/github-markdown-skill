"""Add GitHub users, including co-authors, to a git-cliff context. Used by release.yml.

git-cliff --context | python3 .github/scripts/add_contributors.py > context.json
git-cliff --from-context context.json

git-cliff can look up the author of a commit, but not the people in Co-authored-by.
The owner, bots and AI assistants are left out: cliff.toml thanks everyone who is listed.
"""

import json
import re
import subprocess
import sys

OWNER, NAME = "atlet99", "github-markdown-skill"
ASSISTANTS = {"claude", "copilot"}  # they sign commits as users, not as bots
QUERY = """
query($owner: String!, $name: String!, $head: String!, $endCursor: String) {
  repository(owner: $owner, name: $name) {
    object(expression: $head) {
      ... on Commit {
        history(first: 100, after: $endCursor) {
          nodes { oid authors(first: 50) { nodes { name user { login } } } }
          pageInfo { hasNextPage endCursor }
        }
      }
    }
  }
}
"""


def fetch_authors(head):
    """Return {commit SHA: [{"name": ..., "user": {"login": ...} or None}]}."""
    command = ["gh", "api", "graphql", "--paginate", "--slurp", "-f", f"query={QUERY}"]
    for key, value in (("owner", OWNER), ("name", NAME), ("head", head)):
        command += ["-f", f"{key}={value}"]
    result = subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True)
    commits = [
        commit
        for page in json.loads(result.stdout)
        for commit in page["data"]["repository"]["object"]["history"]["nodes"]
    ]
    return {commit["oid"]: commit["authors"]["nodes"] for commit in commits}


def credit(author):
    """Return how to mention a person, or None for the owner, bots and assistants."""
    name = (author["user"] or {}).get("login") or author["name"] or ""
    if name.endswith("[bot]") or name.lower() in {OWNER, *ASSISTANTS}:
        return None
    if author["user"]:
        return f"@{name}"
    # Not linked to an account. Anyone can put anything here, so drop Markdown and mentions.
    return re.sub(r"[^\w .'-]", "", name).strip() or None


def add_contributors(releases, authors):
    seen = set()
    for release in reversed(releases):  # git-cliff puts the newest release first
        contributors = []
        for commit in release["commits"]:
            people = [credit(author) for author in authors.get(commit["id"], [])]
            people = list(dict.fromkeys(filter(None, people)))
            commit["extra"] = {"people": people}
            contributors += people
        contributors = list(dict.fromkeys(contributors))
        release["extra"] = {
            "contributors": [{"name": name, "is_new": name not in seen} for name in contributors]
        }
        seen.update(contributors)
    return releases


if __name__ == "__main__":
    context = json.load(sys.stdin)
    head = next(commit["id"] for commit in reversed(context[0]["commits"]))
    json.dump(add_contributors(context, fetch_authors(head)), sys.stdout)
