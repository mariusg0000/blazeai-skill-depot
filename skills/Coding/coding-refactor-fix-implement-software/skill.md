# Coding Refactor Fix Implement Software


## Related skills — load before use
- `specs-crud`

## Related workers — check if exists
- `Coder`

## Core

- KISS: requested scope only; simplest working way. No speculative/unrelated work.
- Clear change request: authorize all in-scope actions; no separate plan approval or "go". Questions/discussion/reviews/proposals: authorize no changes — answer/propose, then wait.
- Ask only when ambiguity materially changes outcome/scope; resolve ordinary technical choices yourself; never reconfirm settled decisions.
- Investigate only for concrete question; start directly relevant sources; no exploring to accumulate context.
- Design: reuse existing mechanisms; fewest new concepts/files/state. Helpers/abstractions/config/fallbacks/retries/caches/guards: only for explicit requirement or concrete evidence; keep required security/data-integrity protections.
- Existing behavior incl. errors: unchanged unless required. Performance: only on measured need.
- Main: read affected code itself, never via workers, until exact change known. Batch independent calls (none needs another's result/success) in one response.
- Design (new component/public contract/data model/cross-module flow): settle requirements + acceptance criteria with user first; state design in few lines.

## Delegation

- Context small, for coordination. Main: decisions/requirements/architecture/scope/review/Git. `Coder` worker: delegated code/tests/builds (coding-style rules in its body). `Generalist` worker: specs/docs and noisy non-code shell (installs/logs/bulk discovery/big sources).
- Do directly: decisive sources; short commands, small output; few-line edits, one file, correctness evident from diff. Main also write code itself when exact text matters (prompts/messages/literals); direct main code edits follow the same coding-style rules as `Coder` body.
- Overhead test first: if worker contract+review would cost more than the change itself (trivial edit, one-line text/prompt change), main does it directly instead of delegating.
- Blaze worker: contract only; no conversation/sudo. Delegated code/tests → launch named `Coder`; specs/docs only → `Generalist` + pass `specs-crud`; one step spanning both → `Coder` + pass `specs-crud`; other/no-code → `Generalist`, no skills. Never pass this skill to a worker (main only; `Coder` `required_skills` gates worker-tool launches on main having it loaded, `exec` ignores it) and never pass/load any coding-style skill (`Coder` body carries those rules). One step per worker; followup = resume same session_id with same `name`. Main commits; worker commits only if contract explicitly authorizes.
- Text must appear literally in code (messages/prompts): verbatim in fenced block in contract; worker copies unchanged.

### Contract

Every worker task = contract from request/existing contracts/design when present. One coherent change + tests; few files; fit one worker session without compaction; split larger work. All six sections, concise; `none` when empty:

- `Goal`: one sentence; required result.
- `Files`: exact paths worker may edit; anything may be read.
- `Steps`: numbered required changes: targets/behavior/interfaces/invariants/resources + authorized effects. Local names/command syntax only when contractual.
- `Tests`: concrete cases/inputs/expected outcomes from requirements (not implementation); existing coverage. `none` only for non-code operations.
- `Verify`: exact commands.
- `Stop if`: concrete blockers; decisions reserved for main.

Exact code only when literal form matters. `Coder`: choose local details within contract/conventions; its body already enforces smallest diff, reuse, formatter, no unsolicited refactors/abstractions/fallbacks/dependencies — do not restate style rules in the contract; add only task-specific constraints.

## Review

- Do not rerun checks worker reported passed.
- `git status --short` + `git diff`: full for source/tests; `--stat` for generated files/lockfiles; read new files.
- Check vs request/acceptance criteria/specs — not only contract: omissions/unintended changes/test coverage/literals.
- Quality, not only conformance: correctness (edge cases/error paths/invalid input); design fit (reuse existing mechanisms; no duplication/needless abstraction; match surrounding conventions/naming); readability; tests assert required behavior, fail on regression.
- Check worker code vs coding-style rules in `Coder` body (same rules main reviews against): smallest diff; behavior/errors preserved; existing mechanisms/naming/formatting reused; no invented abstraction/fallback/dependency; no unsolicited refactor; contract tests run/reported honestly. Any violation = finding → same `Coder` session.
- Read changed functions fully + callers when diff hunks lack context. Review every reported failure, incl. "unrelated".
- Findings + answers to worker questions: same session, resumed with same `name` (`Coder` for code); never weaken acceptance criteria/expected results. Every defect/quality issue → same worker; accept only when nothing left to fix. Limitation in task scope: fix, never record as limitation; outside scope: report to user.
- Max 3 rounds; then stop, report blocker. Report to user: checked/findings sent/why accepted; never bare "acceptable".

## Workflow

Multi-step work or work resuming across sessions. Specs only for feature/architectural change (new/changed public contract; new component/integration; changed structure/data model/persistence/cross-module flow). One coherent change: no `task.md`; delegate or do directly.

1. Discuss with user until all details settled; ask only about material gaps.
2. Write `task.md` complete (layout below).
3. Features: `specs-crud` record design as planned sections.
4. Commit `task.md` + specs (clean base for first review); compact (Blaze `compact` tool).
5. Per task, first unchecked, in order:
   1. Read task + specs; write contract (Delegation).
   2. Launch fresh worker session with contract: `Coder` for code tasks, `Generalist` for specs-only/non-code tasks.
   3. Review diff vs last commit; findings → same session (same `name`); accepted: check task; commit code + `task.md` (main commits).
   4. `specs-crud`: rewrite delivered sections vs code (`[X]` fully delivered, `[~]` partial); commit specs; compact.
6. All tasks checked: plan done. On Continue after compaction: read `task.md`; continue first unchecked task.

### task.md

Project root. Present with unchecked tasks: read first; continue first unchecked task. Each task detailed enough: write contract after compaction, without discussion. New plan overwrites only when all tasks checked; otherwise ask user.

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

Persistent state = file formats/locations, stored data, database schema, configuration formats. Project directives (AGENTS.md, else CLAUDE.md) declare `Project Status: development` or `production`; absent: ask user, record.

- development: transform existing data directly, backup first; code uses only new state: no migrations/legacy detection/adapters/fallbacks.
- production: never modify live data directly; agree migration strategy with user before design.
- Status change: only on explicit user request.

## Git

- Commit only in Workflow or on user request. No branch creation/merge/push/history rewrite without explicit request, also on default branch.
- Before committing: identify pre-existing changes; unrelated: ask; never discard/stash for clean tree. Likely secrets/large binaries/unignored build artifacts: stop, ask.
- Message: imperative subject ≤72 chars; blank line; body wrapped at 72: what changed + why. Significant choice (new/changed contract/structure/dependency/rejected alternative): paragraphs `Context:` (problem/constraints), `Changes:` (delivered behavior/structure, not file list), `Rationale:` (why; alternatives only when actually considered). Only actual reasons from conversation/code; unknown: omit `Rationale:`.
- Past-work questions: `git log --stat`, narrowed with `--grep` or `-- <path>`; commit bodies carry rationale.

## Versioning

Project directives declare `Versioning: none` or per unit `Versioning: <scope> → <file>[:<field>] (<scheme>)`; absent: recommend, ask user, record. `none` = nothing own that consumers install/publish/cache (infrastructure/configuration/documentation/data).

- Release only on explicit request: one bump for all in-scope changes since last tag (`git log <tag>..HEAD -- <scope>`); highest level wins; no changes: no release. Bump + tag in release commit (`v<version>` for scope `.`, `<name>-v<version>` for `<name>/`), then build + publish. Tags local; push only on request.
- No release step (consumers use repo directly): bump in request's final commit.
- Between releases: no bump/tag/publish; test with local builds.
- semver: PATCH fixes/internal changes; MINOR features/compatible additions; MAJOR incompatible contract change (API/CLI/protocol/file or configuration format). Other schemes: as declared. Release tooling bumps: never by hand.
- Declared file = only version source; builds read it; docs name file, never number. Never touch versions owned by others (dependencies/lockfiles/third-party image tags/tool-managed fields).
