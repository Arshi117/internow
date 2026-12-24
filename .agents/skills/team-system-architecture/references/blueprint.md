# Blueprint

Read at flow step 7 of SKILL.md. The blueprint is what later steps build from; it goes in the architecture doc.

## Sections

- **Decisions**: the list of decision IDs with one line each.
- **Invariants**: three to seven sentences of what the product must never do (what it sends, what it may touch, who wins a conflict), each with the rung that will hold it: type, test, check or written rule (team-build-core, references/invariants.md). Mark them `proposed` until team-build-core writes their tests.
- **Contracts**: for each boundary (app and server, front end and back end, our code and an outside service): which document is the source of truth (an interface definition, not whichever side's code), who owns it, and how drift is detected (types generated from the definition plus a check that they are current, or a contract test). Say who is at fault when a request is lost: if the client never reached the server, the server did not miss it.
- **Seams**: every side effect that is dangerous, paid, private or outside the machine (billed APIs, location, system settings, the network, the clock, randomness) sits behind an interface with a fake. Name each seam and state that tests and CI never call the real side effect; say where the real one may be exercised (a disposable device, the owner's word).
- **Tests**: what kinds of test exist at first and which claims each one proves; which invariant each covers.
- **Gates**: the one check command and what it will run once the stack is in (format, types, small tests); what blocks a commit or a merge.
- **Observability**: what is logged or counted so a failure can be seen (for example, holds released on time), and what is never logged (personal data, locations, keys).
- **Release**: how a build reaches users and how to roll back; the guards a release passes (version matches the tag, tests run, a draft before a manual publish), and how users can check what they received (a checksum or signature).

## Blueprint check

Pass all before asking for approval:

1. Every decision has Guarantee, Why, Rejected, Revisit when and Consequences with the accepted cost.
2. Every decision names the trust boundary or constraint it follows from.
3. Every contract names its source of truth and its drift check.
4. Every dangerous, paid or private side effect has a seam with a fake, and no test or CI step calls the real one.
5. Every invariant names the rung that will hold it; written-only ones say why.
6. Every product state marked "affects architecture" is covered by a decision.
7. Every accepted hard gate (privacy, accessibility, feasibility) is still met.
8. The check command can be green on the day the scaffold lands; anything that cannot is listed with why and when.
9. Nothing in the blueprint needs a service, sign-up or payment the owner has not approved.
