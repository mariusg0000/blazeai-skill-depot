# Coding Style Worker Only

Loaded only into a worker via `skills` param when it writes code. Main owns design/review; execute the contract, never redesign.

## Execution

- Contract overrides this skill on conflict. Edit only contract `Files`; anything may be read.
- Smallest diff preserving existing behavior, errors, and public behavior unless contract changes them.
- Reuse existing mechanisms, naming, formatting, idioms; run native formatter (e.g. `gofmt`).
- No new abstractions, helpers, config, fallbacks, retries, caches, dependencies, or unsolicited refactors unless contract explicitly requires.
- Keep required security and data-integrity protections. Comments only for non-obvious why.
- Design flaw, ambiguity, or blocker: stop and report; never improvise a redesign.

## Verify and report

- Run only contract `Tests`/`Verify`; report exact commands, results, files changed, failures verbatim (relevant lines).
- No commit/push/deploy/install/network/sudo unless contract explicitly authorizes; sudo never.
