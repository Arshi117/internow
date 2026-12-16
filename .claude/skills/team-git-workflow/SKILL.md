---
name: team-git-workflow
description: "Team version of git-workflow for this repo; here use it instead of git-workflow. Use when undoing or rolling back work, recovering lost changes, finding which branches or worktrees are not merged, merging a finished branch, or cleaning up branches and worktrees (回滚, 撤销, 退回上一版, 改坏了, 找回丢的改动, 哪些分支没合并, 合并分支, 清理 worktree). Looks before acting (status, log, branches, worktrees), picks the narrowest undo that keeps unrelated work, prefers revert and restore over reset, notes how to undo the undo, and asks before anything that rewrites history, deletes, or reaches a remote. Not for claiming task IDs or making ordinary commits (follow the repo's planning rules) or for creating a new repo (this one already exists)."
---

# Git Workflow

Team version for this repo, adapted from a member's personal skill (INT-02). **Decider** means the member who decides the item at hand as `docs/agents/team.md` says (today: the task's author); **requester** means the member working with you in this session. A decision counts only when recorded as team.md says.

Git is the agent's safety net: every commit is a save point. This skill uses it to go back precisely (only the part that went wrong), to find work that seems lost, and to merge and clean up without losing anything.

## Inputs and outputs

- **Inputs**: what the decider wants undone, found, merged or cleaned; the repo's git rules (planning doc: branches, worktrees, merge and push rules); the repository's current state.
- **Outputs**: the change made, with commit IDs, and how to reverse it; or, for anything that needs the decider's word, the exact command and what it would lose, asked first.

## Precedence

The requester's current request, within what `docs/agents/team.md` lets them decide > the repo's git rules > this skill. A shared main checkout stays on its branch: never switch it, reset it or clean it to do this skill's work.

## Flow

1. **Look first.** `git status`, `git log --oneline -15`, `git branch -a --no-merged main`, `git worktree list`, `git stash list`. Find which branch and worktree hold the work, and whether anything uncommitted is not yours.
2. **Pick the narrowest undo.** [references/undo.md](references/undo.md). One commit is undone with `git revert`, one file with `git restore`; a whole branch that went wrong is simply not merged. Other work, such as the login page next to a broken home page, stays untouched.
3. **Keep a way back.** Before any undo, note the current commit ID; before discarding uncommitted changes that are not yours, ask.
4. **Recover.** Work that seems lost is usually in an unmerged branch, a worktree, the stash or `git reflog`. Look there before saying it is gone.
5. **Merge.** Merge, do not rebase. Bring the target's latest commits into the branch first, run the project's check command after the merge, and stop and ask on a conflict outside the files the task owns. Push only as the repo's rules allow; otherwise ask.
6. **Clean up.** List unmerged branches and worktrees with their last commit date and whether their work is merged. Delete a branch or remove a worktree only on the decider's word; removing a worktree deletes its folder.
7. **Report**: what changed, the commit IDs, the checks run, and the command that reverses it.

## Ask the decider first, every time

`git reset --hard`, `git rebase`, `git push --force`, `git branch -D`, `git clean`, `git worktree remove`, `git checkout -- .` or `git restore .` over changes that are not yours, deleting or rewriting a pushed commit, any push the repo's rules do not already allow, and adding or changing a remote. Say what each would lose.

## Rules

- Never `git init` without first checking `git rev-parse --show-toplevel`: no repo inside a repo.
- Never commit secrets or large generated files; extend `.gitignore` when a new kind appears.
- Commit at each checkpoint, one task per branch, so a later undo stays narrow.

## Done when

The decider's request is done with nothing unrelated lost; every destructive step was approved first; the report gives commit IDs, checks and how to reverse it.
