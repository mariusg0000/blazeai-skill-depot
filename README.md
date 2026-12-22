# BlazeAI Skill Depot

Curated, sanitized, portable skills and workers for [BlazeAI](https://github.com/mariusg0000/blazeai) agents. Not loaded at runtime; install copies the item locally. Domains are organization only — installation flattens them.

All skills and workers in this depot are in English.

## Layout

- Skills: `skills/<Domain>/<name>/skill.md` (+ optional `<name>/scripts/`)
- Workers: `workers/<Domain>/<Name>.md`
- [catalog.md](catalog.md): `## Skills` and `## Workers` sections, each grouped by `### <Domain>/` subsections; one entry line per item: `name | description | keywords`. Search that file by terms before installing or creating a skill or worker.
- Invariant: per section, catalog names == skill folders / worker files. Names are unique within a section across all domains.

## Install

Ask user target scope at each install; no default.

- Skill: copy `skills/<Domain>/<name>/` to global `{APP_HOME}/skills/<name>/` or project `{PROJECT_STORAGE_DIR}/skills/<name>/`.
- Worker: copy `workers/<Domain>/<Name>.md` to `{APP_HOME}/workers/<Name>.md`.

`{APP_HOME}`: BlazeAI app home. `{PROJECT_STORAGE_DIR}`: project storage dir. `{WORK_DIR}`: current project working dir. `{SKILL_DIR}`: installed skill folder containing `skill.md`.

## Dependencies

- Skill: a skill that references another skill lists each one under `## Related skills — load before use`, right after the title — one bullet per skill, exact name only. Heading `## Related skills — load when a step names it` when only some steps need them; same install check. Binaries, MCP servers, packages and own `scripts/` are implicit prerequisites, never listed; a skill with no other-skill references has no such section. After installing a skill, check that list: a missing skill is installed from this depot at the same scope (confirm with the user first) before use. If installation is declined or unavailable, state which part of the skill is degraded. Likewise, a skill that delegates to a named worker lists it under `## Related workers — check if exists` (after Related skills when both present); after installing such a skill, check `{APP_HOME}/workers/<Name>.md` exists: a missing worker is installed from this depot (confirm with the user first) before delegating to it; declined or unavailable → state the degradation (`Generalist` or direct execution).
- Worker: check the frontmatter (`skills` / `required_skills`) before use; named skills must be installed, missing ones installed at the same scope (confirm with the user first). A worker and its paired required skill are published together and synced deliberately — no silent drift between the local and depot copies.

## Workers

- Filename = worker ID (`<Name>.md`); the file is launched by that exact name.
- Never `Generalist.md`: `Generalist` is the builtin worker, a reserved name with no definition file permitted.
- No personal `model`/`effort` pinned in depot frontmatter — those are per-machine choices.

## Catalog maintenance

Entry format, one line per item: `name | description | keywords`.

- `name` = skill folder name, or worker file basename without `.md`.
- No `|` inside description/keywords — entry lines are parsed by `|`; headings contain no `|`.
- Keywords: comma-separated, no spaces; typically 6-12 search terms.
- Keywords are the search index, not description filler: user wording, exact tool/format/extension terms, common abbreviations. No generic terms matching many items, duplicates, or useless plurals.
- Add item: folder/file + catalog line together.
- Modify item: if scope, description, or search terms change, update the line in the same change; body-only fix need not touch the line.
- Remove item: delete folder/file + line together.
- Verify before commit/push: per section, catalog names == folders/files, one line per item, no duplicates.

## Inclusion criteria

- Generic and reusable
- No personal data, secrets, machine-specific paths/IPs/accounts
- Compressed, telegraphic text
- Blaze placeholders/tools only
- Scripts portable: paths relative to skill/install, user config via env/ask
- Workers: sanitized frontmatter only (no personal model/effort), rules in body

## License

MIT, see [LICENSE](LICENSE).
