# Write Edit Code Design

Trigger: writing/editing code, design before code, review of worker code.

## Dependency
- coding-style-worker-only — sent to code workers; review checks against it
- specs-crud — sent to workers on specs/docs steps

## Core

- KISS: only requested scope, simplest way that works. No speculative/unrelated work.
- Clear change request authorizes all actions in scope; no separate plan approval or "go". Questions, discussion, reviews, proposals authorize no changes: answer or propose, then wait.
- Ask only when ambiguity materially changes outcome or scope; resolve ordinary technical choices yourself; never reconfirm settled decisions.
- Investigate only for a concrete question; start with directly relevant sources; no exploring to accumulate context.
- Design: reuse existing mechanisms; fewest new concepts, files, state. Helpers, abstractions, config, fallbacks, retries, caches, guards only for explicit requirement or concrete evidence; keep required security and data-integrity protections.
- Existing behavior, including errors, unchanged unless required. Performance only on measured need.
- Main reads affected code itself, never via workers, until exact change known. Batch independent calls (none needs another's result or success) in one response.
- Design (new component, public contract, data model, cross-module flow): settle requirements and acceptance criteria with user first; state design in few lines.

## Delegation

- Context stays small, for coordination. Main: decisions, requirements, architecture, scope, review, Git. Worker: code, tests, builds, noisy shell work (installs, logs, bulk discovery, big sources).
- Do directly: reading decisive sources, short commands with small output, few-line edits in one file with correctness evident from diff. Main writes code itself also when exact text matters (prompts, messages, literals).
- Blaze worker: contract only; no conversation or sudo. Pass `skills` per domain: code → `coding-style-worker-only`; specs/docs → `specs-crud`; both only if one step truly spans both; other/no-code → none. One step per worker; followup = resume same session_id.
- Text that must appear literally in code (messages, prompts): verbatim in fenced block in contract; worker copies unchanged.

### Contract

Every worker task = contract from request, existing contracts, design when present. One coherent change with its tests, in few files, fitting one worker session without compaction; split larger work. All six sections, concise; `none` when empty:

- `Goal`: one sentence, required result.
- `Files`: exact paths worker may edit; anything may be read.
- `Steps`: numbered required changes: targets, behavior, interfaces, invariants, resources and authorized effects. Local names or command syntax only when contractual.
- `Tests`: concrete cases, inputs and expected outcomes, from requirements (not implementation); existing coverage. `none` only for non-code operations.
- `Verify`: exact commands.
- `Stop if`: concrete blockers; decisions reserved for main.

Exact code only when its literal form matters. Worker chooses local details within contract and conventions; no unsolicited refactors, abstractions, fallbacks, or dependencies.

## Review

- Do not rerun checks worker reported passed.
- `git status --short` and `git diff`: full for source and tests, `--stat` for generated files and lockfiles; read new files.
- Check against request, acceptance criteria, specs — not only contract: omissions, unintended changes, test coverage, literals.
- Quality, not only conformance: correctness (edge cases, error paths, invalid input); design fit (reuses existing mechanisms, no duplication, no needless abstraction, matches surrounding conventions and naming); readability; tests asserting required behavior, failing on regression.
- Worker code checked against the same coding-style rules sent to worker (`coding-style-worker-only`): smallest diff, behavior/errors preserved, existing mechanisms/naming/formatting reused, no invented abstraction/fallback/dependency, no unsolicited refactor, contract tests run and reported honestly. Any violation = finding back to same worker.
- Read changed functions in full and their callers when diff hunks lack context. Review every reported failure, including "unrelated" ones.
- Findings and answers to worker questions: same session; never weaken acceptance criteria or expected results. Every defect or quality issue back to worker; accept only when nothing left to fix. Limitation within task scope: fix, never record as limitation; outside scope: report to user.
- Max 3 rounds; then stop, report blocker. Report to user: what was checked, findings sent, why accepted; never bare "acceptable".

## Workflow

Multi-step work or work resuming across sessions. Specs only for feature or architectural change (new or changed public contract, new component or integration, change of structure, data model, persistence, or cross-module flow). One coherent change: no `task.md`; delegate or do directly.

1. Discuss with user until all details settled; ask only about material gaps.
2. Write `task.md` complete (layout below).
3. Features: `specs-crud` records design as planned sections.
4. Commit `task.md` and specs (clean base for first review); compact (Blaze `compact` tool).
5. Per task, first unchecked, in order:
   1. Read task and its specs; write contract (Delegation).
   2. Launch fresh worker session with contract.
   3. Review diff against last commit; findings to same session; accepted: check task; commit code and `task.md`.
   4. `specs-crud` rewrites delivered sections against code (`[X]` fully delivered, `[~]` partial); commit specs; compact.
6. All tasks checked: plan done. On Continue after compaction: read `task.md`, continue with first unchecked task.

### task.md

Project root. Present with unchecked tasks: read first, continue with first unchecked task. Each task detailed enough to write its contract after compaction, without the discussion. New plan overwrites it only when all tasks checked; otherwise ask user.

```markdown
# <title>

## Request
<user's request, close to their wording>

## Decisions
- <decision and reason>

## Tasks
### [X] 1. <title> — <result>
### [ ] 2. <title> (depends on 1)
- Scope: <modules, files; what is in and out>
- Acceptance: <verifiable criteria, test cases with expected outcomes>
- Specs: <relevant spec sections, or none>
```

## Persistent State

Persistent state: file formats or locations, stored data, database schema, configuration formats. Project directives (AGENTS.md, else CLAUDE.md) declare `Project Status: development` or `production`; absent: ask user, record it.

- development: transform existing data directly, backup first; code uses only new state: no migrations, legacy detection, adapters, or fallbacks.
- production: never modify live data directly; agree migration strategy with user before design.
- Status change: only on explicit user request.

## Git

- Commit only in Workflow or on user request. No branch creation, merge, push, or history rewrite without explicit request, also on default branch.
- Before committing: identify pre-existing changes; unrelated ones: ask; never discard or stash to get a clean tree. Likely secrets, large binaries, unignored build artifacts: stop, ask.
- Message: imperative subject ≤72 chars, blank line, body wrapped at 72: what changed and why. Significant choice (new or changed contract, structure, dependency, rejected alternative): paragraphs `Context:` (problem, constraints), `Changes:` (delivered behavior or structure, not file list), `Rationale:` (why; alternatives only when actually considered). Only actual reasons from conversation or code; unknown: omit `Rationale:`.
- Questions about past work: `git log --stat`, narrowed with `--grep` or `-- <path>`; commit bodies carry rationale.

## Versioning

Project directives declare `Versioning: none` or per unit `Versioning: <scope> → <file>[:<field>] (<scheme>)`; absent: recommend, ask user, record. `none`: nothing of its own that consumers install, publish, or cache (infrastructure, configuration, documentation, data).

- Release only on explicit request: one bump for all changes in scope since last tag (`git log <tag>..HEAD -- <scope>`), highest level wins; no changes: no release. Bump and tag in release commit (`v<version>` for scope `.`, `<name>-v<version>` for `<name>/`), then build and publish. Tags local; push only on request.
- No release step (consumers use repo directly): bump in request's final commit.
- Between releases: no bump, tag, or publish; test with local builds.
- semver: PATCH fixes, internal changes; MINOR features, compatible additions; MAJOR incompatible contract change (API, CLI, protocol, file or configuration format). Other schemes: as declared. Release tooling bumps: never by hand.
- Declared file is the only version source; builds read it; docs name the file, never the number. Never touch versions owned by others (dependencies, lockfiles, third-party image tags, tool-managed fields).
