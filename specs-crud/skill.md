# Specifications

Trigger: writing/updating project specifications under `specs/` (module folders, `specs.md` index) or project-root `CLAUDE.md` context. Load also when user discusses new feature, requirement, architectural/structural change — so recordable — and after such change implemented + verified.

- Principle: one living specification per subject. Requirement recorded as planned before implementation, then rewritten to match reality once delivered. Not every task/code change.
- Facts only: established in conversation, implementation, reported verification. Read source only to confirm specific fact being documented; not to review project or enrich documentation beyond task.

## Scope

- Threshold: structural or architectural change. Apply to planned + delivered alike.
- Record only: high-level component responsibilities, integration boundaries, principal flows, public contracts, durable constraints/limits.
- Exclude: fine implementation details, ignore-pattern lists, routine maintenance, mechanical edits, fixes restoring existing contract, file inventories, test commands, task histories.
- Only excluded material → no specification update. Do not create documents to satisfy workflow stage.
- Prefer relevant existing document. New document: distinct subject required, not merely new task.
- Explicit documentation request: apply skill directly, without prerequisite coding stages. Does not waive content boundary. Does not authorize documentation cleanup beyond request.
- Essential info missing, or conflict with existing documentation/code: ask user about specific gap/contradiction. Never invent behavior, rationale, paths.

## Lifecycle and Marks

Each requirement = one section; mark = intent vs reality.

- `[ ]` planned: recorded once details settled with user, before implementation. Proposed behavior as proposed, never as existing.
- `[~]` partial: delivered part described as real; remaining part listed explicitly as planned. Separable parts: prefer split into `[X]` + `[ ]`.
- `[X]` implemented: delivered + verified (all tests/checks — build, lint, type checks — pass). `→[X]` = rewrite, not tick: revise against code (actual behavior, contracts, limits), drop acceptance criteria, add source references.
- `[P]` postponed: deliberately deferred, one-line reason.
- Canceled: delete section entirely, with index entry + inbound links. No canceled/superseded content in `specs/`; history = version control + commit messages.
- Only `[X]` + delivered part of `[~]` describe current behavior; all else = intent.
- Never mark completion during checks or between remediation rounds. Never infer verification, test results, acceptance.
- Implementation authorization from user request; not recorded in specs.
- Code changes delivered behavior → update affected `[X]` in same task.
- Code vs `[X]` conflict: flag, never silently reconcile.

## Documentation Structure

- Project-root `CLAUDE.md`: compact mandatory rules, project overview, operating model, source authority, project map (quick-orientation contract below). Not incremental delivery log.
- `specs/specs.md`: on-demand linked index of all specification documents (format below).
- `specs/<module>/<subject>.md`: every module = folder, even single subject (`specs/<module>/<module>.md`). One folder level only.
- Working notes, Git artifacts: not specifications.

## Module Organization and Naming

- Same functional map + naming style across projects.
- Folder/file names: lowercase kebab-case.
- Modules: functional areas. Subjects: durable responsibilities/capabilities. Not tasks, not delivery dates. Folder carries module → file name does not repeat it.
- Cross-module subject: one primary home; link from other affected documents.
- Update existing relevant document before creating another.
- Split out subject only when coherent distinct topic; not per feature/paragraph.
- No empty overview files. Split by meaning before size ceiling forces arbitrary division.

## Document Style and Content

- Predictable English headings, concise factual Markdown, no mandatory filler. Each fact: one primary home; link related material.
- Required every document: `## Scope`, `## Requirements`. Optional, omit if irrelevant: `## Constraints`, `## Open Questions`, `Rationale:`. Never invent content to complete template.

```markdown
# <Subject>

WHAT: <responsibility or contract>
HOW: <material approach, invariant, or integration boundary>

## Scope
<intended responsibility and exclusions; one or two lines suffice>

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
<optional: durable integration boundaries/limits spanning requirements, durable facts no project code implements>

## Open Questions
<optional>
```

- `Sources:`: project-relative paths of version-controlled files, optionally symbol names. Never line numbers, globs, files excluded from version control. Name files implementing requirement; directory only when whole directory = implementation (e.g. one file per tool description). Not documentation links.
- Every `[X]` section: `Sources:` required.
- Durable fact no project code implements (external dependency, operating procedure, project-wide rule): not requirement. Record under `## Constraints`, without mark or `Sources:`.
- Non-obvious choice / significant compromise: short `Rationale:` beside requirement. Obvious requirements: none. Rationale must survive `[X]` rewrite.
- `"The user requested it"` not rationale. Record underlying functional need, operational constraint, quality requirement when known. Example: retaining delivery details after payment failure avoids making payment retry repeat unrelated data entry. Never invent motivation. Missing rationale affecting solution → ask user; otherwise omit.

## Linked Index (`specs/specs.md`)

- Navigable map in Obsidian + ordinary Markdown viewers.
- `# Specifications`, then shared progress legend once, then one `## <module>` per folder, alphabetical; entries sorted by filename. Every document once. Do not index index itself or working notes.
- Entry: progress mark + standard relative Markdown link (visible text = path relative to `specs/`) + one-sentence description + `Keywords:` line with exactly ten distinct relevant English keywords, comma-separated. Reuse established module vocabulary; no generic padding.
- Entry mark summarizes document: `[X]`, `[ ]`, `[P]` when all requirements share mark; otherwise `[~]`.

```markdown
## orders

- [~] [orders/checkout.md](orders/checkout.md) — Checkout requirements,
  payment flow, and recovery behavior.
  Keywords: orders, checkout, payments, delivery, totals, validation, recovery, retries, confirmation, cancellation
```

- Relative Markdown links between related documents too, including section anchors when helpful. No Obsidian-only wikilinks required.
- Documentation links under `specs/` stay inside `specs/`. Project `CLAUDE.md` links to `specs/specs.md`, not reverse.
- Rename/move/split/deletion: update affected inbound links, not just index entry.

## Update Procedure

1. Check scope vs specifications threshold. No qualifying content → stop. Explicit organization/maintenance request may apply remaining steps to existing documentation.
2. Locate module/document in index. Reuse existing organization; ask user about conflicts, do not create parallel organization.
3. Edit existing document or create new subject document. Lifecycle: add `[ ]`, rewrite delivered to `[X]`, record `[P]` + reason, delete canceled.
4. Update links + affected index entries/descriptions/keywords/marks in same task.
5. Update project `CLAUDE.md` only if change affects orientation (rules below).
6. Check edited documents: names, headings, appropriate content, duplicate facts, size, relative link destinations/anchors, index coverage, exactly ten keywords per affected entry, `Sources:` on every `[X]` naming existing version-controlled files (no line numbers/globs), marks supported by evidence.
7. Report: updated paths, checks performed, specific unresolved gaps. Do not claim complete map / successful checks when scope or evidence prevents it.

## Legacy Layout and Migration

- Project still using `specs/design/` + `specs/implemented/`: report it.
- Until migrated: edit legacy documents in place, following their layout. Do not create new-layout files alongside.
- Migration: explicit user request + agreed module/folder mapping required. One task: merge each subject design + implemented into one document, rewrite delivered requirements against code, delete canceled/superseded, update index + inbound links + project `CLAUDE.md` map together.

## Project CLAUDE.md: Quick Orientation

- Loaded every session → model with no history must grasp: project, main parts working together, applicable rules, where to look next.
- Create file if missing. Contract governs title, `Project Status` + `Versioning` lines, sections below; preserve other content (user notes, tool-generated sections) unchanged.
- Concise snapshot of current project. Not task handoff, specification digest, changelog, record of completed increments.
- Orientation sections (Overview, Operating Model, Source Authority, Project Map): ≤1,000 words total. Mandatory rules + other content excluded, preserved in full. Ceiling, not target. Condensed telegraphic wording, short bullets; omit introductions, repetition, secondary implementation details.
- Only what model with no prior context needs to understand project + locate next relevant source.
- Title: `# Project: <name>`. Directly under: `Project Status: development` or `Project Status: production`; change only as global CLAUDE.md status rule allows.
- Sections:
  - `## Mandatory Rules`: preserve existing rules verbatim unless user explicitly requests change. None recorded → state that; do not invent rules from implementation choices/task approvals.
  - `## Overview`: purpose + main functional capabilities.
  - `## Operating Model`: principal components, flows, integrations, durable operational constraints for initial orientation. Concrete details only when materially explaining how project works.
  - `## Source Authority`: current code establishes implemented behavior; `[X]` in `specs/` document it, other marks record intent; rationale in `specs/` + commit messages. Specs may lag source; undocumented behavior not necessarily absent. Flag conflicts, do not reconcile by assumption.
  - `## Project Map`: main project-relative paths + responsibilities, group related files where useful. Point to `specs/specs.md` as on-demand entry point; index not auto-loaded.
- Keep requirements/progress/contracts/limits in `specs/`; historical choices in commit messages. Do not copy into `CLAUDE.md`: per-increment narratives, task IDs, approval/acceptance logs, test commands, PASS reports, remediation rounds, exhaustive exclusions. Durable limitation may appear briefly when materially affecting project-wide orientation; verification history does not belong.
- After every `[X]` update: check snapshot vs delivered scope, update only affected descriptions/map entries. Already reflects scope → leave unchanged. Planned-only update: change only when functional orientation/operating model/map affected, without presenting planned as implemented. Replace superseded descriptions, do not append new increment summary. Preserve unrelated valid content + all unchanged rules.
- Existing `CLAUDE.md` already oversized history, or contains unique facts needing relocation: report problem, agree destinations with user before removing/moving facts. Never silently discard history or invent destinations.
- Before finishing: fresh reader must identify purpose, main capabilities, operating model, applicable rules, next documentation entry point, without reading implementation chronology. Orientation >1,000 words → remove secondary details/duplication, do not pack same info into denser sentences. Preserve mandatory rules in full.

## File Size

- Each file under `specs/`: ≤70,000 bytes (70 kB).
- Exceeded → split by meaning into coherent subject documents in same module folder. Boundaries not obvious → agree split with user. Update index + inbound links in same task.
