# Project Memory

Use one project-memory system for three item types:

- `[TODO]` — concrete work that remains.
- `[PLAN]` — an implementation or execution sequence.
- `[IDEA]` — a proposal or possibility not yet adopted.

Store items in `{WORK_DIR}/todos/`. Keep each file focused on one coherent item.

## Creation triggers

Create exactly one file per requested item unless the user explicitly asks for multiple.

Enter creation mode when the user explicitly asks to:

- write, note, save, or record a TODO;
- write, note, save, or record a plan;
- write, note, save, or record an idea;
- preserve a project requirement or implementation thought for later.

Do not create a file for ordinary discussion, analysis, or an unrecorded idea.

Infer the type from the request. If the type is unclear, ask whether it is a TODO, PLAN, or IDEA instead of guessing.

## Filename

Use this shape:

```text
YYYYMMDDTHHMMSS-[TYPE][STATUS]-suggestive_name-keyword1-keyword2-keyword3-keyword4-keyword5.md
```

For active items, omit `[STATUS]`:

```text
20260713T120000-[TODO]-cache_report-openai-cache-usage-parser-tests.md
20260713T120500-[PLAN]-usage_refactor-provider-normalization-tests.md
20260713T121000-[IDEA]-session_debug-raw-json-provider-analysis-future.md
```

For completed, postponed, or rejected items:

```text
20260713T130000-[TODO][DONE]-cache_report-openai-cache-usage-parser-tests.md
20260713T131000-[PLAN][POSTPONED]-usage_refactor-provider-normalization-tests.md
20260713T132000-[IDEA][REJECTED]-alternate_cache-backend-future-storage-design.md
```

Rules:

- Use the local project timestamp at creation time.
- Keep the timestamp first for chronological sorting.
- `[TYPE]` must be exactly `[TODO]`, `[PLAN]`, or `[IDEA]`.
- `[STATUS]` is optional and must be exactly `[DONE]`, `[POSTPONED]`, or `[REJECTED]`.
- Use at most one status; statuses are mutually exclusive.
- No status means active.
- `[DONE]` means implemented or otherwise fully completed and verified.
- `[POSTPONED]` means intentionally deferred.
- `[REJECTED]` means declined, abandoned, or no longer wanted.
- Use one concise lowercase ASCII `suggestive_name`; join its words with `_`.
- Add exactly five lowercase ASCII keywords after the suggestive name.
- Separate filename components with hyphens; do not use spaces or Romanian diacritics.
- Do not add components after the fifth keyword except `.md`.

## File content

Every file must contain exactly these three sections:

```md
# <TYPE>: <short title>

## WHAT MUST BE DONE
<For TODO: concrete remaining work. For PLAN: intended outcome and scope. For IDEA: proposed capability or direction and what adoption would mean.>

## WHY IT MUST BE DONE
<Problem, reason, opportunity, or trigger supported by the conversation and repository context.>

## HOW IT MUST BE DONE
<Implementation approach, constraints, affected areas, decisions, open questions, and validation expectations. For an unadopted IDEA, record evaluation notes instead of inventing implementation details.>
```

Rules:

- Write all files in English, including titles, filenames, and technical content.
- Derive content only from the user's request, conversation, and repository context.
- Do not invent requirements, rationale, decisions, or implementation details.
- Keep one coherent item per file.
- Do not mark an item done after analysis or planning alone.
- An IDEA may become `[DONE]` when it is implemented or fully integrated.
- A rejected or postponed item must retain its file as history.

## Status changes

When the item is fully implemented and verified:

1. Keep the original timestamp, type, title, and keywords.
2. Add `[DONE]` after `[TYPE]`.
3. Rename the file without changing its identity components.
4. Update `HOW IT MUST BE DONE` with the validation performed.

When intentionally deferred or rejected, use `[POSTPONED]` or `[REJECTED]` and record the reason and date in `HOW IT MUST BE DONE`.

Do not use `[ACTIVE]`, `[BLOCKED]`, `[CANCELED]`, or `[ARCHIVED]`; active is the default, and the reason for a blocked or canceled item belongs in the content.

## Query mode

Enter query mode when the user asks what remains, what TODOs/plans/ideas exist, what is incomplete, what is done, what is postponed or rejected, or what the next project work is.

Rules:

1. Read only filenames in `{WORK_DIR}/todos/` first.
2. Report each filename with its type and status.
3. Derive status only from the filename: no status is active; `[DONE]`, `[POSTPONED]`, and `[REJECTED]` are explicit.
4. Do not open any file automatically.
5. Open a file only when the user explicitly names it or clearly identifies it.
6. If the user asks for a summary without identifying a file, ask which file to load instead of reading all files.
7. Do not infer item details beyond type, status, title, and keywords from filenames.

## Implementation boundary

This skill records and reads project memory; it does not authorize application-code changes. After creating or reading an item, wait for an explicit implementation command such as `proceed`, `go`, `begin`, `implement this`, or `do it` before changing application code.

## Safety

- Read a file back after writing or renaming it.
- If the result does not match the requested type, status, content, or filename rules, stop and report the mismatch.
- Never delete TODO, PLAN, or IDEA history automatically.
- When uncertain whether an item is rejected or should be retained, retain it and ask the user.
