# INT-05 · Project phases, research first

- Date: 2026-12-16
- Status: done

## What was done

- Wrote the order of project phases into [planning.md](../agents/planning.md) (Project phases): product research, requirements, product decisions, architecture, scaffold and build, verify. Each row names its output folder, team skill and when the next phase starts. Before this, the order lived only in the Next steps of current status, which started at requirements.
- [AGENTS.md](../../AGENTS.md) route for product, design or code work now points to that order and to `docs/research/`.
- Current status: next steps now start with product research (done step, as [planning.md](../agents/planning.md) requires).

## Decisions

- Arshi117, 2026-12-16: the workflow should be introduced as phases starting with product research ("我们的workflow也要介绍一下吧，比如先产品调研，然后产品文档，技术文档。。。。"), and this goes into the repo as a task ("开任务改").
- Arshi117, 2026-12-16, sign-off: "INT-05 完成".

## Problems met

None.

## Evidence / checks

- `python3 scripts/check.py`: document-authority (93 references, including the new links), task-id and skills-sync pass.

## Still open

- Confirm draft review as draft pull requests, or choose local drafts.

## Next step

Product research in `docs/research/`.
