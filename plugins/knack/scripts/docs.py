#!/usr/bin/env python3
"""Deterministic checks of a project's documentation, used by the knack hooks and skills.

    docs.py check [ROOT]              problems against the method (exit 1 if any)
    docs.py inventory [ROOT]          every instruction and Markdown file, with its sections
    docs.py coverage BASE [ROOT]      lines of the documentation at git ref BASE that are in no
                                      Markdown file any more (exit 1 if any)
    docs.py template NAME              print a file of templates/: CLAUDE, backlog (models) or destinations

``check`` needs ``.knack.json``; ``inventory`` and ``coverage`` work on any git repository. Nothing
here writes a file. Exit 2 is a usage or configuration error.
"""

import fnmatch
import json
import os
import re
import subprocess
import sys

CONFIG = ".knack.json"
DEFAULTS = {"wiki": "wiki", "backlog": "backlog", "max_lines": 100, "exempt": [],
            "delivery": "ask", "test": "", "review": "", "language": ""}
DELIVERY = {
    "ask": "commit and push only when the user asks.",
    "commit": "commit each finished and tested task; push only when the user asks.",
    "push": "commit and push each finished and tested task, without waiting to be asked; "
            "merge finished worktree branches into the default branch first.",
}
INSTRUCTIONS = ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", "GEMINI.md", ".cursorrules",
                ".windsurfrules", "copilot-instructions.md")
LINK = re.compile(r"\]\(<?([^)>\s]+)>?(?:\s+\"[^\"]*\")?\)")


# ------------------------------------------------------------------------------ project

def rel(root, path):
    return os.path.relpath(os.path.realpath(path), os.path.realpath(root)).replace(os.sep, "/")


def find_root(start):
    """The nearest folder above ``start`` with the configuration, within one repository."""
    folder = os.path.abspath(start)
    while True:
        if os.path.isfile(os.path.join(folder, CONFIG)):
            return folder
        parent = os.path.dirname(folder)
        if os.path.exists(os.path.join(folder, ".git")) or parent == folder:
            return None
        folder = parent


def load(root):
    try:
        with open(os.path.join(root, CONFIG), encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as error:
        raise ValueError("%s is unreadable (%s)" % (CONFIG, error))
    if not isinstance(data, dict):
        raise ValueError("%s must be an object" % CONFIG)
    for key, value in data.items():
        if key not in DEFAULTS:
            raise ValueError("%s: unknown key %r" % (CONFIG, key))
        if type(value) is not type(DEFAULTS[key]):
            raise ValueError("%s: wrong type for %r" % (CONFIG, key))
    conf = dict(DEFAULTS, **data)
    if conf["delivery"] not in DELIVERY:
        raise ValueError("%s: delivery must be one of %s" % (CONFIG, ", ".join(sorted(DELIVERY))))
    for key in ("wiki", "backlog"):
        conf[key] = os.path.normpath(conf[key]).replace(os.sep, "/")
        if conf[key] == "." or conf[key].startswith(("..", "/")):
            raise ValueError("%s: %r must be a folder of the project" % (CONFIG, key))
    return conf


def read(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def markdown(root, folder):
    found = []
    for base, dirs, files in os.walk(os.path.join(root, folder)):
        dirs[:] = sorted(d for d in dirs if d not in ("node_modules", ".git"))
        found += [rel(root, os.path.join(base, f)) for f in sorted(files) if f.endswith(".md")]
    return found


def index_of(root, folder):
    """The folder's index page, whatever its case (INDEX.md, index.md), or None."""
    try:
        names = sorted(os.listdir(os.path.join(root, folder)))
    except OSError:
        return None
    for name in names:
        if name.lower() == "index.md":
            return folder + "/" + name
    return None


def find_index(root, conf):
    return index_of(root, conf["wiki"])


def backlog_entries(root, conf):
    """Entries still open: neither the README nor a file under a "done" folder."""
    done = {"done", "fait", "closed", "archive", "termine"}
    return [p for p in markdown(root, conf["backlog"])
            if os.path.basename(p).lower() not in ("readme.md", "index.md")
            and not done & set(p.lower().split("/")[:-1])]


# -------------------------------------------------------------------------------- check

def outside_fences(text):
    kept, fence = [], None
    for line in text.splitlines():
        mark = line.lstrip()[:3]
        if mark in ("```", "~~~"):
            fence = None if fence == mark else (fence or mark)
        elif fence is None:
            kept.append(re.sub(r"`[^`]*`", "", line))
    return kept


def links(root, page):
    """(target as written, path from the root) of each relative link of a page."""
    found = []
    for line in outside_fences(read(os.path.join(root, page))):
        for target in LINK.findall(line):
            path = target.split("#")[0].replace("%20", " ")
            if path and not re.match(r"[a-zA-Z][\w+.-]*:|/", path):
                found.append((target, os.path.normpath(
                    os.path.join(os.path.dirname(page), path)).replace(os.sep, "/")))
    return found


def check(root, conf):
    problems = []
    wiki = markdown(root, conf["wiki"])
    skills = markdown(root, ".claude/skills")
    pages = [p for p in ["CLAUDE.md"] if os.path.isfile(os.path.join(root, p))]
    pages += wiki + skills + markdown(root, conf["backlog"])
    pages = [p for p in dict.fromkeys(pages)
             if not any(fnmatch.fnmatch(p, pattern) for pattern in conf["exempt"])]
    for page in pages:
        count = len(read(os.path.join(root, page)).splitlines())
        if count > conf["max_lines"]:
            problems.append("%s: %d lines (limit %d): split it by theme" % (
                page, count, conf["max_lines"]))
        for target, path in links(root, page):
            if not os.path.exists(os.path.join(root, path)):
                problems.append("%s: broken link %s" % (page, target))
    index = find_index(root, conf)
    if wiki and not index:
        problems.append("%s: no index page" % conf["wiki"])
    if index:
        seen, queue = {index}, [index]
        while queue:
            for _, path in links(root, queue.pop()):
                if os.path.isdir(os.path.join(root, path)):
                    path = index_of(root, path) or path
                if path in wiki and path not in seen:
                    seen.add(path)
                    queue.append(path)
        problems += ["%s: not reachable from %s" % (p, index)
                     for p in wiki if p not in seen and p in pages]
    for page in skills:
        parts = page.split("/")
        if len(parts) != 4 or parts[3] != "SKILL.md" or page not in pages:
            continue
        head = re.match(r"---\n(.*?)\n---(\n|$)", read(os.path.join(root, page)), re.S)
        fields = dict(re.findall(r"^(name|description):[ \t]*(\S.*)$", head.group(1), re.M)) if head else {}
        if fields.get("name", "").strip("\"' ") != parts[2]:
            problems.append("%s: frontmatter `name` must be %s" % (page, parts[2]))
        if "description" not in fields:
            problems.append("%s: frontmatter has no `description`" % page)
    return problems


# ---------------------------------------------------------------------------- migration

def git(root, *args):
    done = subprocess.run(["git", "-C", root, "-c", "core.quotePath=false"] + list(args),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if done.returncode:
        raise ValueError(done.stderr.decode("utf-8", "replace").strip() or "git failed")
    return done.stdout.decode("utf-8", "replace")


def is_doc(path):
    return path.endswith((".md", ".mdc")) or os.path.basename(path) in INSTRUCTIONS


def current_docs(root):
    listed = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0")
    return sorted({p for p in listed if p and is_doc(p) and os.path.isfile(os.path.join(root, p))})


def inventory(root):
    out = []
    for page in current_docs(root):
        text = read(os.path.join(root, page))
        lines = text.splitlines()
        name = os.path.basename(page)
        out.append("%s: %d lines%s" % (page, len(lines), "  [instructions]" if name in INSTRUCTIONS else ""))
        # The project's own mentions tell what breaks if the file moves.
        found = subprocess.run(["git", "-C", root, "-c", "core.quotePath=false", "grep", "-lIF",
                                "-e", page if name.lower() in ("readme.md", "index.md", "skill.md") else name],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        users = [u for u in found.stdout.decode("utf-8", "replace").splitlines() if u != page]
        if users:
            out.append("  mentioned by: " + ", ".join(users[:8]) + (" ..." if len(users) > 8 else ""))
        if name in INSTRUCTIONS or len(lines) > 100 or "/rules/" in page:
            fenced, heads = False, []
            for number, line in enumerate(lines, 1):
                if line.lstrip().startswith(("```", "~~~")):
                    fenced = not fenced
                elif not fenced and re.match(r"#{1,3} ", line):
                    heads.append((number, line))
            for position, (number, line) in enumerate(heads):
                end = heads[position + 1][0] - 1 if position + 1 < len(heads) else len(lines)
                out.append("  %d-%d  %s" % (number, end, line))
    return out


def normal(line):
    line = re.sub(r"^[\s>#|]*(?:[-*+]\s+|\d+[.)]\s+)?(?:\[[ xX]\]\s+)?", "", line)
    line = re.sub(r"\]\([^)]*\)", "]", line)
    return " ".join(re.sub(r"[*`_\[\]|]", " ", line).split()).lower()


def coverage(root, base):
    now = current_docs(root)
    corpus = " ".join(normal(l) for p in now for l in read(os.path.join(root, p)).splitlines())
    corpus = " ".join(corpus.split())
    git(root, "rev-parse", "--verify", "--quiet", base + "^{commit}")
    changed = git(root, "diff", "--no-renames", "--name-only", "-z", "--diff-filter=MD", base).split("\0")
    out = []
    for page in sorted(p for p in changed if p and is_doc(p)):
        for number, line in enumerate(git(root, "show", "%s:%s" % (base, page)).splitlines(), 1):
            text = normal(line)
            if len(text) >= 12 and text not in corpus:
                out.append("%s:%d: %s" % (page, number, line.strip()))
    return out


def main(argv):
    if len(argv) == 2 and argv[0] == "template" and argv[1] in ("CLAUDE", "backlog", "destinations"):
        print(read(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "templates",
                                argv[1] + ".md")), end="")
        return 0
    if not argv or argv[0] not in ("check", "inventory", "coverage") or (
            argv[0] == "coverage" and len(argv) < 2):
        print(__doc__, file=sys.stderr)
        return 2
    rest = argv[2:] if argv[0] == "coverage" else argv[1:]
    root = os.path.abspath(rest[0] if rest else ".")
    try:
        if argv[0] == "inventory":
            print("\n".join(inventory(root)))
            return 0
        if argv[0] == "coverage":
            found, clean = coverage(root, argv[1]), "ok: every documentation line of %s is still there" % argv[1]
        else:
            found, clean = check(root, load(root)), "ok: the documentation follows the method"
    except ValueError as error:
        print("error: %s" % error, file=sys.stderr)
        return 2
    print("\n".join(found) if found else clean)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
