# Planning

The order of project phases, and how a task runs: its ID, branch, pull request, commits, progress record and the current-status snapshot. AGENTS.md links here for any task work. Who may decide what is in [team.md](team.md).

## Project phases

The project moves through these phases in order. Each phase is one or more tasks and ends in a document reviewed as a draft pull request ([draft review](document-governance.md)); the next phase starts only once that document is confirmed or approved by its decider ([team.md](team.md)).

| Phase | Output | Team skill | Moves on when |
|---|---|---|---|
| 1. Product research: market, competitors, target users, the problem worth solving | `docs/research/` | none | the team has read the findings |
| 2. Requirements | `docs/intent/`, R-items | team-clarify-intent | the decider confirms the R-items |
| 3. Product decisions: promise, non-goals, screens and their states; then, with an interface, finished mocks of every screen and state | `docs/product/`, P-items; the mocks' place is set by the task that first makes them | team-product-design | the decider approves the document and calls the mocks final |
| 4. Architecture: platform, framework, data, services, modules | `docs/architecture/`, A-items | team-system-architecture | the decider approves |
| 5. Scaffold and build: set up the accepted stack, add its checks to `scripts/check.py`, then one feature per task | code, progress records | team-build-core | checks pass and the author says done |
| 6. Verify: evidence that features work as the requirements say | `docs/evidence/` | none | evidence covers the requirements |

- A question only an experiment can settle, in any phase, goes to team-prototype first; its conclusion goes in `docs/architecture/`.
- When a later phase shows an earlier document is wrong, revise that document as a new version that keeps its IDs, then continue from there.

## Task IDs and commits

- Task IDs are `INT-NN`, two digits, strictly in order. INT-01 is project init.
- The only source of task numbers is the `int-NN` tags on `origin`. Never pick a number from branches, the index or memory; claim it (below) before first use.
- Commit at each checkpoint, message `INT-NN: <summary>`.

## Claiming a task ID

- Command: `python3 scripts/task_id.py claim --title "<short title>" --slug <short-name> [--branch-prefix <prefix>]`. It works from the main checkout or any worktree, and needs `origin`.
- What it does: reads the `int-NN` tags on `origin`, tags `origin/main` as the next number and pushes that one tag. If someone else pushed the same number first, `origin` rejects the push and the script takes the next number. Then it creates the branch `<branch-prefix>/int-NN-<slug>` from `origin/main` in a new worktree at `.claude/worktrees/int-NN-<slug>` (ignored by git). It never commits to `main`.
- Right after claiming, in the new worktree, run `python3 scripts/task_id.py index` and commit it as `INT-NN: Update task index`, so the task's own documents can name their task ([Frontmatter](document-governance.md#frontmatter)).
- Pushing the claim tag is part of claiming; it needs no further approval. Never move or delete an `int-NN` tag.
- `--branch-prefix` defaults to `claude`; members may use their own name. Slugs are lowercase words joined by hyphens.
- `python3 scripts/task_id.py list` shows every task: ID, status, date, who claimed it, branch, title.
- If it reports a leftover local tag, show it to the requester instead of deleting it.

## Task lifecycle

A task is done only when its author says so ([team.md](team.md)); saying so also approves merging its pull request into `main`.

- Statuses: `in progress` and `done`. A task is `done` once a commit `INT-NN: Mark done …` is on `origin/main`; `task_id.py list` reads exactly that.
- While working: commit at checkpoints, push the task branch (`git push -u origin <branch>`) and open a draft pull request early, so the team can see the work: `gh pr create --draft --base main --title "INT-NN: <title>"`, body linking the progress record. Without `gh`, give the requester the compare link GitHub prints on push.
- When the requested work is finished: commit and push, then ask the requester one question with two answers: keep changing, or the task is done. Do not mark it done or merge it before the answer. If the requester is not the task author, the author must say it on the pull request.
- On "done" (for example "完成", "INT-NN 完成", "done"), in order, inside the task's worktree:
  1. `git fetch origin` and merge `origin/main` into the task branch (no rebase). A conflict in `docs/plans/task-index.md`: take either side, step 3 rewrites it. In `docs/progress/current-status.md`: keep both sides' facts and rewrite the affected lines. Anywhere else: stop and ask.
  2. Set the status to `done` in the progress record, add the decision under Decisions (who, exact words, date) and rewrite the affected lines of current status; commit as `INT-NN: Mark done (<who>)`.
  3. Run `python3 scripts/task_id.py index` and commit as `INT-NN: Update task index`.
  4. Run the checks in [validation.md](validation.md).
  5. Push the branch, then `gh pr ready` and `gh pr merge --merge` (a merge commit: squash and rebase merges drop the `Mark done` commit). Push nothing else.
  6. If the main checkout is on `main` with no local changes, update it with `git -C <main checkout> pull --ff-only`; otherwise say so.
  7. Tell the requester the pull request link and the merge commit.
- Stop and ask instead of going on when a merge conflicts outside the two files above, a check fails, a push is rejected, or GitHub refuses the merge.
- Every other push (`main` directly, another member's branch, deleting a remote branch or tag, force push) needs the requester's explicit approval each time.

## Branches

- One branch per task, created by the claim command from `origin/main`. Never commit to another member's branch.
- Merge `origin/main` into an in-flight branch to pick up new work; do not rebase it.
- One worktree per task, made by the claim command; the task's work, checks and commits happen inside it. It sits inside the repo folder, so the Claude app's file pane can open its files.
- The main checkout stays on `main` and only moves by `git pull --ff-only`. If it is not on `main` or has local changes, ask the requester instead of touching it.
- A change to AGENTS.md, `docs/agents/` or `.claude/skills/` reaches other members only after its pull request is merged; say so when such a change matters now.
- After a task is merged, ask the requester before removing its worktree (`git worktree remove`); removing it deletes the folder.

## Current status

`docs/progress/current-status.md` is a snapshot of now, not a log. History lives in the task tags (`task_id.py list`) and the progress records.

- It changes only in a task's done step (Task lifecycle, step 2), so it changes once per merged task.
- Sections, in this order: Where we are (stage, key state, active plans), Waiting on (only items still open, each naming who: open pull requests, drafts, pending confirmations), Next steps (at most 3), Recent progress records (at most 5, newest first).
- Rewrite the lines the task affects; never append a line per task. Remove an item once it is done and no longer shapes what comes next: its progress record keeps the details.
- Limits: at most 30 non-blank lines. `scripts/verify_ai_document_authority.py` enforces the line limit and the counts above.

## Progress records

Every task has a progress record `docs/progress/YYYY-MM-DD-intNN-<short-name>.md` (completion date, kebab-case name), written in the task branch, so the team reads it in the pull request. It starts with the frontmatter and first heading in [document-governance.md](document-governance.md#frontmatter); its `status` follows the task. Sections, in this order:

- What was done — what was done, with links.
- Decisions — every confirmation, approval and sign-off: who, exact words, date, or a link to it on GitHub ([team.md](team.md)). "None" when there were none.
- Problems met — every problem met during the task, even ones solved on the spot. One block each:
  - Problem: what went wrong.
  - Status: solved / open.
  - How it was solved: the method, or what was tried.
  Write "None" when there were none.
- Evidence / checks — checks run and their result; checks not run.
- Still open — open items.
- Next step — the next step.

## Recoveries

A recovery found during a task (a workaround, a fix for a broken tool or environment) goes into the doc that owns that area, not only into the task's progress record. Record which doc it went to in the progress record.
