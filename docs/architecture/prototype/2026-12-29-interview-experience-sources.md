---
type: experiment
status: not tested
date: 2026-12-29
task: INT-16
scope: Which platforms lawfully let internow show interview experiences for CS internships in Malaysia, how, at what cost and how many
topics: [interview-experiences, data-sources, licensing, spike]
---

# S6: lawful sources of interview experiences

Serves Q-22 of the draft intent v2 ([INT-15 branch](https://github.com/Arshi117/internow/blob/claude/int-15-intent-v2/docs/intent/2026-12-29-intent-v2.md)): where company questions and experiences come from. Nothing new in that draft is confirmed yet.

This is a reading of public terms on one day, not legal advice.

## Evidence contract

Written and committed before anything was counted.

- **Question:** do sources that lawfully allow it hold enough interview experiences for CS internships in Malaysia for internow to open with them? (serves Q-22)
- **If yes** → internow opens with that material, and members and students add theirs. **If no** → internow opens with what members and students contribute; AI-made questions, marked as such, remain an option.
- **Hypothesis:** no. The experiences sit on sites whose terms forbid reuse, and open collections are mostly about other countries or copied from those sites.
- **Control:** reading by hand. Every counted experience is read against the rules below; a script's or a search's own number is not the result.
- **Levels**, one per source, from its terms and robots.txt read on the day (model: S1, INT-08):
  - **A**: the content is offered for reuse: an open licence given by those who wrote it, or a documented API whose terms allow showing the content in a product like ours.
  - **B**: the terms do not forbid automated reading or reuse, and robots.txt allows the pages used. We would keep facts and a link only.
  - **C**: the terms forbid it, robots.txt blocks it, it refuses the request, or no terms can be found. Not collected; never worked around.
  - A collection under an open licence whose content was copied from a site that forbids copying is C for that content.
  - A source that needs an account, payment or approval is judged from its public terms and prices only, and marked so; nothing is collected from it.
- **An experience counts when** all of these hold: it is one person's report of one application; the internship is in Malaysia; the role is software, web, mobile, data, AI, QA, network, security or IT; the company is named; it gives at least one question or topic asked. The same report seen twice counts once. Month and year are noted when given but not required, as R-28 shows "not stated".
- **Usable** means it counts and its source is level A or B, so that internow may at least store its facts (company, role, date, rounds, topics) with a link. A source that allows only a link gives no usable experience: R-28 and R-33 need the facts on our page.
- **Measure:** usable experiences per source and per company, after reading. For level C, what public search results show is noted apart as "seen, not usable": it tells whether asking for permission is worth it, and never counts towards the pass mark.
- **Success means:** at least 5 companies with at least 5 usable experiences each, all sources together. R-33 needs 5 experiences for a company and role before it compares questions; counting per company and not per role makes this mark the easier one to reach.
- **Failure means:** anything less once the source kinds below have been tried.
- **Source kinds to cover:** interview-review sites; forums and social platforms with an official API; openly licensed collections; licensed or paid data providers; Malaysian university and student communities; asking a platform or its authors for permission.
- **Stop when:** the verdict is clear and at least 10 sources are judged, or 15 sources are judged, or 2 hours pass. At most one request a second and 300 requests to a platform.
- **Real:** the terms, prices and experiences; they are the question.
- **Fake:** nothing.
- **Skipped:** an importer, screens, storage; sources behind an account or payment, beyond their public terms. They do not change whether lawful material exists today.
