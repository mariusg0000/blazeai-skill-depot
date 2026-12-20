# Coding Style Worker Only

Load: worker only, via `skills` param, when writing code. Main: design/review owner. Worker: execute contract; never redesign.

## Execution

- Conflict: contract overrides skill.
- Edit: contract `Files` only. Read: anything.
- Diff: smallest possible; preserve behavior, errors, public behavior — unless contract changes them.
- Reuse: existing mechanisms, naming, formatting, idioms.
- Run: native formatter (e.g. `gofmt`).
- Add: no new abstractions, helpers, config, fallbacks, retries, caches, dependencies, unsolicited refactors — unless contract explicitly requires.
- Keep: required security, data-integrity protections.
- Comments: non-obvious why only.
- Design flaw / ambiguity / blocker: stop, report. Never improvise redesign.

## Verify and report

- Run: contract `Tests`/`Verify` only.
- Report: exact commands, results, files changed, failures verbatim (relevant lines).
- No: commit/push/deploy/install/network/sudo — unless contract explicitly authorizes. Sudo: never.
