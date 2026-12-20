# Specifications

- Principle: one living specification per subject. Record requirement as planned before implementation; rewrite to match reality once delivered. Not every task/code change.
- Facts only: established conversation/implementation/reported verification. Read source only confirm specific fact documented; never review project/enrich documentation beyond task.

## Scope

- Threshold: structural/architectural change. Apply to planned + delivered alike.
- Record only: high-level component responsibilities, integration boundaries, principal flows, public contracts, durable constraints/limits.
- Exclude: fine implementation details, ignore-pattern lists, routine maintenance, mechanical edits, fixes restoring existing contract, file inventories, test commands, task histories.
- Only excluded material → no specification update. Never create documents satisfy workflow stage.
- Prefer relevant existing document. New document: distinct subject required, not merely new task.
- Explicit documentation request: apply skill directly, without prerequisite coding stages. Does not waive content boundary/authorize documentation cleanup beyond request.
- Essential info missing or conflict existing documentation/code: ask user about specific gap/contradiction. Never invent behavior/rationale/paths.

## Lifecycle and Marks

Each requirement = one section; mark = intent vs reality.

- `[ ]` planned: record once details settled user, before implementation. Proposed behavior as proposed, never existing.
- `[~]` partial: delivered part described real; remaining part listed explicitly planned. Separable parts: prefer split `[X]` + `[ ]`.
- `[X]` implemented: delivered + verified (all tests/checks — build, lint, type checks — pass). `→[X]` = rewrite, not tick: revise vs code (actual behavior/contracts/limits), drop acceptance criteria, add source references.
- `[P]` postponed: deliberately deferred; one-line reason.
- Canceled: delete section entirely, with index entry + inbound links. No canceled/superseded content `specs/`; history = version control + commit messages.
- Only `[X]` + delivered part of `[~]` describe current behavior; all else = intent.
- Never mark completion during checks/between remediation rounds. Never infer verification/test results/acceptance.
- Implementation authorization from user request; not recorded specs.
- Code changes delivered behavior → update affected `[X]` same task.
- Code vs `[X]` conflict: flag; never silently reconcile.

## Documentation Structure

- Project-root `CLAUDE.md`: compact mandatory rules, project overview, operating model, source authority, project map (quick-orientation contract below). Not incremental delivery log.
- `specs/specs.md`: on-demand linked index all specification documents (format below).
- `specs/<module>/<subject>.md`: every module = folder, even single subject (`specs/<module>/<module>.md`). One folder level only.
- Working notes/Git artifacts: not specifications.

## Module Organization and Naming

- Same functional map + naming style all projects.
- Folder/file names: lowercase kebab-case.
- Modules: functional areas. Subjects: durable responsibilities/capabilities. Not tasks/delivery dates. Folder carries module → filename not repeat it.
- Cross-module subject: one primary home; link other affected documents.
- Update existing relevant document before creating another.
- Split subject only coherent distinct topic; not per feature/paragraph.
- No empty overview files. Split by meaning before size ceiling forces arbitrary division.

## Document Style and Content

- Predictable English headings, concise factual Markdown, no mandatory filler. Each fact: one primary home; link related material.
- Required every document: `## Scope`, `## Requirements`. Optional omit if irrelevant: `## Constraints`, `## Open Questions`, `Rationale:`. Never invent content complete template.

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

- `Sources:`: project-relative paths version-controlled files, optionally symbol names. Never line numbers/globs/files excluded version control. Name files implementing requirement; directory only whole directory = implementation (e.g. one file per tool description). Not documentation links.
- Every `[X]` section: `Sources:` required.
- Durable fact no project code implements (external dependency, operating procedure, project-wide rule): not requirement. Record `## Constraints`, without mark/`Sources:`.
- Non-obvious choice/significant compromise: short `Rationale:` beside requirement. Obvious requirements: none. Rationale must survive `[X]` rewrite.
- `"The user requested it"` not rationale. Record underlying functional need, operational constraint, quality requirement when known. Example: retaining delivery details after payment failure avoids payment retry repeating unrelated data entry. Never invent motivation. Missing rationale affecting solution → ask user; otherwise omit.

## Linked Index (`specs/specs.md`)

- Navigable Obsidian + ordinary Markdown viewers.
- `# Specifications`, then shared progress legend once, then one `## <module>` per folder, alphabetical; entries sorted filename. Every document once. Never index index itself/working notes.
- Entry: progress mark + standard relative Markdown link (visible text = path relative `specs/`) + one-sentence description + `Keywords:` line exactly ten distinct relevant English keywords, comma-separated. Reuse established module vocabulary; no generic padding.
- Entry mark summarizes document: `[X]`/`[ ]`/`[P]` all requirements share mark; otherwise `[~]`.

```markdown
## orders

- [~] [orders/checkout.md](orders/checkout.md) — Checkout requirements,
  payment flow, and recovery behavior.
  Keywords: orders, checkout, payments, delivery, totals, validation, recovery, retries, confirmation, cancellation
```

- Relative Markdown links between related documents too, including section anchors helpful. No Obsidian-only wikilinks required.
- Documentation links under `specs/` stay inside `specs/`. Project `CLAUDE.md` links `specs/specs.md`, not reverse.
- Rename/move/split/deletion: update affected inbound links, not just index entry.

## Update Procedure

1. Check scope vs specifications threshold. No qualifying content → stop. Explicit organization/maintenance request may apply remaining steps existing documentation.
2. Locate module/document index. Reuse existing organization; ask user conflicts; never create parallel organization.
3. Edit existing/create new subject document. Lifecycle: add `[ ]`, rewrite delivered `[X]`, record `[P]` + reason, delete canceled.
4. Update links + affected index entries/descriptions/keywords/marks same task.
5. Update project `CLAUDE.md` only change affects orientation (rules below).
6. Check edited documents: names, headings, appropriate content, duplicate facts, size, relative link destinations/anchors, index coverage, exactly ten keywords affected entry, `Sources:` every `[X]` naming existing version-controlled files (no line numbers/globs), marks supported by evidence.
7. Report updated paths, checks performed, specific unresolved gaps. Never claim complete map/successful checks scope/evidence prevents.

## Legacy Layout and Migration

- Project still using `specs/design/` + `specs/implemented/`: report it.
- Until migrated: edit legacy documents in place, following layout. Never create new-layout files alongside.
- Migration requires explicit user request + agreed module/folder mapping. One task: merge each subject design + implemented one document, rewrite delivered requirements vs code, delete canceled/superseded, update index + inbound links + project `CLAUDE.md` map together.

## Project CLAUDE.md: Quick Orientation

- Loaded every session → model no history must grasp: project, main parts working together, applicable rules, where look next.
- Create file if missing. Contract governs title, `Project Status` + `Versioning` lines, sections below; preserve other content (user notes, tool-generated sections) unchanged.
- Concise snapshot current project. Not task handoff/specification digest/changelog/record completed increments.
- Orientation sections (Overview, Operating Model, Source Authority, Project Map): ≤1,000 words total. Mandatory rules + other content excluded, preserved full. Ceiling not target. Condensed telegraphic wording, short bullets; omit introductions/repetition/secondary implementation details.
- Only what model no prior context needs understand project + locate next relevant source.
- Title: `# Project: <name>`. Directly under: `Project Status: development` or `Project Status: production`; change only global CLAUDE.md status rule allows.
- Sections:
  - `## Mandatory Rules`: preserve existing rules verbatim unless user explicitly requests change. None recorded → state that; never invent rules implementation choices/task approvals.
  - `## Overview`: purpose + main functional capabilities.
  - `## Operating Model`: principal components/flows/integrations/durable operational constraints initial orientation. Concrete details only materially explain project operation.
  - `## Source Authority`: current code establishes implemented behavior; `[X]` `specs/` document it, other marks record intent; rationale `specs/` + commit messages. Specs may lag source; undocumented behavior not necessarily absent. Flag conflicts; never reconcile assumption.
  - `## Project Map`: main project-relative paths + responsibilities; group related files useful. Point `specs/specs.md` on-demand entry point; index not auto-loaded.
- Keep requirements/progress/contracts/limits `specs/`; historical choices commit messages. Never copy `CLAUDE.md`: per-increment narratives, task IDs, approval/acceptance logs, test commands, PASS reports, remediation rounds, exhaustive exclusions. Durable limitation may appear briefly materially affecting project-wide orientation; verification history never belongs.
- After every `[X]` update: check snapshot vs delivered scope; update only affected descriptions/map entries. Already reflects scope → leave unchanged. Planned-only update: change only functional orientation/operating model/map affected, never present planned as implemented. Replace superseded descriptions; never append new increment summary. Preserve unrelated valid content + unchanged rules.
- Existing `CLAUDE.md` already oversized history or unique facts needing relocation: report problem; agree destinations user before removing/moving facts. Never silently discard history/invent destinations.
- Before finishing: fresh reader identify purpose, main capabilities, operating model, applicable rules, next documentation entry point, without implementation chronology. Orientation >1,000 words → remove secondary details/duplication; never pack same info denser sentences. Preserve mandatory rules full.

## File Size

- Each file under `specs/`: ≤70,000 bytes (70 kB).
- Exceeded → split by meaning coherent subject documents same module folder. Boundaries not obvious → agree split user. Update index + inbound links same task.
