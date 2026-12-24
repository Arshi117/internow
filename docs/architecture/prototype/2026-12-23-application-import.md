---
type: experiment
status: refutes
date: 2026-12-23
task: INT-12
scope: Whether forwarded emails and LinkedIn's export can be turned into correct application records with plain rules
topics: [spike, application-record, email, linkedin]
---

# S5: application records from emails and LinkedIn's export

Serves feature F6 (application record) in the [research draft](https://github.com/Arshi117/internow/pull/5). This contract was committed before any parsing code was written and before the counted samples were read in full; what had been seen is listed under Samples.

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
- **Correction, made before scoring:** more of set B had been seen than the first version of this contract said. Its case names, its list of 15 applications and one full case (a rejection) were read before the contract was written, and some words in the rules (names of test and scheduling tools) come from those names. Set B is therefore not a clean unseen set, and its score can be too high.
- Rules frozen on 2026-12-23 before the answers were opened: SHA-256 starts with `379c73330bd805eb`.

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

**Verdict: refutes.** Plain rules are not good enough for emails. LinkedIn's file passes and can be built on its own.

| Set | Pass mark | Result | |
|---|---|---|---|
| A. Real platform emails, as sent | 15 of 16 | 10 of 16 | missed |
| A. The same, forwarded by hand | 15 of 16 | 10 of 16 | missed |
| B. Written company emails | 90% | 44 of 49 (89.8%) | missed |
| C. LinkedIn's file | all | all | passed |
| Wrong "rejected", "interview" or "offer" | 0 in A, at most 2 in B | 0 and 0 | passed |

What this decides, as the contract says: the LinkedIn import needs no AI. For emails, the AI that F7 already needs reads the email and the student confirms before anything is saved. Reading by AI has not been tested.

### C. LinkedIn's file: passes

16 of 16 checks on 2026-12-23: 10 layouts read with every row right, 4 wrong files refused with a clear message, contact details left out, and an unknown date left empty.

- Layouts: plain, with a byte-order mark, all values quoted, columns in another order, a note above the header, a different space before AM/PM, the whole zip, a list split into two files, the same rows twice, and rows from another project's test.
- Column names and the month-first date ("10/8/26, 9:45 AM") come from two open-source projects that describe a real export of their own ([one](https://github.com/vchatela-org/takeback/blob/HEAD/app/importers/linkedin.py), [two](https://github.com/NolwennD/linkedin-archive-explorer/blob/HEAD/docs/archive-structure.md)).
- The file also holds the student's contact e-mail, phone number and answers to screening questions. The import should take only company, role, date, link and resume name.
- Not covered: a real file from a member. The rows were invented, and the same agent wrote the reader and the checks.
- The file only says that the student applied. It has no later status.

### A. Real platform emails: missed

- All 8 unrelated emails were ignored. Of the 8 about an application, 2 were read right.
- 5 of the 6 failures are JobStreet emails of kinds the practice set did not have: "viewed your application", "the job has closed", and one summary that lists several jobs. The rules saved nonsense for them: role "jobstreet", company "Hi Jane Doe" (the replaced name).
- The sixth is LinkedIn's confirmation: company right, role missing, because the real email has extra links between the lines that the written samples did not have.
- So the hypothesis was wrong for platforms: they do not have one fixed layout each. A rule works only for a kind of email that somebody has already seen.
- The rules could now be extended to pass these 16, but that would only show that they fit emails already read. It was not done.
- Two of the emails say that a job has closed. The other project counts these as "rejected", and so does the score. The email itself says that the employer still has the application and may reply, so our product should not show "rejected" for it. These two failed on company and role in any case.
- Control, status only: 10 of 16.

### B. Written company emails: just missed

- 44 of 49. No unrelated mail was saved (12 of 12 ignored), and all 5 misses were emails that the rules ignored, not wrong records: 3 test invitations, 1 rejection and 1 interview.
- The score can be too high, because part of this set had been seen (see Samples), and the emails are invented.
- The scoring program first counted 39 of 49, because the other project calls the status "received" and ours "applied". The name was matched and the same frozen rules were scored again; the rules did not change.
- Control, status only: 24 of 49.

### What the result does not cover

- Whether AI reads these emails better. This needs a provider, which the team has not chosen.
- Real emails from company sites, JobStreet Malaysia, and emails in Malay or Chinese.
- Receiving forwarded mail. Gmail sends a verification message to the new address before it forwards anything, and its filter can forward only chosen mail ([Google](https://support.google.com/mail/answer/10957?hl=en)); the product would have to handle that message.
