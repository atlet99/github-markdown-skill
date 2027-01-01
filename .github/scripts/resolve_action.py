#!/usr/bin/env python3
"""Find a safe release of an action and its commit SHA, or verify existing pins.

Usage:
  resolve_action.py actions/checkout docker/login-action@v3 github/codeql-action/init
  resolve_action.py --verify .github action.yml

The first form prints a ready `uses:` line for the newest stable vX.Y.Z tag.
`@vN`, `@vN.M` or `@vN.M.P` limits the search. Versions with a known advisory are
skipped, and so are releases younger than 7 days while an older safe one exists.

--verify reads files (directories: *.yml, *.yaml and *.md inside) and checks every
`owner/repo@SHA # vX.Y.Z`: the tag must still point to that SHA in the action's own
repository, and the version must have no known advisory. It changes nothing.

Tags come from `git ls-remote`, advisories and release dates from the GitHub API.
GH_TOKEN or GITHUB_TOKEN, if set, raises the API rate limit of 60 requests an hour.

Exit code: 0 safe, 1 unsafe or wrong, 2 something could not be checked.
"""

import datetime
import functools
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

COOLDOWN_DAYS = 7
MAX_CANDIDATES = 10  # each one costs API requests

NAME = r"(?P<repo>[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+)(?P<path>(?:/[A-Za-z0-9_.-]+)*)"
SPEC = re.compile(rf"^{NAME}(?:@(?P<line>v\d+(?:\.\d+){{0,2}}))?$")
PIN = re.compile(rf"(?<![\w./-]){NAME}@(?P<sha>[0-9a-f]{{40}})\b(?P<rest>.*)")
COMMENT = re.compile(r"^['\"]?\s+#\s*(v?\d+\.\d+\.\d+)(?![\w.+-])")
STABLE = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")


class Unsafe(Exception):
    """The version or the pin must not be used."""


class Unchecked(Exception):
    """The answer is unknown: no network, no access or a rate limit."""


def server():
    url = os.environ.get("GITHUB_SERVER_URL", "https://github.com").rstrip("/")
    if not url.startswith("https://"):
        raise Unchecked("GITHUB_SERVER_URL must start with https://")
    return url


@functools.cache
def list_tags(repo):
    try:
        result = subprocess.run(
            ["git", "ls-remote", "--tags", f"{server()}/{repo}.git"],
            capture_output=True,
            text=True,
            timeout=60,
            # GIT_DIR: ignore the current repository's config, which may be untrusted.
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_DIR": os.devnull},
        )
    except subprocess.TimeoutExpired:
        raise Unchecked("git ls-remote timed out") from None
    if result.returncode != 0:
        reason = result.stderr.strip() or "git ls-remote failed"
        raise Unchecked(f"cannot read tags (wrong name, private repo or no network): {reason}")
    tags = {}
    for line in result.stdout.splitlines():
        sha, ref = line.split("\t", 1)
        name = ref[len("refs/tags/") :]
        if name.endswith("^{}"):  # annotated tag: this is the commit SHA
            tags[name[:-3]] = sha
        else:
            tags.setdefault(name, sha)
    return tags


@functools.cache
def api(path):
    """Return parsed JSON, or None for 404."""
    host = server()
    public = host == "https://github.com"
    request = urllib.request.Request(  # noqa: S310 (server() allows https only)
        f"https://api.github.com/{path}" if public else f"{host}/api/v3/{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "resolve-action"},
    )
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token and public:
        # Unredirected: never forwarded to another host.
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        hint = " (rate limit? set GH_TOKEN)" if error.code in (403, 429) else ""
        raise Unchecked(f"GitHub API: HTTP {error.code}{hint}") from None
    except (OSError, ValueError) as error:
        raise Unchecked(f"GitHub API: {error}") from None


def advisories(versions):
    """IDs of advisories, malware included, that affect any of (repo, path, version)."""
    names = set()
    for repo, path, version in versions:
        # An advisory names either the repository or the action's directory in it.
        names |= {f"{name}@{version.lstrip('v')}" for name in (repo, repo + path)}
    affects = urllib.parse.quote(",".join(sorted(names)), safe="")
    found = set()
    for kind in ("reviewed", "malware"):
        query = f"advisories?ecosystem=actions&type={kind}&per_page=100&affects={affects}"
        result = api(query)
        if result is None:
            raise Unchecked("GitHub API has no advisory database")
        found |= {item["ghsa_id"] for item in result if not item.get("withdrawn_at")}
    return sorted(found)


def release_info(repo, tag):
    """Return (age in days or None, description)."""
    release = api(f"repos/{repo}/releases/tags/{tag}")
    if not release or not release.get("published_at"):
        return None, "tag without a published release, age unknown"
    published = datetime.datetime.strptime(release["published_at"], "%Y-%m-%dT%H:%M:%S%z")
    age = (datetime.datetime.now(datetime.timezone.utc) - published).days
    kind = "immutable" if release.get("immutable") else "mutable"
    return age, f"{kind} release, {age} days old"


def candidates(repo, line):
    """Stable versions, newest first, as (tag, SHA)."""
    wanted = line[1:].split(".") if line else []
    versions = []
    for tag, sha in list_tags(repo).items():
        parts = STABLE.match(tag)
        if parts and list(parts.groups())[: len(wanted)] == wanted:
            versions.append((tuple(map(int, parts.groups())), tag, sha))
    return [(tag, sha) for _, tag, sha in sorted(versions, reverse=True)]


def choose(repo, path, line):
    """Return (tag, SHA, notes), preferring a release that has had time to be noticed."""
    versions = candidates(repo, line)
    if not versions:
        raise Unsafe("no stable vX.Y.Z tags found")
    notes, fresh = [], None
    for tag, sha in versions[:MAX_CANDIDATES]:
        found = advisories([(repo, path, tag)])
        if found:
            notes.append(f"skipped {tag}: {', '.join(found)}")
            continue
        age, about = release_info(repo, tag)
        if age is not None and age < COOLDOWN_DAYS:
            notes.append(f"{tag}: only {age} days old")
            fresh = fresh or (tag, sha, about)
            continue
        return tag, sha, [*notes, f"{tag}: no known advisories, {about}"]
    if fresh:
        tag, sha, about = fresh
        return tag, sha, [*notes, f"WARNING: no older safe version; {tag} is a {about}"]
    raise Unsafe("; ".join(notes))


def resolve(spec):
    """Print the `uses:` line to stdout and the reasons to stderr. Return the exit code."""
    match = SPEC.match(spec)
    if not match:
        raise Unsafe("expected owner/repo[/path][@vN]")
    repo, path, line = match["repo"], match["path"], match["line"]
    status = 0
    try:
        tag, sha, notes = choose(repo, path, line)
    except Unchecked as error:
        versions = candidates(repo, line)  # raises again if the tags are unavailable
        if not versions:
            raise
        (tag, sha), status = versions[0], 2
        notes = [f"WARNING: {tag} was not checked for advisories and age: {error}"]
    for note in notes:
        print(f"{repo}{path}: {note}", file=sys.stderr)
    print(f"uses: {repo}{path}@{sha} # {tag}")
    return status


def workflow_files(paths):
    for path in paths:
        if os.path.isfile(path):
            yield path
        elif os.path.isdir(path):
            for directory, _, names in sorted(os.walk(path)):
                for name in sorted(names):
                    if name.endswith((".yml", ".yaml", ".md")):
                        yield os.path.join(directory, name)
        else:
            raise Unchecked(f"{path}: no such file or directory")


def check_pin(repo, sha, tag):
    if not tag:
        raise Unsafe("no exact version comment (# vX.Y.Z), cannot compare the SHA")
    actual = list_tags(repo).get(tag)
    if actual is None:
        raise Unsafe(f"tag {tag} does not exist")
    if actual != sha:
        raise Unsafe(f"{tag} points to {actual}: wrong SHA, wrong comment or a moved tag")


def verify(paths):
    """Check every SHA pin in the files. Return the exit code."""
    pins = {}
    for file in workflow_files(paths):
        with open(file, encoding="utf-8", errors="replace") as lines:
            for number, text in enumerate(lines, 1):
                match = PIN.search(text)
                if match:
                    comment = COMMENT.match(match["rest"])
                    key = (match["repo"], match["path"], match["sha"], comment and comment[1])
                    pins.setdefault(key, []).append(f"{file}:{number}")
    unsafe, unchecked, versions = [], [], {}
    for key, places in pins.items():
        repo, path, sha, tag = key
        where = f"{', '.join(places)}: {repo}{path}"
        try:
            check_pin(repo, sha, tag)
            versions[repo, path, tag] = where
        except Unsafe as error:
            unsafe.append(f"{where}: {error}")
        except Unchecked as error:
            unchecked.append(f"{where}: {error}")
    try:
        # One query for all pins; ask about each one only if something was found.
        if versions and advisories(versions):
            for version, where in versions.items():
                found = advisories([version])
                if found:
                    unsafe.append(f"{where}@{version[2]}: {', '.join(found)}")
    except Unchecked as error:
        unchecked.append(f"advisories: {error}")
    for message in unsafe:
        print(f"UNSAFE {message}", file=sys.stderr)
    for message in unchecked:
        print(f"NOT CHECKED {message}", file=sys.stderr)
    print(f"{len(pins)} pinned version(s), {len(unsafe)} unsafe, {len(unchecked)} not checked")
    return 1 if unsafe else 2 if unchecked else 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    if argv[0] == "--verify":
        try:
            return verify(argv[1:] or [".github"])
        except Unchecked as error:
            print(error, file=sys.stderr)
            return 2
    statuses = set()
    for spec in argv:
        try:
            statuses.add(resolve(spec))
        except (Unsafe, Unchecked) as error:
            print(f"{spec}: {error}", file=sys.stderr)
            statuses.add(1 if isinstance(error, Unsafe) else 2)
    return 1 if 1 in statuses else max(statuses)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
