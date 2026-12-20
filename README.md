# BlazeAI Skill Depot

Curated, sanitized, portable skills for BlazeAI agents. Not loaded at runtime; install copies a skill folder locally.

## Install

Ask user target scope at each install; no default. Copy `<name>/` (`skill.md` + optional `scripts/`) to:

- Global: `{APP_HOME}/skills/<name>/`
- Project: `{PROJECT_STORAGE_DIR}/skills/<name>/`

`{APP_HOME}`: BlazeAI app home. `{PROJECT_STORAGE_DIR}`: project storage dir. `{WORK_DIR}`: current project working dir. `{SKILL_DIR}`: installed skill folder containing `skill.md`.

## Skills

- `specs-crud` — project specifications under `specs/`
- `write-edit-code-design` — code writing/editing, design, review
- `todo-memory` — project TODO/PLAN/IDEA files in `{WORK_DIR}/todos/`
- `document-crop-deskew-transcribe` — extract documents from scans, crop/deskew, one PDF plus markdown transcription each
- `docx` — read/edit/validate `.docx` safely, scripts included
- `python-epub` — create/read EPUB with Python
- `music-play-download` — play/download from configured music library/playlists
- `send-read-email` — generic send/read email: Gmail, generic SMTP/IMAP, or local relay; first-use setup personalizes local copy, secrets stay in separate user-filled env file

## Inclusion criteria

- Generic and reusable
- No personal data, secrets, machine-specific paths/IPs/accounts
- Compressed, telegraphic text
- Blaze placeholders/tools only
- Scripts portable: paths relative to skill/install, user config via env/ask

## License

MIT, see [LICENSE](LICENSE).
