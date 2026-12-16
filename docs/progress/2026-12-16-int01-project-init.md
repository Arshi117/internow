# INT-01 · Project init

- Date: 2026-12-16
- Status: done
- Owner sign-off: "INT-01 完成" (2026-12-16)

## What was done

- Set up the project home with the init-project skill: [AGENTS.md](../../AGENTS.md) (red lines and routes), `CLAUDE.md` (imports AGENTS.md), `.gitignore`, the [project profile](../agents/project-profile.md), [planning](../agents/planning.md), [validation](../agents/validation.md) and [document governance](../agents/document-governance.md) rules, the [task index](../plans/task-index.md), [current status](current-status.md), and one README per docs folder.
- Task-ID prefix `INT`, chosen by the owner.
- GitHub remote: created the public repo https://github.com/Arshi117/internow at the owner's request, set it as `origin` and pushed `main`.
- Scripts: `scripts/check.py` is the one check command (today it runs the doc check, `scripts/verify_ai_document_authority.py`); `scripts/task_id.py` claims task IDs.

## Problems met

None.

## Evidence / checks

- `python3 scripts/check.py`: passed before the first commit.

## Still open

- No intent doc, stack or app code yet.

## Next step

Clarify what to build and write intent doc v1 (clarify-intent), in a task claimed with `scripts/task_id.py`.
