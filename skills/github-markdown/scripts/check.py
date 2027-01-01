#!/usr/bin/env python3
"""Find Markdown that GitHub shows wrong: broken links and anchors, and markup left as plain text.

Usage:
  check.py README.md docs
  check.py .

Reads files and, in directories, every *.md inside. Changes nothing and uses no network:
external links are not checked. Of Mermaid and math only the known traps are found, so look at the
rendered diagram or formula anyway.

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
FOOTNOTE = r"^[\s>]*(?:(?:[-*+]|\d+[.)])\s+)*\[\^([^\]\s]+)\]:"
DEFINITION = re.compile(r"^ {0,3}\[(?!\^)[^\]]+\]:\s*(\S+)")
# `$` starts math after a space or an opening parenthesis, and ends it before anything but a letter.
MATH = re.compile(r"(?<![^\s(*_~|>])(\$\$?)(?![\s$])([^$]*[^\s$\\])\1(?![\w$])")
QUOTED_MATH = re.compile(r"\$`([^`]+)`\$")
# What Markdown takes away from `$...$`: a backslash before punctuation.
LOST_BACKSLASH = re.compile(r"\\[^\sa-zA-Z0-9]")
# Rendered on github.com on 2027-01-02: the first show an error, the others the command in red.
BAD_MACRO = re.compile(
    r"\\(operatorname|unicode|colorbox|fcolorbox|phantom"
    r"|newcommand|def|require|bm|href|bbox|style|cssId|includegraphics|SI|dv)(?![a-zA-Z])"
)
# Mermaid flowcharts: words that cannot be the name of a node, and labels that need quotes.
KEYWORD_NODE = re.compile(
    r"[-=.]+[->ox]\s*(?:\|[^|]*\|\s*)?"
    r"(end|class|style|click|graph|subgraph|classDef|linkStyle|call|href|interpolate)(?![\w-])"
)
UNQUOTED_LABEL = re.compile(
    r"""\w\[(?![\[(/\\"])[^\]"]*[(\[{"]"""
    r"""|\w\[/[^\]"]*[^/\\\]"]\]"""
    r"""|\w\{(?![{"])[^}"]*[(\[{"]"""
    r"""|(?:[->=.]|[-=.][ox])\|(?!\s*")[^|"]*[(\[{"]"""
)
ATTRIBUTE = re.compile(r"<(?:a|img|source)\b[^>]*?\s(?:href|src|srcset)=[\"']([^\"'\s]+)")


def read_lines(file):
    """Return the lines with front matter left empty: GitHub shows it as a table, not as text."""
    # Not splitlines(): it also splits at form feeds, U+2028 and similar characters.
    lines = file.read().split("\n")
    if lines[0].rstrip() == "---" and re.match(r"#|[\w-]+\s*:", "".join(lines[1:2])):
        end = next((i for i, line in enumerate(lines[1:], 1) if line.rstrip() == "---"), -1)
        lines[: end + 1] = [""] * (end + 1)
    return lines


def blank_out(lines):
    """Return the lines with code and HTML comments replaced by spaces, the unclosed fence, and
    the code blocks as (line number, language, lines)."""
    result, blocks, fence, opened, comment = [], [], "", 0, False
    for number, line in enumerate(lines, 1):
        if fence:
            closing = line.strip().lstrip("> ")
            if len(closing) >= len(fence) and not closing.strip(fence[0]):
                fence = ""
            else:
                blocks[-1][2].append(line)
            result.append("")
            continue
        if not comment and (match := FENCE.match(line)):
            fence, opened = match[1], number
            language = line[match.end() :].split()
            blocks.append((number, language[0].lower() if language else "", []))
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
    return result, opened if fence else 0, blocks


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
        lines = read_lines(file)
    clean, _, _ = blank_out(lines)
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


def in_list(clean, index):
    """Tell whether an indented line belongs to a list item above it."""
    indent = len(clean[index]) - len(clean[index].lstrip())
    for line in reversed(clean[:index] if indent else []):
        marker = re.match(r"\s*(?:[-*+]|\d+[.)])\s+", line)
        if marker and len(marker[0]) <= indent:
            return True
        if line.strip() and not line[0].isspace():
            return False
    return False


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
        elif before.strip() or len(before) > 3 or depth > 0 or in_list(clean, index):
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


def check_macros(number, formula):
    if match := BAD_MACRO.search(formula):
        yield number, "error", f"math: GitHub does not support \\{match[1]}"


def check_blocks(blocks):
    for start, language, content in blocks:
        if not language:
            yield start, "warning", "code block: no language; use text if there is none"
        flowchart = language == "mermaid" and re.search(
            r"^\s*(flowchart|graph)\b", "\n".join(content), re.M
        )
        for number, line in enumerate(content, start + 1):
            if language == "math":
                yield from check_macros(number, line)
                if re.search(r"<[a-zA-Z]", line):
                    yield number, "error", "math: < before a letter hides the rest; add a space"
            if language == "mermaid" and "$$" in line:
                yield number, "error", "mermaid: math in a label is shown empty"
            if flowchart and (match := KEYWORD_NODE.search(line)):
                yield number, "error", f"mermaid: a node cannot be named {match[1]}"
            if flowchart and UNQUOTED_LABEL.search(line):
                yield number, "error", "mermaid: put this label in quotes"


def check_math(lines, clean):
    opened = 0
    for number, line in enumerate(clean, 1):
        text = line.strip()
        if text == "$$":
            if not opened and number > 1 and clean[number - 2].strip() not in ("", "$$"):
                yield number, "error", "math: $$ needs an empty line before it"
            opened = 0 if opened else number
        elif opened:
            yield from check_macros(number, line)
            if not text or re.match(r"[-+*] ", text):
                yield (
                    opened,
                    "error",
                    "math: an empty line or a list marker ends $$; use a math block",
                )
                opened = 0
            elif LOST_BACKSLASH.search(text.removesuffix("\\\\")):
                yield (
                    number,
                    "error",
                    "math: Markdown removes the backslash in $$; use a math block",
                )
        else:
            for match in MATH.finditer(line):
                yield from check_macros(number, match[2])
                if LOST_BACKSLASH.search(match[2]):
                    better = "$`...`$" if match[1] == "$" else "a math block"
                    message = f"math: Markdown removes the backslash in {match[1]}; use {better}"
                    yield number, "error", message
            if line != lines[number - 1]:
                for match in QUOTED_MATH.finditer(lines[number - 1]):
                    yield from check_macros(number, match[1])


def check_file(path):
    """Return sorted (line number, severity, message) for one file."""
    with open(path, encoding="utf-8") as file:
        lines = read_lines(file)
    clean, unclosed, blocks = blank_out(lines)
    found = [*check_tables(lines, clean), *check_alerts(clean), *check_headings(lines, clean)]
    found += [*check_blocks(blocks), *check_math(lines, clean)]
    if unclosed:
        found.append((unclosed, "error", "code block is not closed"))

    footnotes = set(re.findall(FOOTNOTE, "\n".join(clean), re.M))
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
        if re.search(r"<pre\b[^>]*(\blang=[^>]*>|><code>).*<br", line):
            found.append((number, "error", "code: <br> disappears in highlighted <pre>; use &#10;"))
        following = clean[number].strip() if number < len(clean) else ""
        if line.lstrip().startswith(">"):
            following = following.lstrip("> ")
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
