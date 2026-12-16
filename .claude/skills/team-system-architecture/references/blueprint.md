# Blueprint

Read at flow step 7 of SKILL.md. The blueprint is what later steps build from; it goes in the architecture doc.

## Sections

- **Decisions**: the list of decision IDs with one line each.
- **Contracts**: for each boundary (app and server, front end and back end, our code and an outside service): which document is the source of truth (an interface definition, not whichever side's code), who owns it, and how drift is detected (types generated from the definition plus a check that they are current, or a contract test). Say who is at fault when a request is lost: if the client never reached the server, the server did not miss it.
- **Tests**: what kinds of test exist at first and which claims each one proves.
- **Gates**: the one check command and what it will run once the stack is in (format, types, small tests); what blocks a commit or a merge.
- **Observability**: what is logged or counted so a failure can be seen (for example, holds released on time), and what is never logged (personal data, locations, keys).
- **Release**: how a build reaches users, and how to roll back.

## Blueprint check

Pass all before asking for approval:

1. Every decision has Why, Rejected and Revisit when.
2. Every contract names its source of truth and its drift check.
3. Every product state marked "affects architecture" is covered by a decision.
4. Every accepted hard gate (privacy, accessibility, feasibility) is still met.
5. The check command can be green on the day the scaffold lands; anything that cannot is listed with why and when.
6. Nothing in the blueprint needs a service, sign-up or payment the decider has not approved.
