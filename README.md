# BlazeAI Skill Depot

Curated, sanitized, portable skills for [BlazeAI](https://github.com/mariusg0000/blazeai) agents. Not loaded at runtime; install copies a skill folder locally.

All skills in this depot are in English.

## Install

Ask user target scope at each install; no default. Copy `<name>/` (`skill.md` + optional `scripts/`) to:

- Global: `{APP_HOME}/skills/<name>/`
- Project: `{PROJECT_STORAGE_DIR}/skills/<name>/`

`{APP_HOME}`: BlazeAI app home. `{PROJECT_STORAGE_DIR}`: project storage dir. `{WORK_DIR}`: current project working dir. `{SKILL_DIR}`: installed skill folder containing `skill.md`.

## Skills

See [catalog.md](catalog.md) — one line per skill: name, description, keywords. Search that file by terms before installing or creating a skill.

## Dependency

A skill that needs another skill, an external helper (CLI tool), or an MCP server not bundled in its own `scripts/` lists each one under `## Dependency`, right after its Trigger section — one bullet per dependency: exact name first, then its role in the skill. Skills whose only needs are bundled in their own `scripts/` have no such section.

After installing a skill, check its `## Dependency` list: a missing skill is installed from this depot at the same scope (confirm with the user first); a missing helper or MCP server is offered for setup/install before use. If setup is declined or unavailable, state which part of the skill is degraded.

## Catalog maintenance

Format, one line per skill: `name | description | keywords`.

- `name` = folder name; skill at `<name>/skill.md` (+ optional `<name>/scripts/`).
- No `|` inside description/keywords — entry lines are parsed by `|`; header lines in `catalog.md` also contain no `|`.
- Keywords: comma-separated, no spaces; typically 6-12 search terms.
- Keywords are the search index, not description filler: user wording, exact tool/format/extension terms, common abbreviations. No generic terms matching many skills, duplicates, or useless plurals.
- Add skill: folder + catalog line together.
- Modify skill: if scope, description, or search terms change, update the line in the same change; body-only fix need not touch the line.
- Remove skill: delete folder + line together.
- Verify before commit/push: catalog names == folders with `skill.md`, one line per skill, no duplicates.

## Inclusion criteria

- Generic and reusable
- No personal data, secrets, machine-specific paths/IPs/accounts
- Compressed, telegraphic text
- Blaze placeholders/tools only
- Scripts portable: paths relative to skill/install, user config via env/ask

## License

MIT, see [LICENSE](LICENSE).
