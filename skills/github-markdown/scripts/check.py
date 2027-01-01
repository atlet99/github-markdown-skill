#!/usr/bin/env python3
"""Find Markdown that GitHub shows wrong: broken links and anchors, and markup left as plain text.

Usage:
  check.py README.md docs
  check.py .

Reads files and, in directories, every *.md inside. Changes nothing and uses no network:
external links are not checked, and Mermaid, maps and math are not parsed.

Errors are broken on GitHub. Warnings are about accessibility and GitHub's recommendations.

Exit code: 0 no errors, 1 errors found, 2 nothing was checked.
"""

import os
import re
import sys
import unicodedata
import urllib.parse

SKIPPED_DIRECTORIES = {"node_modules", "vendor", "venv", "__pycache__"}
ALERTS = {"NOTE", "TIP", "IMPORTANT", "WARNING", "CAUTION"}

FENCE = re.compile(r"^(?:\s|>)*(?:(?:[-*+]|\d+[.)])\s+)*(`{3,}(?=[^`]*$)|~{3,})")
CODE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
HEADING = re.compile(r"^ {0,3}(#{1,6})(?:\s+(.*?))?(?:\s+#+)?\s*$")
ALERT = re.compile(r"^([\s>]*(?:[-*+]\s+)?)>\s*\[!(\w+)\](.*)$")
DELIMITER = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")
LINK = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(\s*(<[^>]*>|(?:[^\s()]|\([^\s()]*\))*)")
DEFINITION = re.compile(r"^ {0,3}\[(?!\^)[^\]]+\]:\s*(\S+)")
ATTRIBUTE = re.compile(r"<(?:a|img|source)\b[^>]*?\s(?:href|src|srcset)=[\"']([^\"'\s]+)")


def blank_out(lines):
    """Return the lines with code and HTML comments replaced by spaces, and the unclosed fence."""
    result, fence, opened, comment = [], "", 0, False
    for number, line in enumerate(lines, 1):
        if fence:
            closing = line.strip().lstrip("> ")
            if len(closing) >= len(fence) and not closing.strip(fence[0]):
                fence = ""
            result.append("")
            continue
        if not comment and (match := FENCE.match(line)):
            fence, opened = match[1], number
            result.append("")
            continue
        line = CODE.sub(lambda match: " " * len(match[0]), line)
        if comment:
            end = line.find("-->")
            comment = end < 0
            line = "" if comment else line[end + 3 :]
        line = re.sub(r"<!--.*?-->", "", line)
        if "<!--" in line:
            line, comment = line[: line.index("<!--")], True
        result.append(line)
    return result, opened if fence else 0


def slug(text):
    """Return the anchor that GitHub makes from the source of a heading."""
    spans = []

    def keep(match):
        spans.append(match[2])
        return f"\0{len(spans) - 1}\0"

    text = CODE.sub(keep, text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\](?:\([^)]*\)|\[[^\]]*\])", r"\1", text)
    text = re.sub(r"<[^>]+>|&\w+;", "", text)
    text = re.sub(r"(?<!\w)_+(?=\S)|(?<=\S)_+(?!\w)", "", text)
    text = re.sub(r"\0(\d+)\0", lambda match: spans[int(match[1])], text)
    kept = (
        char
        for char in text.strip().lower()
        if char in " -_" or unicodedata.category(char)[0] in "LMN"
    )
    return "".join(kept).replace(" ", "-")


def headings(lines, clean):
    """Yield (line number, level, source text). `clean` tells which lines are not code."""
    for index, line in enumerate(clean):
        if match := HEADING.match(line):
            source = HEADING.match(lines[index]) or match
            yield index + 1, len(match[1]), source[2] or ""
        elif (
            index
            and re.match(r"^ {0,3}(=+|-{2,})\s*$", line)
            and re.match(r"^ {0,3}[^\s>#|<-]", clean[index - 1])
        ):
            yield index, 1 if "=" in line else 2, lines[index - 1]


def anchors(path):
    with open(path, encoding="utf-8") as file:
        lines = file.read().splitlines()
    clean, _ = blank_out(lines)
    found = set()
    for _, _, text in headings(lines, clean):
        base = name = slug(text)
        count = 0
        while name in found:
            count += 1
            name = f"{base}-{count}"
        found.add(name)
    return found | set(re.findall(r"<\w+\b[^>]*?\s(?:name|id)=[\"']([^\"']+)", "\n".join(clean)))


def repository_root(path):
    directory = os.path.dirname(os.path.abspath(path))
    while not os.path.exists(os.path.join(directory, ".git")):
        parent = os.path.dirname(directory)
        if parent == directory:
            return None
        directory = parent
    return directory


def check_target(path, target):
    """Return what is wrong with a link, or an empty string."""
    target = target.strip("<>")
    if re.match(r"[a-zA-Z][\w+.-]*:|//", target):
        return ""
    target, _, fragment = target.partition("#")
    name = urllib.parse.unquote(target.partition("?")[0])
    destination = path
    if name:
        base = os.path.dirname(path)
        if name.startswith("/"):
            base = repository_root(path)
            if base is None:
                return ""
        destination = os.path.normpath(os.path.join(base, name.lstrip("/")))
        root = repository_root(path)
        if root and not os.path.abspath(destination).startswith(root):
            return ""  # ../../issues and the like lead to pages of GitHub
        if not os.path.exists(destination):
            return f"{name} does not exist"
        parent, last = os.path.split(os.path.abspath(destination))
        if last not in os.listdir(parent):
            return f"{name}: the case of letters differs from the file name"
    fragment = urllib.parse.unquote(fragment)
    if not fragment or not destination.lower().endswith(".md"):
        return ""
    if re.fullmatch(r"L\d+(C\d+)?(-L\d+(C\d+)?)?", fragment):
        return ""
    if fragment.lower() in {anchor.lower() for anchor in anchors(destination)}:
        return ""
    return f"no heading or anchor #{fragment}"


def cells(row):
    row = re.sub(r"\\\|", "  ", row.strip())
    return len(row.removeprefix("|").removesuffix("|").split("|"))


def check_tables(lines, clean):
    index = 1
    while index < len(lines):
        header, delimiter = clean[index - 1], clean[index]
        if "|" not in header or "|" not in delimiter or not DELIMITER.match(delimiter):
            index += 1
            continue
        # The raw line: a pipe inside code splits the cell too.
        width = cells(delimiter)
        if cells(lines[index - 1]) != width:
            yield index, "error", "table: the header and the delimiter row differ in columns"
        index += 1
        while index < len(lines) and "|" in clean[index]:
            if cells(lines[index]) > width:
                yield index + 1, "error", "table: extra cells are dropped; escape pipes as \\|"
            index += 1


def check_alerts(clean):
    """An alert works only at the top level, with the marker alone on its line."""
    depth, previous_end = 0, None
    for index, line in enumerate(clean):
        depth += len(re.findall(r"<details\b", line)) - line.count("</details>")
        match = ALERT.match(line)
        if not match:
            continue
        before, kind, after = match.groups()
        first = index == 0 or not clean[index - 1].lstrip().startswith(">")
        if kind.upper() not in ALERTS:
            yield index + 1, "error", f"alert: unknown type {kind}"
        elif after.strip():
            yield index + 1, "error", "alert: the text must start on the next line"
        elif before.strip() or len(before) > 3 or depth > 0:
            yield index + 1, "error", "alert: does not work inside a list, quote or <details>"
        elif not first:
            yield index + 1, "error", "alert: must be the first line of its quote"
        elif previous_end is not None and not "".join(clean[previous_end:index]).strip():
            yield index + 1, "warning", "alert: directly follows another one"
        previous_end = index
        while previous_end < len(clean) and clean[previous_end].lstrip().startswith(">"):
            previous_end += 1


def check_headings(lines, clean):
    previous = 0
    for number, level, _ in headings(lines, clean):
        if previous and level > previous + 1:
            yield number, "warning", f"heading: level {level} after level {previous}"
        previous = level
    for number, line in enumerate(clean, 1):
        if re.match(r"^ {0,3}#{2,6}[^\s#]", line):
            yield number, "error", "heading: needs a space after #"


def check_file(path):
    """Return sorted (line number, severity, message) for one file."""
    with open(path, encoding="utf-8") as file:
        lines = file.read().splitlines()
    clean, unclosed = blank_out(lines)
    found = [*check_tables(lines, clean), *check_alerts(clean), *check_headings(lines, clean)]
    if unclosed:
        found.append((unclosed, "error", "code block is not closed"))

    footnotes = set(re.findall(r"^ {0,3}\[\^([^\]\s]+)\]:", "\n".join(clean), re.M))
    for number, line in enumerate(clean, 1):
        targets = [match[3] for match in LINK.finditer(line)] + ATTRIBUTE.findall(line)
        # A link around an image: the image is checked by itself.
        for inner in re.findall(r"\[!\[[^\]]*\]\(([^)\s]+)", line):
            targets.append(inner)
        targets += [match[1] for match in [DEFINITION.match(line)] if match]
        for target in targets:
            if problem := check_target(path, target):
                found.append((number, "error", f"link: {problem}"))
        for name in re.findall(r"\[\^([^\]\s]+)\](?!:)", line):
            if name not in footnotes:
                found.append((number, "error", f"footnote: [^{name}] has no definition"))
        if re.search(r"!\[\s*\]\(", line) or re.search(r"<img\b(?![^>]*\balt=)[^>]*>", line):
            found.append((number, "warning", "image: no alt text"))
        following = clean[number].strip() if number < len(clean) else ""
        if line.rstrip().endswith("</summary>") and following and not following.startswith("<"):
            found.append((number, "error", "details: needs a blank line after </summary>"))
    return sorted(set(found))


def find_files(paths):
    for path in paths:
        if not os.path.isdir(path):
            yield path
            continue
        for directory, names, files in os.walk(path):
            names[:] = sorted(
                name
                for name in names
                if name not in SKIPPED_DIRECTORIES and (name[0] != "." or name == ".github")
            )
            yield from (os.path.join(directory, n) for n in sorted(files) if n.endswith(".md"))


def main(arguments):
    if not arguments or {"-h", "--help"} & set(arguments):
        print(__doc__.strip())
        return 0 if arguments else 2
    checked = errors = warnings = 0
    for path in find_files(arguments):
        try:
            found = check_file(path)
        except (OSError, UnicodeDecodeError) as error:
            print(f"{path}: cannot read: {error}", file=sys.stderr)
            errors += 1
            continue
        checked += 1
        for number, severity, message in found:
            print(f"{path}:{number}: {severity}: {message}")
            errors += severity == "error"
            warnings += severity == "warning"
    print(f"{checked} file(s), {errors} error(s), {warnings} warning(s)")
    if errors:
        return 1
    return 0 if checked else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
