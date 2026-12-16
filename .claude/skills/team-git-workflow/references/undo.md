# Choosing an undo

Read at flow step 2 of SKILL.md. Pick the first row that fits; rows lower down lose more.

| Situation | Command | Safe? |
|---|---|---|
| one file changed, not committed, the change is yours | `git restore <file>` | discards that file's changes |
| a file should go back to an older version | `git restore --source <commit> -- <file>`, then commit | keeps history |
| one commit was wrong, even if pushed | `git revert <commit>` | adds a reverse commit; history kept |
| a merge was wrong | `git revert -m 1 <merge commit>` | adds a reverse commit |
| a whole task branch went wrong, not merged | do not merge it; ask before deleting the branch | nothing lost |
| changes to set aside for a moment | `git stash push -m "<why>"` | recoverable with `git stash pop` |
| move a branch back and drop later commits | `git reset --hard <commit>` | **loses commits**: decider's word first; make a backup branch first |

## Before a risky step

```
git branch backup/<date>-<what> HEAD     # a name that keeps the current state reachable
```

A backup branch is local and costs nothing; it lets any reset be reversed. Delete it later only on the decider's word.

## Finding lost work

- `git branch -a --no-merged main`: branches whose work is not in `main`.
- `git worktree list`: folders checked out on other branches.
- `git stash list`: set-aside changes.
- `git reflog`: every place `HEAD` has been in the last weeks; a commit "lost" by a reset is usually here.
- `git log --all --oneline -- <path>`: every commit on any branch that touched a file.
