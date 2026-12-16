#!/usr/bin/env python3
"""Keep the Codex copy of the team skills identical to the source.

Usage:
    python3 scripts/sync_skills.py          # copy .claude/skills/ to .agents/skills/
    python3 scripts/sync_skills.py --check  # report differences, change nothing

Claude Code reads project skills from .claude/skills/; Codex reads them from
.agents/skills/. The source is .claude/skills/: edit skills there only, then
run this script. It makes .agents/skills/ an exact copy: new and changed files
are copied, and files that no longer exist in the source are removed from the
copy. Line endings are ignored when comparing, so a Windows checkout does not
count as a difference.

Exit code 0 when the copy matches (or was updated), 1 when --check finds a
difference.
"""

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / ".claude" / "skills"
COPY = ROOT / ".agents" / "skills"


def files(base):
    if not base.is_dir():
        return {}
    return {p.relative_to(base).as_posix(): p for p in base.rglob("*") if p.is_file()}


def same(a, b):
    return a.read_bytes().replace(b"\r\n", b"\n") == b.read_bytes().replace(b"\r\n", b"\n")


def differences():
    src, dst = files(SOURCE), files(COPY)
    changed = sorted(rel for rel in src if rel in dst and not same(src[rel], dst[rel]))
    missing = sorted(rel for rel in src if rel not in dst)
    extra = sorted(rel for rel in dst if rel not in src)
    return src, dst, changed, missing, extra


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Copy .claude/skills/ to .agents/skills/ for Codex.")
    parser.add_argument("--check", action="store_true", help="report differences without changing anything")
    args = parser.parse_args()

    if not SOURCE.is_dir():
        print(f"error: {SOURCE.relative_to(ROOT).as_posix()} not found", file=sys.stderr)
        sys.exit(1)
    src, dst, changed, missing, extra = differences()

    if args.check:
        for label, rels in (("differs", changed), ("missing from .agents/skills", missing), ("only in .agents/skills", extra)):
            for rel in rels:
                print(f"FAIL {rel}: {label}")
        if changed or missing or extra:
            print("run `python3 scripts/sync_skills.py` after editing .claude/skills/, and commit both")
            sys.exit(1)
        print(f"ok: .agents/skills matches .claude/skills ({len(src)} file(s))")
        return

    for rel in changed + missing:
        target = COPY / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src[rel], target)
    for rel in extra:
        dst[rel].unlink()
    for folder in sorted((p for p in COPY.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
        if not any(folder.iterdir()):
            folder.rmdir()
    print(f"synced: {len(changed)} changed, {len(missing)} added, {len(extra)} removed ({len(src)} file(s) in source)")


if __name__ == "__main__":
    main()
