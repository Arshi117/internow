---
type: progress
status: in progress
date: 2026-12-23
task: INT-12
scope: Spike S5, whether forwarded emails and LinkedIn's export become correct application records with plain rules
topics: [spike, application-record, email, linkedin]
---

# INT-12 · Spike S5: application records from emails and LinkedIn's export

## What was done

- Wrote the contract: [S5: application records from emails and LinkedIn's export](../architecture/prototype/2026-12-23-application-import.md).
- LinkedIn's file: read correctly in all 10 layouts tried; 16 of 16 checks pass.
- Emails: plain rules read 10 of 16 real platform emails and 44 of 49 written company emails right; both miss their pass marks. Verdict: refutes.
- `.gitignore`: `prototype/` became `/prototype/`, the same change as in INT-08 to INT-11.

## Decisions

- Arshi117, 2026-12-23, test forwarded emails and the LinkedIn import now: "先用spike测一下" and "测".
- Arshi117, 2026-12-24, the first version has entry by hand and the LinkedIn import; forwarded emails wait until AI has been tested on them: "可以，就这样定", answering that proposal.

## Problems met

- Problem: nobody on the team has application emails yet.
  - Status: solved for platform emails, open for company sites.
  - How it was solved: an open-source tracker publishes 16 real JobStreet and LinkedIn emails with the personal details replaced by their owner. No public real sample from company sites was used; a public repository with one person's own mailbox was found and left alone, because it is not de-identified.
- Problem: the step that writes and tries the email rules was stopped by a safety check of the agent's tool.
  - Status: solved.
  - How it was solved: the LinkedIn part was done first; Arshi117 then allowed that one command.
- Problem: the first contract said that only one counted sample had been seen, but the case names and one case of set B had been read too.
  - Status: solved.
  - How it was solved: corrected in the contract before scoring; the result says that the score of set B can be too high.
- Problem: the scoring program used another name for the status "applied" than set B does.
  - Status: solved.
  - How it was solved: matched the name and scored the same frozen rules again (39 became 44 of 49); both numbers are in the result.

## Evidence / checks

- LinkedIn's file: 16 of 16 checks (2026-12-23).
- `python3 scripts/check.py`: all checks pass (2026-12-23).
- Emails, rules frozen before the answers were opened: set A 10 of 16, also when forwarded; set B 44 of 49; no wrong "rejected", "interview" or "offer" (2026-12-23).
- Not run: a real LinkedIn file from a member, receiving forwarded mail, reading by AI.

## Still open

- Whether AI reads the emails well enough; it needs a provider first. The same 65 samples can be used again, but they are no longer unseen.
- A real LinkedIn file, if a member has applied through LinkedIn and is willing to try their own on their own computer.

## Next step

None in this task; it is done when Arshi117 says so. Reading emails with AI becomes its own test once a provider is chosen.
