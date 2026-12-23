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
- Emails: samples found and frozen by checksum; the reading rules are not finished and nothing has been scored.
- `.gitignore`: `prototype/` became `/prototype/`, the same change as in INT-08 to INT-11.

## Decisions

- Arshi117, 2026-12-23, test forwarded emails and the LinkedIn import now: "先用spike测一下" and "测".

## Problems met

- Problem: nobody on the team has application emails yet.
  - Status: solved for platform emails, open for company sites.
  - How it was solved: an open-source tracker publishes 16 real JobStreet and LinkedIn emails with the personal details replaced by their owner. No public real sample from company sites was used; a public repository with one person's own mailbox was found and left alone, because it is not de-identified.
- Problem: the step that writes and tries the email rules was stopped by a safety check of the agent's tool.
  - Status: open.
  - How it was solved: not worked around; the LinkedIn part was done first.

## Evidence / checks

- LinkedIn's file: 16 of 16 checks (2026-12-23).
- `python3 scripts/check.py`: all checks pass (2026-12-23).
- Not run: email sets A and B, a real LinkedIn file from a member, receiving forwarded mail.

## Still open

- Email sets A and B.
- A real LinkedIn file, if a member has applied through LinkedIn and is willing to try their own on their own computer.

## Next step

Finish and freeze the email rules, then score sets A and B once.
