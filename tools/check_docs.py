"""Check repository-relative Markdown links without contacting external sites."""
import argparse
from functools import lru_cache
from html import unescape
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


DESTINATION = r"(?:<(?P<angle>[^<>]+)>|(?P<plain>[^\s<>()]+))"
INLINE = re.compile(r"(?<!\\)\]\(\s*" + DESTINATION + r"""(?:\s+["'][^"']*["'])?\s*\)""")
DEFINITION = re.compile(r"^ {0,3}\[[^\]]+\]:[ \t]+" + DESTINATION)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)\s*#*\s*$")
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")
SKIPPED_DIRS = {".git", ".venv", "__pycache__", "node_modules"}
CONSUMER_PATH = re.compile(r"<!-- doc-check: consumer-path ([^ ]+) -->\s*$")


@lru_cache(maxsize=None)
def lines(path):
    result = []
    fence = None
    in_comment = False
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = FENCE.match(raw)
        if fence is not None:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
            continue
        if match and not in_comment:
            fence = match[1]
            continue
        marker = CONSUMER_PATH.search(raw) if not in_comment else None
        pieces = []
        remainder = raw
        while remainder:
            before, separator, remainder = remainder.partition("-->" if in_comment else "<!--")
            if not in_comment:
                pieces.append(before)
            if separator:
                in_comment = not in_comment
        result.append((number, " ".join(pieces), marker[1] if marker else None))
    return result


@lru_cache(maxsize=None)
def anchors(path):
    found = set()
    for _, content, _ in lines(path):
        match = HEADING.match(content)
        if not match:
            continue
        title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", match[1])
        title = re.sub(r"<[^>]+>", "", title)
        slug = "".join("-" if char == " " else char for char in unescape(title).lower()
                       if char.isalnum() or char in " _-")
        candidate = slug
        suffix = 1
        while candidate in found:
            candidate = f"{slug}-{suffix}"
            suffix += 1
        found.add(candidate)
    return found


def destinations(content):
    match = DEFINITION.match(content)
    if match:
        yield match["angle"] or match["plain"]
        return
    for match in INLINE.finditer(CODE_SPAN.sub("", content)):
        yield match["angle"] or match["plain"]


def problem(root, source, destination):
    try:
        link = urlsplit(unescape(destination))
    except ValueError:
        return "invalid link destination"
    if link.scheme or link.netloc or destination.startswith("//"):
        return None
    relative = unquote(link.path)
    if relative.startswith("/"):
        target = root / relative.lstrip("/")
    else:
        target = source.parent / relative if relative else source
    try:
        target = target.resolve()
    except (ValueError, RuntimeError):
        return "invalid local target"
    if not target.is_relative_to(root):
        return "target escapes repository"
    if not (target.is_file() or target.is_dir()):
        return "missing local target"
    if link.fragment and target.suffix.lower() == ".md" and target.is_file():
        if unquote(link.fragment) not in anchors(target):
            return "missing Markdown heading"
    return None


def check(root):
    lines.cache_clear()
    anchors.cache_clear()
    errors = []
    count = 0
    documents = 0
    for directory, dirs, files in os.walk(root):
        dirs[:] = sorted(name for name in dirs if name not in SKIPPED_DIRS)
        for name in sorted(files):
            source = Path(directory) / name
            if source.suffix.lower() != ".md" or source.is_symlink():
                continue
            documents += 1
            origin = source.relative_to(root)
            for number, content, marker in lines(source):
                targets = list(destinations(content))
                if marker and (origin.parts[0] != "templates" or targets.count(marker) != 1):
                    errors.append(f"{origin.as_posix()}:{number}: invalid consumer-path exemption: {marker}")
                    marker = None
                for target in targets:
                    if target == marker:
                        continue
                    count += 1
                    issue = problem(root, source, target)
                    if issue:
                        errors.append(f"{origin.as_posix()}:{number}: {issue}: {target}")
    return documents, count, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error("--root is not a directory")
    try:
        documents, count, errors = check(root)
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"Could not read documentation: {error}\n")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Checked {documents} Markdown files and {count} link destinations; {len(errors)} issue(s).")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
