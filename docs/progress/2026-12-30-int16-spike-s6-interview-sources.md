---
type: progress
status: done
date: 2026-12-30
task: INT-16
scope: Spike S6, whether lawful sources hold enough interview experiences for CS internships in Malaysia
topics: [spike, interview-experiences, data-sources]
---

# INT-16 · Spike S6: lawful sources of interview experiences

## What was done

- Wrote and committed the evidence contract before counting, then judged 15 sources from their public terms, robots.txt and prices.
- Conclusion: [S6: lawful sources of interview experiences](../architecture/prototype/2026-12-29-interview-experience-sources.md). Verdict **refutes**: 1 usable experience; the mark was 5 companies with at least 5 each.
- Recommendation for Q-22: open with what members and students contribute; add outside reports as links, or for Reddit its own embed, without copying; AI-made questions, marked as such, remain an option.
- `.gitignore`: `prototype/` became `/prototype/`, the same change INT-08 made on its branch.

## Decisions

- Arshi117, 2026-12-29: approved this task's prompt and starting it in its own session. Given in the INT-15 session and passed on in the prompt; the exact words are not in this session.
- Arshi117, 2026-12-30, asking for the table and Reddit links: "做个表格吧，还有咱刚刚发现reddit可以直接加链接进去".
- Arshi117, 2026-12-30, task done, which also approves merging [pull request 15](https://github.com/Arshi117/internow/pull/15): "INT-16 完成".

## Problems met

- Problem: the ignore rule `prototype/` also hides `docs/architecture/prototype/`, so a conclusion could not be committed.
  - Status: solved.
  - How it was solved: the rule is anchored to the repo root, as in INT-08; experiment code there is still ignored.
- Problem: Glassdoor, Taro, Stack Exchange and Medium refused automated reading, and Reddit blocks the search tool.
  - Status: open.
  - How it was solved: not worked around. They were judged from what could be read, and the conclusion says so.
- Problem: Lowyat's largest internship topic turned out to hold applicants' adverts with names and phone numbers.
  - Status: open.
  - How it was solved: nothing from it is used or committed. The fetched pages are still in the git-ignored `prototype/s6/` folder of this worktree until Arshi117 agrees to delete them.

## Evidence / checks

- `python3 scripts/check.py`: all checks pass (2026-12-30).
- The counted experience and the near misses were read by the agent against the contract; no member has rechecked them.
- Not run: anything that needs an account, payment or permission; the sources listed under Limits in the conclusion.

## Still open

- Arshi117 decides Q-22 in INT-15, then Q-25.
- Arshi117 says whether to delete the fetched forum pages.

## Next step

INT-15 takes the verdict into Q-22 of the draft intent v2, with a link to the conclusion.
