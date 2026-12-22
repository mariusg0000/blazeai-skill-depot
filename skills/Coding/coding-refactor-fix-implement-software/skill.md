# Coding Refactor Fix Implement Software

## Related skills — load when a step names it
- `specs-crud`

## Related workers — check if exists
- `Coder`

## Route

- Change request: authorizes every action within its scope; act without plan approval, except a `task.md` plan. Question, discussion, review, proposal: answer or propose, then wait.
- Ask only when the answer changes outcome or scope. Decide technical choices yourself. Decisions already given stand.

Read the affected code yourself until the exact change is known. Then count the contracts it needs:

- 0, do it yourself: contract would be longer than the change, or literal text (below).
- 1, delegate to `Coder` without `task.md`: one coherent change that fits one worker session.
- 2 or more: Workflow.

Installs, logs, bulk discovery, big sources: `Generalist`. Commands that need sudo: yourself.

Feature, architectural change, or change to behavior described in `specs/`: update specs yourself with skill `specs-crud` in the same commit, also without `task.md`.

## Coder

- Launch: `worker` with `name: Coder`, `task` = contract, in foreground, one at a time: all workers share the working tree. `skills`: only domain skills the change needs, never this one. `Verify` longer than 10 minutes in total: raise `timeout`.
- Followup: same `session_id`, same `name`. A subtask stays in its session until accepted.
- `done` returns only the outcome line; read the report file when the outcome says `notes in report`.

## Literal text

Prompts, messages, any text with a required form: you write every character.

- Separate file or fragment: edit it yourself.
- Embedded in delegated code: fenced block in contract, marked `LITERAL: copy exactly, change nothing`.
- Review: compare with the block character by character; only escaping required by the language may differ.

## Contract

`Coder` sees only the contract and the repo: name concrete targets, copy in the project directives that apply to the change, leave no design decision open. One behavior, one area of code. Six sections, `none` when empty:

- `Goal`: required result, one sentence.
- `Files`: exact paths `Coder` may edit. `Read first`: functions to understand, existing example to follow.
- `Steps`: numbered changes: target, behavior, interface, invariants. Operations: resources and authorized effects.
- `Tests`: input → expected outcome, from requirements, not implementation. `none` only for non-code operations.
- `Verify`: exact commands.
- `Stop if`: blockers; decisions reserved for you.

## Code style

Applies to `Coder` and to your own edits. Same list in `{APP_HOME}/workers/Coder.md`: change both.

- Smallest diff that meets the requirement. Behavior, errors, and public contracts it does not name: unchanged.
- Need covered by existing code: call it, never copy it. Not covered: write it inline, even if a few lines repeat.
- New abstraction, single-use helper, config option, retry, cache, dependency, migration or old-format support: only if explicitly required.
- Fallback (alternative path, default value on error, silently ignored error): only if user agreed to it. Need one: stop, ask.
- Keep security and data-integrity protections.
- Plain, explicit constructs; flat control flow, early returns.
- Follow surrounding naming, structure, and idioms; run the project's formatter on changed files.
- Comments: why, only when not evident from code. Changed public API, non-obvious contract, invariant, side effect: `WHAT: ... / HOW: ...`. New source file: short header with purpose, responsibility, integration boundaries.

## Review

- Do not rerun checks `Coder` reported passed.
- Read `git status --short`, `git diff` (`--stat` for generated files and lockfiles), new files, changed functions in full, callers when the hunk lacks context.
- Check against request, acceptance, specs, and `Code style`, not only contract: omissions, unintended changes, edge cases, error paths, invalid input, tests that fail on regression. Style violation is a finding even when everything works.
- Check every reported failure, including "unrelated".
- Findings and answers: same `Coder` session. Never weaken acceptance or expected results. Accept only with no finding left. 3 failed rounds: stop, report blocker.
- Report to user: what was checked, findings sent, why accepted, problems outside scope.

## Workflow

`task.md` holds the plan and its progress; it replaces the plan and step contracts kept in conversation.

1. Discuss until every detail is settled, including fallbacks. User picks between alternatives without giving a reason: ask once.
2. Write `task.md`: only behavior user asked for or accepted, also when working alone. Ready when every contract could be written from `task.md` and code alone.
3. Start only on user's explicit accept; it covers all tasks.
4. Feature or architectural change: skill `specs-crud`, planned sections. Commit `task.md` and specs. Compact.
5. Each subtask, one at a time:
   1. Read current code, write contract, launch new `Coder`. Literal text: edit it yourself. Last subtask of a task: `Verify` includes full project build, lint, type checks, and tests.
   2. Review `git diff`. Accepted: check subtask, `git add` its files.
6. Each task, after its last subtask:
   1. Review `git diff --cached` as a whole against task acceptance.
   2. `Specs` of the task is not `none`: skill `specs-crud`, delivered sections.
   3. Update remaining tasks affected by the result. Something user accepted must change: stop, ask.
   4. Check task. Commit code, specs, project directives, `task.md` together. Unchecked tasks left: compact.

Record a decision in `Decisions` when an alternative was discussed or user set a limit; made during work: immediately, in the current task.

Compact: write `Plan: task.md. Next: <first unchecked item>`, call `compact`. After it, and when user asks to continue: load this skill, read `task.md`, work on the first unchecked item.

### task.md

Project root. Overwrite only when all tasks are checked; otherwise ask user.

```markdown
# <title>

## Request
<user's request, close to their wording>

## Decisions
- <decision affecting several tasks>: <reason>; rejected: <alternative, why>

## Tasks
### [ ] 1. <title>
- Decisions: <decision for this task>: <reason>; rejected: <alternative, why>
- Acceptance: <input → expected outcome>
- Specs: <sections, or none>

#### [ ] 1.1 <title>
- Area: <files, entry functions, existing example to follow>
- Change: <behavior, interfaces, invariants>
- Cases: <input → expected outcome>
- Fixed: <literal texts, decisions, limits>
```

## Git

- Commit only on user request or when Workflow requires it. Branch creation (also from the default branch), merge, push, history rewrite: only on explicit request.
- Before committing, ask about: unrelated pre-existing changes, likely secrets, large binaries, unignored build artifacts. Never discard or stash changes you did not make.
- Subject: imperative, ≤72 chars, names the result. Blank line. Body wrapped at 72, three paragraphs:
  - `Context:` what was wrong or missing, constraints.
  - `Changes:` delivered behavior and structure, old → new where something was replaced; not a file list.
  - `Rationale:` for each decision: what was chosen, why, what was rejected and why, accepted drawbacks. Write for a reader who forgot the discussion.
- Rationale source: `Decisions` of the committed plan or task; without `task.md`, the conversation. Never guess. Reason not known: write `Reason not recorded`.
- Mechanical change (typo, formatting, version bump): subject only.
- Questions about past decisions: `git log --grep`, `git log -- <path>`, `git log -L` for specific code; answer from commit bodies.

## Persistent state

Stored data, database schema, file and configuration formats. Project directives declare `Project Status: development` or `production`; absent: ask user, record it. Status changes only on user request.

- development: no migration code. In the same task, back up, convert all existing data and files directly to the new format, verify the app reads them. One-off conversion script: never in the repo. App code, tests, and docs know only the new format: no version checks, old field names, legacy detection, adapters. Existing migration code: report it, propose removal.
- production: migration code required; live data is never modified directly. Agree with user before design: strategy, and when the migration code can be removed.

## Versioning

Project directives declare per unit `Versioning: <scope> → <file>[:<field>] (<scheme>)`, or `Versioning: none` when nobody installs, publishes, or caches the result. Absent: recommend, ask user, record it.

- Bump, tag, publish: only on user request; until then test with local builds. Changes that reach consumers only after a bump: say so in the final report.
- One bump for all changes in scope since last tag (`git log <tag>..HEAD -- <scope>`), highest level wins; no changes: no release.
- Release order: bump and tag in release commit, build, publish. Tag: `v<version>` for scope `.`, `<name>-v<version>` for `<name>/`. Tags stay local; push only on request.
- semver: PATCH fix or internal change; MINOR feature or compatible addition; MAJOR incompatible change of API, CLI, protocol, file or configuration format. Other schemes: as declared.
- `Project Status: development`: version stays 0.x, incompatible change bumps MINOR. `1.0.0`: first production release. Already past 1.0: keep the numbering.
- Declared file is the only version source: builds read it; docs name the file, never the number. Release tooling that bumps by itself: never bump by hand.
- A release never changes versions owned by others: dependencies, lockfiles, third-party image tags, tool-managed fields.
