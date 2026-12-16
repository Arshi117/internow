#!/usr/bin/env python3
"""Claim INT-NN task IDs without collisions, and list or index them.

Usage:
    python3 scripts/task_id.py claim --title "Intent doc v1" --slug intent [--branch-prefix claude]
    python3 scripts/task_id.py list [--no-fetch]
    python3 scripts/task_id.py index [--no-fetch]

Task IDs are numbered in order: 01, 02, 03, ... A claim is an annotated git tag
`int-NN` pushed to the shared remote. The remote accepts only the first push
of a tag name, so when two people claim at the same time one push is
rejected; claim then takes the next number and tries again. The tags are the
only source of task numbers.

claim: reads the remote's `int-NN` tags, tags `<remote>/main` as the next
number, pushes that one tag, then creates the branch
`<branch-prefix>/int-NN-<slug>` from `<remote>/main` in a new worktree at
.claude/worktrees/int-NN-<slug> in the main checkout. It never commits to or
pushes `main`.

list: prints every claimed task. A task is done when `<remote>/main` holds a
commit whose subject starts with `INT-NN: Mark done`.

index: rewrites docs/plans/task-index.md from the same data; a `Mark done`
commit on the current HEAD also counts. Run it after the task's `Mark done`
commit, before its pull request is merged (docs/agents/planning.md).
"""

import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path

TASK_PREFIX = "INT"  # fixed at project init; never change it after the first claim
TAG_PREFIX = TASK_PREFIX.lower()
TAG = re.compile(r"^" + re.escape(TAG_PREFIX) + r"-(\d{2,})$")
INDEX_REL = "docs/plans/task-index.md"
WORKTREES_REL = ".claude/worktrees"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
BRANCH_PREFIX = re.compile(r"^[A-Za-z0-9._-]+$")
MAX_ATTEMPTS = 5
SEP = "\x1f"


def run(*args, cwd=None):
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8"
    )


def git(*args, cwd=None):
    result = run(*args, cwd=cwd)
    if result.returncode != 0:
        fail(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main_checkout():
    """The main checkout's root, also when run from a task worktree."""
    common = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir"))
    return common.parent


def require_remote(remote, cwd):
    if run("remote", "get-url", remote, cwd=cwd).returncode != 0:
        fail(f"no remote named {remote}; claims need the shared remote")


def remote_numbers(remote, cwd):
    out = git("ls-remote", "--tags", "--refs", remote, f"refs/tags/{TAG_PREFIX}-*", cwd=cwd)
    numbers = []
    for line in out.splitlines():
        name = line.split("refs/tags/", 1)[-1]
        match = TAG.match(name)
        if match:
            numbers.append(int(match.group(1)))
    return numbers


def fetch(remote, cwd):
    git("fetch", "--quiet", remote, "main", f"+refs/tags/{TAG_PREFIX}-*:refs/tags/{TAG_PREFIX}-*", cwd=cwd)


def task_id(number):
    return f"{TASK_PREFIX}-{number:02d}"


def claim(args):
    if not SLUG.match(args.slug):
        fail("slug must be lowercase words joined by hyphens, e.g. intent-doc")
    if not BRANCH_PREFIX.match(args.branch_prefix):
        fail("branch prefix may contain only letters, digits, '.', '_' and '-'")
    title = " ".join(args.title.split()).replace("|", "/")
    if not title:
        fail("title must not be empty")

    root = main_checkout()
    remote = args.remote
    require_remote(remote, root)
    base = f"{remote}/main"

    for _ in range(MAX_ATTEMPTS):
        fetch(remote, root)
        number = max(remote_numbers(remote, root), default=0) + 1
        tid = task_id(number)
        tag = f"{TAG_PREFIX}-{number:02d}"
        short = f"{tag}-{args.slug}"
        new_branch = f"{args.branch_prefix}/{short}"
        worktree = root / WORKTREES_REL / short

        if run("rev-parse", "--verify", "--quiet", f"refs/tags/{tag}", cwd=root).returncode == 0:
            if number in remote_numbers(remote, root):
                continue  # claimed on the remote since we looked: take the next number
            # A local tag the remote does not have: a leftover from a failed claim.
            fail(f"local tag {tag} exists but is not on {remote}; check it and delete it with `git tag -d {tag}`")
        if git("branch", "--list", new_branch, cwd=root):
            fail(f"branch {new_branch} already exists")
        if worktree.exists():
            fail(f"{worktree.relative_to(root).as_posix()} already exists")

        message = f"{tid}: {title}\n\nslug: {args.slug}\nbranch: {new_branch}\n"
        git("tag", "-a", tag, "-m", message, base, cwd=root)
        pushed = run("push", "--quiet", remote, f"refs/tags/{tag}", cwd=root)
        if pushed.returncode == 0:
            git("worktree", "add", "--quiet", "-b", new_branch, str(worktree), base, cwd=root)
            print(f"claimed  {tid}")
            print(f"branch   {new_branch}")
            print(f"worktree {worktree}")
            return
        git("tag", "-d", tag, cwd=root)
        if tag not in {f"{TAG_PREFIX}-{n:02d}" for n in remote_numbers(remote, root)}:
            fail(f"pushing tag {tag} failed: {pushed.stderr.strip()}")
        print(f"{tid} was just claimed by someone else; trying the next number", file=sys.stderr)
    fail(f"gave up after {MAX_ATTEMPTS} attempts; try again")


def tasks(remote, cwd, do_fetch, also=None):
    """Every claimed task. `also`: a checkout whose HEAD also counts for done."""
    if do_fetch:
        require_remote(remote, cwd)
        fetch(remote, cwd)
    fmt = SEP.join(["%(refname:short)", "%(taggername)", "%(taggerdate:short)", "%(contents)"]) + "\x1e"
    out = git("for-each-ref", f"refs/tags/{TAG_PREFIX}-*", f"--format={fmt}", cwd=cwd)
    base = f"{remote}/main" if run("rev-parse", "--verify", "--quiet", f"{remote}/main", cwd=cwd).returncode == 0 else "main"
    subjects = git("log", base, "--format=%s", cwd=cwd).splitlines()
    if also is not None:
        subjects += git("log", "HEAD", "--format=%s", cwd=also).splitlines()

    rows = []
    for record in out.split("\x1e"):
        record = record.strip("\n")
        if not record:
            continue
        name, who, date, contents = record.split(SEP, 3)
        match = TAG.match(name)
        if not match:
            continue
        number = int(match.group(1))
        tid = task_id(number)
        lines = contents.splitlines()
        title = lines[0].split(": ", 1)[-1] if lines else ""
        fields = dict(line.split(": ", 1) for line in lines[1:] if ": " in line)
        done = any(s.startswith(f"{tid}: Mark done") for s in subjects)
        rows.append((number, tid, title, fields.get("branch", ""), who, date, "done" if done else "in progress"))
    return sorted(rows)


def show(args):
    rows = tasks(args.remote, main_checkout(), not args.no_fetch)
    for _, tid, title, branch, who, date, status in rows:
        print(f"{tid}  {status:<11}  {date}  {who}  {branch}  {title}")


def index(args):
    root = main_checkout()
    cwd = Path(git("rev-parse", "--show-toplevel"))
    # HEAD counts too, so a task's own index commit already shows it done.
    rows = tasks(args.remote, root, not args.no_fetch, also=cwd)
    lines = [
        "# Task index",
        "",
        "Generated by `python3 scripts/task_id.py index` from the `int-NN` tags on the remote; do not edit it by hand.",
        "Claim a new ID with `python3 scripts/task_id.py claim --title … --slug …` ([planning](../agents/planning.md)).",
        "",
        "| ID | Title | Branch | Claimed by | Claimed | Status |",
        "|---|---|---|---|---|---|",
    ]
    for _, tid, title, branch, who, date, status in rows:
        lines.append(f"| {tid} | {title} | `{branch}` | {who} | {date} | {status} |")
    target = cwd / INDEX_REL
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"wrote {INDEX_REL} ({len(rows)} task(s))")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=f"Claim, list and index {TASK_PREFIX}-NN task IDs.")
    parser.add_argument("--remote", default="origin", help="shared remote (default: origin)")
    sub = parser.add_subparsers(dest="command", required=True)
    claim_parser = sub.add_parser("claim", help="claim the next task ID and create its branch and worktree")
    claim_parser.add_argument("--title", required=True, help="short task title")
    claim_parser.add_argument("--slug", required=True, help="lowercase-hyphenated short name")
    claim_parser.add_argument("--branch-prefix", default="claude", help="branch prefix (default: claude)")
    for name, help_text in (("list", "print every claimed task"), ("index", f"rewrite {INDEX_REL}")):
        p = sub.add_parser(name, help=help_text)
        p.add_argument("--no-fetch", action="store_true", help="use local tags without fetching")
    args = parser.parse_args()
    {"claim": claim, "list": show, "index": index}[args.command](args)


if __name__ == "__main__":
    main()
