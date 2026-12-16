# Team

Who decides what, and how a decision is recorded so every member and every agent can find it. AGENTS.md links here whenever someone confirms, approves or says a task is done.

## Members and roles

- Four members; roles are not assigned yet (source: Arshi117, 2026-12-16, INT-02). The member list is the collaborators of the GitHub repo (`gh api repos/Arshi117/internow/collaborators --jq ".[].login"`).
- Until roles are assigned here, the author of a task decides everything for that task: confirming its R, P and A items, approving its drafts, and saying it is done. No other member's approval is needed to merge it (source: Arshi117, 2026-12-16, INT-02).
- When roles are assigned, add a table here (area, who decides, who must be asked) in a task of its own; it then overrides the line above for those areas.

## Who is who in a session

- **Requester**: the member working with the agent in this session. They speak only for themselves.
- **Task author**: the member who claimed the task, shown as "Claimed by" in `python3 scripts/task_id.py list`.
- **Decider**: whoever this file says decides a given item; today, the task author.
- If the requester is not the decider for an item, their word does not decide it: ask them to get the decider's word on the task's pull request.

## How a decision is recorded

- The shared record is GitHub: the task's pull request (description, comments, merge) and the progress record inside it. A decision that lives only in one person's chat does not exist for the rest of the team.
- When the requester decides in chat (confirms R items, approves a draft, says the task is done), write it in the task's progress record under Decisions: who, their exact words, date. It reaches the team when the branch is pushed.
- A decision by another member is read from GitHub, made from their own account; link it in the progress record. "X said it is fine" relayed in chat decides nothing.

## Tools

- Claude Code loads the team skills from `.claude/skills/`. Codex reads AGENTS.md and loads the same skills from `.agents/skills/`, an exact copy; invoke one with `$team-…` or `/skills`. Other agents read the `SKILL.md` files through the AGENTS.md routes.
- `.claude/skills/` is the source: edit skills there only, then run `python3 scripts/sync_skills.py`. `scripts/check.py` fails while `.agents/skills/` differs (source: Arshi117, 2026-12-16, INT-04).
- A member's personal skills and global agent rules do not bind the others. Anything the team relies on lives in this repo.
