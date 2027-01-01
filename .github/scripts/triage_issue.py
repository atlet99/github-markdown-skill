"""Triage one issue: labels from the form, skill version, duplicates, status. Used by issues.yml.

Everything in an issue is untrusted. Labels come only from the tables below and from
released versions, and comments never repeat text from an issue.
"""

import json
import math
import os
import re
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

MARKER = "<!-- issue-triage -->"
VERSION_FIELD = "Skill version"
# Form field: {answer: label}. Both must match the forms in .github/ISSUE_TEMPLATE.
ANSWER_LABELS = {
    "Component": {
        "check.py": "area: scripts",
        "Template": "area: templates",
    },
    "What should change?": {
        "Rules or guidance": "area: guidance",
        "Scripts": "area: scripts",
        "Templates": "area: templates",
        "Supported agents or installation": "area: installation",
    },
    "Impact": {
        "Blocks my work or creates a security risk": "impact: high",
        "Wrong result, but there is a workaround": "impact: medium",
        "Minor or cosmetic": "impact: low",
    },
}
STOP_WORDS = set(
    re.findall(
        r"\w+",
        "a an and are as at be but by can cannot do does for from get has have how i if in is it its my"
        " no not of on or so that the then there this to was we what when which why will with you"
        " github markdown skill issue bug error",
    )
)


def sections(body):
    """Return {field label: answer} of an issue form; an empty answer is ''."""
    parts = re.split(r"^### (.+)$", body.replace("\r\n", "\n"), flags=re.M)
    answers = zip(parts[1::2], parts[2::2], strict=True)
    return {
        name.strip(): "" if text.strip() == "_No response_" else text.strip()
        for name, text in answers
    }


def form_labels(answers):
    """Return (labels to set, labels that other answers to the same fields would set)."""
    wanted, possible = set(), set()
    for field, choices in ANSWER_LABELS.items():
        if field in answers:
            possible |= set(choices.values())
            if answers[field] in choices:
                wanted.add(choices[answers[field]])
    return wanted, possible - wanted


def set_version(body, text):
    """Write the version into its field, or add the field if the issue was opened without a form."""
    body = body.replace("\r\n", "\n")
    field = f"### {VERSION_FIELD}"
    filled, count = re.subn(
        rf"^{field}\n.*?(?=^### |\Z)",
        lambda _: f"{field}\n\n{text}\n\n",
        body,
        count=1,
        flags=re.M | re.S,
    )
    return (filled if count else f"{body.rstrip()}\n\n{field}\n\n{text}").strip() + "\n"


def words(text):
    found = re.findall(r"[^\W_][\w.-]*\w", text.lower())
    return Counter(word for word in found if word not in STOP_WORDS)


def similarity(one, other):
    """Compare two issues from 0 to 1 by title and by all answers, whichever is closer."""
    titles = [set(words(issue["title"])) for issue in (one, other)]
    common = titles[0] & titles[1]
    title = len(common) / len(titles[0] | titles[1]) if len(common) > 1 else 0
    texts = []
    for issue in (one, other):
        answers = sections(issue["body"] or "")
        answers.pop(VERSION_FIELD, None)
        texts.append(
            words(" ".join([issue["title"], *(answers.values() or [issue["body"] or ""])]))
        )
    dot = sum(count * texts[1][word] for word, count in texts[0].items())
    norm = math.prod(math.sqrt(sum(n * n for n in text.values())) for text in texts)
    # A few shared words prove nothing in a short text.
    body = dot / norm if len(texts[0].keys() & texts[1].keys()) >= 5 else 0
    return max(title, body)


def find_duplicates(issue, others, threshold=0.6):
    scored = [
        (similarity(issue, other), other)
        for other in others
        if other["number"] < issue["number"] and "pull_request" not in other
    ]
    scored = sorted((item for item in scored if item[0] >= threshold), key=lambda item: -item[0])
    return [other for _, other in scored[:3]]


def write_comment(duplicates, version, latest, releases):
    notes = []
    if duplicates:
        links = ", ".join(f"#{issue['number']} ({issue['state']})" for issue in duplicates)
        notes.append(
            f"**Possible duplicates:** {links}. If one of them describes the same thing, add your "
            "details there and close this issue. If not, ignore this note: a maintainer will check."
        )
    if version not in releases:
        notes.append(
            f"**Skill version:** it is not a released version. Edit the issue and write a number "
            f"from the releases page. The latest is {latest} ({releases[latest]})."
        )
    elif version != latest:
        notes.append(
            f"**Skill version:** {version} ({releases[version]}) is not the latest. Please check "
            f"whether {latest} ({releases[latest]}) still has the problem."
        )
    return "\n\n".join([MARKER, *notes]) if notes else ""


def api(path, method="GET", **fields):
    """Call the GitHub API in this repository. A list comes back complete, from all pages."""
    command = ["gh", "api", f"repos/{os.environ['GH_REPO']}/{path}", "--method", method]
    if method == "GET":
        command += ["--paginate", "--slurp"]
    else:
        command += ["--input", "-"]
    result = subprocess.run(
        command, check=True, stdout=subprocess.PIPE, text=True, input=json.dumps(fields)
    )
    if method != "GET":
        return None
    pages = json.loads(result.stdout)
    return [item for page in pages for item in page] if isinstance(pages[0], list) else pages[0]


def change_labels(issue, add=(), remove=()):
    current = {label["name"] for label in issue["labels"]}
    wanted = (current - set(remove)) | set(add)
    if wanted != current:
        api(f"issues/{issue['number']}/labels", "PUT", labels=sorted(wanted))


def get_releases():
    """Return {version: date}, the newest version first."""
    found = {
        release["tag_name"][1:]: release["published_at"][:10]
        for release in api("releases?per_page=100")
        if re.fullmatch(r"v\d+\.\d+\.\d+", release["tag_name"]) and not release["draft"]
    }
    newest = sorted(found, key=lambda version: [int(n) for n in version.split(".")], reverse=True)
    return {version: found[version] for version in newest}


def review(issue):
    number, body = issue["number"], issue["body"] or ""
    answers = sections(body)
    releases = get_releases()
    latest = next(iter(releases))

    answer = answers.get(VERSION_FIELD, "")
    if answer.lower() in ("", "latest"):
        version = latest
        today = datetime.now(timezone.utc).date()
        text = f"{latest} (latest release, filled in automatically on {today})"
        api(f"issues/{number}", "PATCH", body=set_version(body, text))
    else:
        match = re.search(r"\d+\.\d+\.\d+", answer)
        version = match[0] if match else ""

    # shortcut: reads every issue, fine for hundreds; with thousands switch to the search API.
    duplicates = find_duplicates(issue, api("issues?state=all&per_page=100"))

    add, remove = form_labels(answers)
    add.add("needs triage")
    remove |= {label["name"] for label in issue["labels"] if label["name"].startswith("version: ")}
    if version in releases:
        label = f"version: {version}"
        description = f"Released on {releases[version]}"
        subprocess.run(
            [
                "gh",
                "label",
                "create",
                label,
                "--force",
                "--color",
                "1d76db",
                "--description",
                description,
            ],
            check=True,
        )
        add.add(label)
    (add if duplicates else remove).add("possible duplicate")
    change_labels(issue, add, remove - add)

    text = write_comment(duplicates, version, latest, releases)
    previous = [
        comment["id"]
        for comment in api(f"issues/{number}/comments?per_page=100")
        if comment["user"]["login"] == "github-actions[bot]" and comment["body"].startswith(MARKER)
    ]
    if previous and text:
        api(f"issues/comments/{previous[0]}", "PATCH", body=text)
    elif previous:
        api(f"issues/comments/{previous[0]}", "DELETE")
    elif text:
        api(f"issues/{number}/comments", "POST", body=text)


def handle(action, issue):
    """`action` is the type of the `issues` event, or `created` for a comment by the author."""
    names = {label["name"] for label in issue["labels"]}
    if action == "opened" or (action == "edited" and "needs triage" in names):
        review(issue)
    elif action == "labeled":  # a maintainer has made a decision, see `if` in issues.yml
        outdated = ["needs info"] if "confirmed" in names else []
        change_labels(issue, remove=["needs triage", "stale", *outdated])
    elif action == "reopened":
        change_labels(issue, add=["needs triage"], remove=["needs info", "stale", "duplicate"])
    elif action == "closed":
        add = ["duplicate"] if issue["state_reason"] == "duplicate" else []
        change_labels(issue, add, ["needs triage", "needs info", "stale", "possible duplicate"])
    elif action == "created" and names & {"needs info", "stale"}:
        if issue["state"] == "closed" and "stale" in names:
            api(f"issues/{issue['number']}", "PATCH", state="open")
        if issue["state"] == "open" or "stale" in names:
            add = ["needs triage"] if "needs info" in names else []
            change_labels(issue, add, ["needs info", "stale"])


if __name__ == "__main__":
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    # The event may be old by now, so read the current state.
    handle(event["action"], api(f"issues/{event['issue']['number']}"))
