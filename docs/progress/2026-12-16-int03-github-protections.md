# INT-03 · Record GitHub protections

- Date: 2026-12-16
- Status: done

## What was done

- Set on GitHub before this task, at Arshi117's request ("加上保护"), with `gh api`:
  - ruleset "main: pull requests only": `main` changes only by merging a pull request; no approvals required; deletion and force push blocked; no bypass actors;
  - ruleset "int-NN task tags: no delete or move": `int-*` tags blocked from deletion and updates;
  - repo settings: merge commits only, squash and rebase merges off.
- Recorded these in the [project profile](../agents/project-profile.md), Delivery.
- First task ID claimed on GitHub with the tag flow from INT-02: `int-03`.

## Decisions

- Arshi117, 2026-12-16: apply the protections ("加上保护").
- Arshi117, 2026-12-16: record them in a task of their own ("开 INT-03 记录").
- Arshi117, 2026-12-16, sign-off: "INT-03 完成".

## Problems met

None.

## Evidence / checks

- `gh api repos/Arshi117/internow/rules/branches/main` lists deletion, non_fast_forward and pull_request; both rulesets read back as active; the main ruleset has no bypass actors.
- `python3 scripts/task_id.py claim` pushed `int-03` to GitHub and created the branch and worktree; `git ls-remote --tags` shows int-01, int-02 and int-03.
- `python3 scripts/check.py`: passes.
- Not tried: an actual direct push to `main` or deleting a tag, to see GitHub refuse it; the rules were read back instead.

## Still open

- Add the other three members as collaborators on GitHub (Arshi117).
- Confirm draft review as draft pull requests, or choose local drafts.

## Next step

Clarify what to build with team-clarify-intent.
