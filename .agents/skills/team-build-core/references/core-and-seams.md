# Core, shell and seams

Read at flow steps 5–7 of SKILL.md. The examples come from `src/policy.rs` and `src/install.rs` of the source repo.

## Decide in a pure core

```
reconcile(want: State, seen: Observed) -> Plan { state, write: Option<value>, notice }
apply(store) { plan = reconcile(store.load(), store.observe()); carry out plan }
```

- The core returns a plan as data and never carries it out. The shell (`apply`) is a few lines and holds no rule.
- The inputs are what we want and what we see now, never what we remember having done.

## Reconcile instead of schedule

- Scheduling ("restore in 6 hours") breaks when the machine is off, the job is stale or someone else changes the value. The source repo's old version needed generation tokens and a long list of refusals to cope.
- Reconciling runs the same decision at start and on every change. It must be idempotent: seeing its own write changes nothing (test `our_own_write_seen_by_the_watcher_changes_nothing`).

## Ownership when there are several writers

- Record whether the current value is ours (`owned`) and what we replaced (`original`).
- Ours, then changed by someone else: stop owning it, turn our own wish off, tell the user. Never write it back.
- Already in the wanted state but not ours: adopt it, and on undo restore a safe default rather than a value we never saw.

## Seams with recording fakes

- One interface per group of side effects (`Store`: observe, load, save, write). The real implementation is thin; the fake lives with the tests.
- The fake records every write, and tests assert that history. `writes == [0]` proves nothing was written a second time, which no end-state check can show.
- Dangerous, paid, private or outside effects always get a seam: system settings, billed APIs, location, the network, the clock, randomness. Time and randomness become inputs, so draws and timeouts repeat exactly in tests.

## Write order is crash safety

State the order in a comment and walk through every crash point. Source: "the value is always written before the state is saved". A crash between the two leaves "value already silent, not owned", which the next pass adopts. The reverse order would leave "owned, value not silent", which the next pass would misread as someone else's change.

## Failures can be found and undone

- Each step of a multi-step operation has its own failure code (the install's exit codes 10–18, written to the log).
- A fresh install that fails removes what it created; an update moves the old file aside instead of overwriting it in place.
- Undo acts only on what is still ours (uninstall restores the value only while `owned`).
- Write the manual recovery for anything a user could be stuck with (the source repo's security model has three PowerShell lines for it).
