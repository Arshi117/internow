#!/usr/bin/env python3
"""Test scripts/task_id.py against a throwaway local remote.

Usage:
    python3 scripts/test_task_id.py

Builds a bare repo and two clones in a temporary folder (nothing outside it is
touched), then checks that:
1. claims are numbered in order from the remote's tags;
2. when another member pushes the same number first, claim takes the next one;
3. list and index report each task, and a `Mark done` commit marks it done.

Exit code 0 when every check passes, 1 otherwise.
"""

import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "task_id.py"
sys.path.insert(0, str(SCRIPT.parent))
import task_id  # noqa: E402

failures = []


def sh(*args, cwd):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        raise RuntimeError(f"{' '.join(map(str, args))}: {result.stderr.strip()}")
    return result.stdout


def expect(name, condition, detail=""):
    if not condition:
        failures.append(f"{name} {detail}".strip())


def clone(tmp, remote, name):
    path = tmp / name
    sh("git", "clone", "-q", str(remote), str(path), cwd=tmp)
    sh("git", "config", "user.name", name, cwd=path)
    sh("git", "config", "user.email", f"{name}@example.invalid", cwd=path)
    sh("git", "config", "commit.gpgsign", "false", cwd=path)
    sh("git", "config", "tag.gpgsign", "false", cwd=path)
    (path / "scripts").mkdir(exist_ok=True)
    shutil.copy(SCRIPT, path / "scripts" / "task_id.py")
    return path


def claim(path, title, slug):
    return sh(sys.executable, "scripts/task_id.py", "claim", "--title", title, "--slug", slug, cwd=path)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    tmp = Path(tempfile.mkdtemp(prefix="task-id-test-"))
    try:
        remote = tmp / "remote.git"
        sh("git", "init", "-q", "--bare", "-b", "main", str(remote), cwd=tmp)
        a = clone(tmp, remote, "alice")
        sh("git", "commit", "-q", "--allow-empty", "-m", "init", cwd=a)
        sh("git", "push", "-q", "origin", "main", cwd=a)
        sh("git", "tag", "-a", "int-01", "-m", "INT-01: Project init\n\nbranch: main\n", "HEAD", cwd=a)
        sh("git", "push", "-q", "origin", "refs/tags/int-01", cwd=a)
        b = clone(tmp, remote, "bob")

        out = claim(a, "Login page", "login")
        expect("1. first claim is INT-02", "claimed  INT-02" in out, out)
        expect("1. worktree created", (a / ".claude" / "worktrees" / "int-02-login").is_dir())

        # Race: alice claims INT-03 after bob has looked at the tags but before bob pushes.
        real_run, raced = task_id.run, []

        def racing_run(*args, cwd=None):
            if args[0] == "push" and not raced:
                raced.append(claim(a, "Profile", "profile"))
            return real_run(*args, cwd=cwd)

        task_id.run = racing_run
        cwd = os.getcwd()
        os.chdir(b)
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                task_id.claim(type("Args", (), {"title": "Signup", "slug": "signup", "branch_prefix": "claude", "remote": "origin"})())
        finally:
            os.chdir(cwd)
            task_id.run = real_run
        expect("2. alice got INT-03 in the race", raced and "claimed  INT-03" in raced[0], str(raced))
        tags = sh("git", "ls-remote", "--tags", "--refs", "origin", cwd=b)
        expect("2. bob got INT-04", "refs/tags/int-04" in tags, tags)
        expect("2. bob's branch is int-04", "claude/int-04-signup" in sh("git", "branch", "--list", cwd=b))

        sh("git", "commit", "-q", "--allow-empty", "-m", "INT-02: Mark done (alice)", cwd=a)
        sh("git", "push", "-q", "origin", "HEAD:main", cwd=a)
        listing = sh(sys.executable, "scripts/task_id.py", "list", cwd=b)
        expect("3. list shows four tasks", len(listing.strip().splitlines()) == 4, listing)
        expect("3. INT-02 done", any(l.startswith("INT-02  done") for l in listing.splitlines()), listing)
        expect("3. INT-04 in progress by bob", any(l.startswith("INT-04  in progress") and "bob" in l for l in listing.splitlines()), listing)
        sh(sys.executable, "scripts/task_id.py", "index", cwd=b)
        index = (b / "docs" / "plans" / "task-index.md").read_text(encoding="utf-8")
        expect("3. index has INT-04 row", "| INT-04 | Signup | `claude/int-04-signup` | bob |" in index, index)
    except RuntimeError as error:
        failures.append(str(error))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    for failure in failures:
        print(f"FAIL {failure}")
    if failures:
        sys.exit(1)
    print("ok: task_id claim, race, list and index")


if __name__ == "__main__":
    main()
