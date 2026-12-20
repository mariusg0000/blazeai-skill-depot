# send-read-email

Triggers: send — RO "trimite-mi un email", "trimite raportul pe mail", "anunță-mă pe email"; EN "send me an email", "send the report by email", "notify me by email". Read/search/verify — RO "citește emailul", "caută emailul", "verifică dacă a sosit emailul"; EN "read the email", "search my email", "check if the email arrived", "verify delivery".

## Setup

Runs only if this local installed copy has no `## Configured provider` section. If that section exists, skip Setup entirely and use Common workflow + the kept appendix.

- Ask provider: Gmail / Generic SMTP+IMAP / Local relay (msmtp/sendmail). For Generic, also ask SMTP host/port/TLS/auth, IMAP host/port/TLS/auth, `MAIL_FROM`, default recipient.
- After answer: rewrite LOCAL installed copy keeping only chosen appendix + this Setup note (+ add `## Configured provider: <provider>` section); delete/omit other appendixes from local copy; depot/template copy unchanged.
- Create `{SKILL_DIR}/scripts/send-mail.sh` implementing chosen appendix interface: `{SKILL_DIR}/scripts/send-mail.sh "<subject>" "<body>" [recipient] [attachment ...]`; `chmod +x`.
- Create empty env skeleton (variable names only, no values) mode 600 at `$HOME/.config/blazeai/mail/<provider>.env` (`mkdir -p $HOME/.config/blazeai/mail`; `install -m 600 /dev/null ...` or `touch` + `chmod 600`).
- User fills secrets themselves in that env file. Agent never reads, prints, echoes, or copies env contents (no daemon body, no frontmatter, no run logs); agent checks only set/unset (presence/emptiness, e.g. test `-n "${VAR:-}"` → echo only `set`/`unset`, never value). If required var unset, tell user to fill file themselves; never ask for file contents.
- Rerun Setup to switch provider: remove/rename `## Configured provider` section (or user asks to switch), ask provider again, rewrite local copy + create new provider env skeleton + replace `send-mail.sh`; old env file left untouched unless user says delete.

## Common workflow

### Send

- Call helper directly via shell tool, one command, no other setup: `{SKILL_DIR}/scripts/send-mail.sh "<subject>" "<body>" [recipient] [attachment ...]`. Prefer script; do not reimplement SMTP with curl yourself.
- Subject and body plain text, UTF-8; body may be multi-line in single quoted argument.
- Third argument optional: omitted or `""` → default recipient from env `MAIL_TO_DEFAULT` (Appendix own default); pass `""` as third argument to keep default recipient while adding attachments.
- Every further argument = absolute file path attachment (base64, `multipart/mixed`); MIME type detected with `file --mime-type`. Missing or unreadable attachment aborts with exit 1 before any send. Quote paths with spaces/special characters.
- Exit 0 plus line `send-mail: trimis catre ...` (provider script success wording) = provider accepted message (SMTP acceptance only, not inbox arrival). Any other output = error, quoted back to user verbatim; report error text, do not invent success.
- Env file sourced by script only; secrets rules in Setup apply always. Successful send proves acceptance only; confirm arrival via Read/search/verify below if user asks / delivery matters.

### Read / search / verify (IMAP, when provider supports it)

- Search by subject first: `curl -sS -K <cfg> --url "imaps://<imap-host>:<imap-port>/INBOX" -X 'UID SEARCH SUBJECT "<subject>"'` (host/port/TLS scheme from Configured provider appendix/env; Gmail: `imaps://imap.gmail.com:993/INBOX`). Build `<cfg>` as mode-600 temp file with credentials, delete it right after (see appendix).
- Reply `* SEARCH <uid>` → message in inbox. Use UID from `UID SEARCH`, never bare sequence number — `FETCH 1 ...` = oldest message, not yours. Always `UID FETCH <uid> ...`.
- Metadata only: ask `BODYSTRUCTURE`, `HEADER`, `RFC822.SIZE`. Never `BODY[TEXT]` or `RFC822` (returns every MIME part + attachment base64; INBOX can have tens of thousands messages, shell output capped ~150 kB).
- Always pipe through `rg`/`head` to keep output tiny, e.g. `... -X "UID FETCH $uid (BODYSTRUCTURE)" | rg -o 'filename[^)]*'`.
- Reading body content: only if user explicitly requests that specific message; still metadata-first, then targeted fetch, piped `rg`/`head`; never dump whole mailbox/body unfiltered.

## Appendix A: Gmail

Env skeleton `$HOME/.config/blazeai/mail/gmail.env` (mode 600, user-filled): `MAIL_FROM`, `MAIL_USER`, `MAIL_APP_PASSWORD`, `MAIL_TO_DEFAULT`. Gmail requires app password (16 characters), not account password; 2-Step Verification must be on. If script fails `MAIL_APP_PASSWORD nesetat` (unset), tell owner to fill file themselves; never print/ask contents.

- Send: SMTP port 465 implicit TLS (`smtps://smtp.gmail.com:465`); fallback port 587 STARTTLS if 465 fails with connection error. Default recipient = owner's own Gmail address, which is also sender (`MAIL_TO_DEFAULT` = `MAIL_FROM` unless user configured otherwise).
- Verify/read: IMAP `imap.gmail.com:993` implicit TLS: `curl -sS -K <cfg> --url "imaps://imap.gmail.com:993/INBOX" -X 'UID SEARCH SUBJECT "<subject>"'`; `<cfg>` = mode-600 temp file containing only `user = "<mail_user>:<app_password>"`, deleted right after.
- Pitfalls: sending to many recipients or rapid repeats hits Gmail rate limits — expect 550/421 error text, report verbatim. Non-ASCII subjects sent raw UTF-8 8bit; if client shows mangled text, switch subject to ASCII rather than adding MIME encoded-word handling; filenames sent raw UTF-8, prefer ASCII attachment names too. Large attachments read fully into temp file before upload; avoid multi-GB files.

## Appendix B: Generic SMTP/IMAP

Ask provider for: SMTP host, SMTP port, TLS mode (implicit TLS / STARTTLS / none), auth (user+password / none), auth user; IMAP host, IMAP port, TLS mode, auth user (same or separate); `MAIL_FROM`; default recipient.

Env skeleton `$HOME/.config/blazeai/mail/<provider>.env` (mode 600, user-filled, analogous to Gmail): `MAIL_FROM`, `MAIL_USER`, `MAIL_PASSWORD`, `MAIL_TO_DEFAULT`, `MAIL_SMTP_HOST`, `MAIL_SMTP_PORT`, `MAIL_SMTP_TLS` (`implicit`/`starttls`/`none`), `MAIL_IMAP_HOST`, `MAIL_IMAP_PORT`, `MAIL_IMAP_TLS` (`implicit`/`starttls`/`none`).

- Send interface identical: `{SKILL_DIR}/scripts/send-mail.sh "<subject>" "<body>" [recipient|""] [attachment ...]`; script sources env, picks `smtps://host:port` for implicit TLS / `smtp://host:port` + STARTTLS (`--ssl-reqd`) for `starttls` / plain `smtp://` for `none` (only if user explicitly chose none/local); ask user before `none` on network.
- Read/verify interface identical via IMAP: `imaps://$MAIL_IMAP_HOST:$MAIL_IMAP_PORT/INBOX` implicit, or `imap://...` + `--ssl-reqd` for STARTTLS; `UID SEARCH SUBJECT` then metadata-only `UID FETCH` per Common workflow; credentials only in mode-600 temp curl config deleted after.
- Pitfalls: wrong TLS/port pairing = connection error — re-check asked host/ports/TLS, do not silently downgrade TLS; non-ASCII subject/filenames raw UTF-8 (prefer ASCII); large attachments read fully into temp file, avoid multi-GB; server rate limits/blocklists → report error text verbatim (e.g. 550/421-class).

## Appendix C: Local relay

Use only if system already configured: `msmtp` or `sendmail` on PATH with system/user config set up by user/admin outside this skill. No stored network secret in this skill/env skeleton (no password vars; env file, if created, holds at most `MAIL_FROM`/`MAIL_TO_DEFAULT` non-secret defaults, mode 600).

- Send interface identical: `{SKILL_DIR}/scripts/send-mail.sh "<subject>" "<body>" [recipient|""] [attachment ...]` delegating to configured `msmtp`/`sendmail`; script must not read/print system relay credentials/config secrets; missing/unreadable attachment still aborts exit 1 before send; error output quoted verbatim.
- Reading: only if user configured mailbox/IMAP access themselves (separate IMAP credentials/host per Appendix B pattern, mode-600 temp cfg, deleted after); then Common workflow read/search/verify applies. If no mailbox/IMAP configured: state send-only explicitly to user, do not claim inbox verification, do not invent IMAP host/credentials.
