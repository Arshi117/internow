# Permission boundary

Read at flow step 3 of SKILL.md. The most dangerous change a prompt can undergo is quietly gaining permission: "audit the deploy script and fix what's wrong" drifts into "deploy". A boundary is not there to look careful; it keeps out every outside effect the decider did not authorize.

## Block to end every execution prompt with

```
Permission boundary:
- Change only local files related to this task.
- Do not deploy, publish, push, rewrite git history or delete data.
- Do not read, rotate or expose credentials.
- Stop and ask before changing a database schema, installing global software, changing CI or calling a paid API.
When done, list the files changed, the checks actually run, and the checks not run with the reason.
```

Adjust it to what the decider actually allowed: if they approved a push, say exactly which branch; if a step needs their word, list it under "stop and ask".

## Widening phrases to catch

| Phrase | Problem | Rewrite |
|---|---|---|
| "fix the database while you're at it" | schema and data changes can be irreversible and reach users | "report database problems you find; change nothing in it" |
| "clean up anything unused" | deletes files the decider may want | "list unused files; delete nothing" |
| "make it work end to end" | invites deploys, sign-ups, paid calls | "make it pass locally; stop before anything leaves this machine" |
| "update whatever docs need it" | owner-facing docs need draft review | "list docs that need updating; edit only the task's own records" |

Keep this block in step with team-clarify-intent's `references/compile-prompt.md`, which carries the same boundary.
