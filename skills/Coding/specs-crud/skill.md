# Specs CRUD

## Content

Record features and structural or architectural changes: component responsibilities, integration boundaries, principal flows, public contracts, durable constraints and limits.

Leave out implementation details, routine maintenance, mechanical edits, fixes restoring an existing contract, file inventories, test commands, task history. Nothing else in scope: no specs update.

Facts only from the conversation, code, and reported verification. Information missing, or specs conflict with code outside the current change: ask user about the specific gap. Never invent behavior, rationale, or paths.

## When

- Plan accepted (`task.md`): write planned sections `[ ]` before implementation.
- Code accepted in review: rewrite affected sections from the accepted diff and current code, in the same commit as the code. Without `task.md`: write `[X]` directly.
- User asks to record a requirement for later: `[ ]`.

## Marks

One requirement, one section, one mark:

- `[ ]` planned: described as proposed, never as existing.
- `[~]` partial: delivered part described as real, remaining part listed as planned. Separable parts: split into `[X]` and `[ ]`.
- `[X]` delivered: code accepted in review; full build, lint, type checks, and tests pass. Rewrite the section, do not only change the mark: actual behavior, contracts, limits; remove `Acceptance:`; add `Sources:`; keep `Rationale:`.
- `[P]` postponed: one-line reason.
- Canceled: delete the section and inbound links; last section of a document: also the document and its index entry.

## Files

- Project with `specs/design/` and `specs/implemented/`: edit its documents in place, in that layout; migrate only on explicit user request.
- `specs/specs.md`: index of all documents.
- `specs/<module>/<subject>.md`: every module is a folder, one level deep, also with a single subject (`specs/<module>/<module>.md`).
- Names: lowercase kebab-case. Module: functional area. Subject: durable responsibility, never a task or date; does not repeat the module name.
- Update the existing document; create one only for a distinct subject. Subject spanning modules: one home, links from the others.
- Maximum 70,000 bytes per file; above: split by meaning within the module. Boundaries unclear: ask user.

## Document style

Written for people: English, complete short sentences, plain words, one idea per sentence. Explain a project-specific term at first use. Lists for conditions, steps, limits.

Concise: only what a reader needs to understand or safely change the behavior. Each fact in one place, linked from elsewhere.

```markdown
# <Subject>

WHAT: <responsibility or contract>
HOW: <main approach, invariant, or integration boundary>

## Scope
<what it covers and excludes, one or two sentences>

## Requirements

### [X] <Requirement>
<delivered behavior, contracts, limits>
Rationale: <only when non-obvious>
Sources: `internal/x/y.go` (`FuncName`), `prompts/z.md`

### [ ] <Requirement>
Description: <desired behavior and limits>
Acceptance: <observable completion criteria>
Rationale: <only when non-obvious>

## Constraints
<limits spanning requirements; durable facts no project code implements>

## Open Questions
<unresolved points>
```

- Required: `Scope`, `Requirements`. Other sections: only with content.
- `Rationale:`: the need, constraint, or quality goal behind a non-obvious choice, taken from `Decisions` in `task.md` or the conversation. "User requested it" is not a rationale. Missing and it affects the solution: ask user; otherwise omit.
- `Sources:`: on every `[X]`; project-relative paths of version-controlled files implementing the requirement, optionally with symbol names. No line numbers or globs. Directory: only when all of it is the implementation.
- Fact no project code implements (external dependency, operating procedure, project-wide rule): `Constraints`, without mark or `Sources:`.

## Index

`specs/specs.md`: title `# Specifications`, legend of marks once, `## <module>` headings in alphabetical order, entries sorted by filename. Every document once; not the index itself.

```markdown
## orders

- [~] [orders/checkout.md](orders/checkout.md) — Checkout requirements, payment flow, and recovery behavior.
  Keywords: orders, checkout, payments, delivery, totals, validation, recovery, retries, confirmation, cancellation
```

- Mark: the one shared by all requirements of the document, otherwise `[~]`.
- Description: one sentence. Keywords: exactly ten, distinct, English, from the module's vocabulary.
- Links: relative Markdown, inside `specs/`; no wikilinks. Rename, move, split, delete: update inbound links.

## Procedure

1. Find module and document in the index. Existing organization conflicts with the change: ask user.
2. Edit or create the document.
3. Update its index entry and links.
4. Update project directives where they no longer match (below).
5. Check: every `[X]` has `Sources:` naming existing files; links and anchors resolve; index entry complete; no fact duplicated; a reader without the conversation can follow the text.
6. Report updated paths and unresolved gaps.

## Project directives

File: project-root `AGENTS.md`; absent: `CLAUDE.md`; both absent: create `CLAUDE.md`. Snapshot of the current project for a model without history; not a changelog, specs digest, or task handoff. `Overview`, `Operating Model`, `Source Authority`, `Project Map`: at most 1,000 words together; above: remove secondary details.

- Title `# Project: <name>`; directly under it the `Project Status:` and `Versioning:` lines, as defined in skill `coding-refactor-fix-implement-software`.
- `## Mandatory Rules`: existing rules verbatim, changed only on user request. None recorded: say so; do not derive rules from implementation choices.
- `## Overview`: purpose, main capabilities.
- `## Operating Model`: principal components, flows, integrations, durable operational constraints.
- `## Source Authority`: code establishes behavior; `[X]` sections in `specs/` document it, other marks are intent; reasons are in `specs/` and commit messages. Specs may lag code: report conflicts.
- `## Project Map`: main paths and their responsibilities; `specs/specs.md` as entry point, not loaded automatically.

Replace outdated descriptions, do not append. Planned work: only when orientation needs it, marked as planned. Other content (user notes, tool-generated sections): unchanged. Unique facts to move or remove: agree the destination with user first.
