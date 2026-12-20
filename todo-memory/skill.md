# Project Memory

One project-memory system; three item types:

- `[TODO]` — concrete work remaining.
- `[PLAN]` — implementation/execution sequence.
- `[IDEA]` — proposal/possibility, not yet adopted.

Store items in `{WORK_DIR}/todos/`. One coherent item per file.

## Creation

- Create exactly one file per requested item, unless user explicitly asks for multiple.
- Enter creation mode on explicit user request to:
  - write/note/save/record a TODO;
  - write/note/save/record a plan;
  - write/note/save/record an idea;
  - preserve project requirement/implementation thought for later.
- Do not create file for ordinary discussion, analysis, unrecorded idea.
- Infer type from request. Type unclear: ask TODO/PLAN/IDEA. Do not guess.

## Filename

Use shape:

```text
YYYYMMDDTHHMMSS-[TYPE][STATUS]-suggestive_name-keyword1-keyword2-keyword3-keyword4-keyword5.md
```

Active items: omit `[STATUS]`:

```text
20260713T120000-[TODO]-cache_report-openai-cache-usage-parser-tests.md
20260713T120500-[PLAN]-usage_refactor-provider-normalization-tests.md
20260713T121000-[IDEA]-session_debug-raw-json-provider-analysis-future.md
```

Completed/postponed/rejected items:

```text
20260713T130000-[TODO][DONE]-cache_report-openai-cache-usage-parser-tests.md
20260713T131000-[PLAN][POSTPONED]-usage_refactor-provider-normalization-tests.md
20260713T132000-[IDEA][REJECTED]-alternate_cache-backend-future-storage-design.md
```

Rules:

- Use local project timestamp at creation time.
- Keep timestamp first for chronological sorting.
- `[TYPE]`: exactly `[TODO]`, `[PLAN]`, or `[IDEA]`.
- `[STATUS]`: optional; exactly `[DONE]`, `[POSTPONED]`, or `[REJECTED]`.
- Maximum one status. Statuses mutually exclusive.
- No status = active.
- `[DONE]` = implemented or otherwise fully completed and verified.
- `[POSTPONED]` = intentionally deferred.
- `[REJECTED]` = declined, abandoned, or no longer wanted.
- One concise lowercase ASCII `suggestive_name`; join words with `_`.
- Add exactly five lowercase ASCII keywords after suggestive name.
- Separate filename components with hyphens. No spaces. No Romanian diacritics.
- Add no components after fifth keyword, except `.md`.

## File content

Every file must contain exactly three sections:

```md
# <TYPE>: <short title>

## WHAT MUST BE DONE
<For TODO: concrete remaining work. For PLAN: intended outcome and scope. For IDEA: proposed capability or direction and what adoption would mean.>

## WHY IT MUST BE DONE
<Problem, reason, or opportunity supported by the conversation and repository context.>

## HOW IT MUST BE DONE
<Implementation approach, constraints, affected areas, decisions, open questions, and validation expectations. For an unadopted IDEA, record evaluation notes instead of inventing implementation details.>
```

Rules:

- Write all files in English, including titles, filenames, technical content.
- Derive content only from user request, conversation, repository context.
- Invent no requirements, rationale, decisions, implementation details.
- One coherent item per file.
- Do not mark item done after analysis/planning alone.
- IDEA may become `[DONE]` when implemented or fully integrated.
- Rejected/postponed item must retain file as history.

## Status changes

When fully implemented and verified:

1. Keep original timestamp, type, title, keywords.
2. Add `[DONE]` after `[TYPE]`.
3. Rename file. Do not change identity components.
4. Update `HOW IT MUST BE DONE` with validation performed.

Intentionally deferred/rejected: use `[POSTPONED]`/`[REJECTED]`; record reason and date in `HOW IT MUST BE DONE`.

Do not use `[ACTIVE]`, `[BLOCKED]`, `[CANCELED]`, `[ARCHIVED]`. Active = default. Blocked/canceled reason belongs in content.

## Query mode

Enter query mode when user asks: what remains; what TODOs/plans/ideas exist; what is incomplete; what is done; what is postponed/rejected; next project work.

Rules:

1. Read only filenames in `{WORK_DIR}/todos/` first.
2. Report each filename with type and status.
3. Derive status only from filename: no status = active; `[DONE]`, `[POSTPONED]`, `[REJECTED]` = explicit.
4. Open no file automatically.
5. Open file only when user explicitly names or clearly identifies it.
6. Summary requested, no file identified: ask which file to load; do not read all files.
7. Infer no item details beyond type, status, title, keywords from filenames.

## Implementation boundary

Skill records/reads project memory only. No authorization for application-code changes. After creating/reading item, wait for explicit implementation command — e.g. `proceed`, `go`, `begin`, `implement this`, `do it` — before changing application code.

## Safety

- Read file back after writing/renaming.
- If result mismatches requested type/status/content/filename rules: stop; report mismatch.
- Never delete TODO/PLAN/IDEA history automatically.
- When uncertain rejected vs retained: retain item; ask user.
