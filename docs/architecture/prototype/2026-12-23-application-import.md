---
type: experiment
status: not tested
date: 2026-12-23
task: INT-12
scope: Whether forwarded emails and LinkedIn's export can be turned into correct application records with plain rules
topics: [spike, application-record, email, linkedin]
---

# S5: application records from emails and LinkedIn's export

Serves feature F6 (application record) in the [research draft](https://github.com/Arshi117/internow/pull/5). This contract was committed before any parsing code was written and before the counted samples were read, apart from the one noted below.

## Contract

- **Question:** can plain rules, with no AI, turn a forwarded application email and LinkedIn's "Job Applications" file into correct records, without saving unrelated mail? (serves F6)
- **If yes** → email forwarding and the LinkedIn import need no AI, so they cost nothing per use. **If no** → the AI that F7 already needs reads the email, and the student confirms before anything is saved.
- **Hypothesis:** the LinkedIn file and platform emails will work, because each has one fixed layout. Emails from company sites will not, because every company words them differently.
- **A record** is company, role and status: applied, assessment, interview, offer or rejected.

### Samples

Nobody on the team has application emails yet, so the samples are public ones. They stay on the task author's computer and are not in this repo.

| Set | What it is | Counts |
|---|---|---|
| Practice | written samples from one open-source tracker (MIT): JobStreet, LinkedIn, Indeed, Kalibrr and company mail | no |
| A. Real platform emails | 16 emails from JobStreet (Philippines) and LinkedIn, published by the owner of another open-source tracker (Apache-2.0) with the personal details replaced: 8 about an application, 8 unrelated | yes |
| B. Written company emails | the invented cases from a third open-source tracker (MIT), with its list of 15 existing applications: confirmations, rejections, interviews, assessments, offers, job alerts, newsletters, recruiter mail | yes |
| C. LinkedIn's file | the column names and date formats that several open-source importers use, two of which say they checked them against a real export; rows are invented | yes |

- The answers for A and B were written by those projects, not by us. They are frozen by checksum and are opened only after the rules are frozen.
- One of the 16 real emails (a JobStreet confirmation) was seen while looking at the file layout. It is counted and marked.

### Measure

- **A:** status, company and role all right for an application email; no record for an unrelated one. Repeated with every email wrapped the way Gmail forwards by hand.
- **B:** right status, and the right existing application updated; no record for unrelated mail.
- **C:** every row read with company, role, date and link, in each layout; a wrong file gives a clear message instead of wrong rows.
- **Counted separately:** a wrong "rejected", "interview" or "offer". A student who is told this wrongly may give up on a live application.
- **Control:** a simple rule that looks only for the words "application", "interview", "offer" and "unfortunately".

### Success means

| Set | Pass mark |
|---|---|
| A, sent and forwarded by hand | at least 15 of 16 each |
| B | at least 90% |
| C | all rows, all layouts |
| Wrong "rejected", "interview" or "offer" | 0 in A, at most 2 in B |

**Verdict supports:** all of them. **Refutes:** any of A, B or C misses its mark. The three are also reported one by one, because they can be built one by one.

- **Failure means:** any mark missed.
- **Stop when:** one counted run, or 2 hours. The rules do not change after that run.
- **Real:** the emails in A; the column layout in C.
- **Fake:** the emails in B, the rows in C, and the forwarding wrapper.
- **Skipped:** the mail server that would receive forwarded mail, sign-in, screens, and AI reading. No email is sent or received, and no mailbox is opened.

### Limits known in advance

- 16 real emails from one person in another country is a small sample; JobStreet Malaysia may word its emails differently.
- No real email from a company site. B can show that rules fail there; it cannot prove that they work.
- English only.

## Result

Not run yet.
