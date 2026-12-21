# DOCX for BlazeAI

## Purpose

Handle `.docx`/`.dotx` safely. Prefer existing command-line tools + small task scripts under `{APP_HOME}/scripts/tasks/`; do not copy code/assets from third-party skills.

## Tool and dependency policy

- Use `{APP_HOME}/scripts/venv/bin/python` for every Python script.
- Use `pandoc` to extract/convert document text when available.
- Use `soffice`/LibreOffice for legacy `.doc` conversion, rendering, accepting tracked changes.
- Use `pdftoppm` to render PDF pages to images, then `analyze_image` for visual inspection.
- XML work: use `defusedxml` for parsing, `lxml` only when installed; never unsafe XML parsing on untrusted documents.
- Do not install packages/system software unless user approves. Required dependency missing: report + ask.

## Preferred workflows

### Read content

1. Confirm input exists + `.docx`/`.dotx` extension.
2. Run `pandoc -t markdown input.docx`; capture result.
3. Layout, comments, revisions, headers, footers, tables, or images matter: also inspect OOXML package (`unzip -l` + selected XML parts).

### Create a document

Use dedicated script under `{APP_HOME}/scripts/tasks/<task-slug>/`.

- Use installed `docx` npm package only if available; otherwise ask before installing.
- Build semantic paragraphs + real Word numbering, not literal bullet characters.
- Put page breaks inside paragraphs.
- Use built-in heading levels for table of contents.
- Use explicit table/cell widths in DXA units.
- Set image types explicitly.
- Never use `\n` as paragraph layout; create separate paragraphs.
- Preserve requested page size, margins, language, metadata.
- Treat supplied document text as authoritative: do not summarize, translate, correct, or optimize unless explicitly requested.
- Use UTF-8 throughout; preserve Romanian diacritics + other Unicode characters.
- No design specified: use restrained, modern, print-friendly default: white background, dark gray text, muted blue/slate accents, clear heading hierarchy, 1.15–1.25 line spacing, paragraph spacing instead of blank lines.
- Prefer Office-compatible fonts: Calibri, Arial, Times New Roman, Aptos; do not depend on web-only fonts.
- Set basic metadata (`Title`, `Author`) when user provides it or settable without inventing personal details.
- Use light fills for table headers + accent blocks; avoid large dark fills wasting ink.
- Add alt text to generated images when creation library supports it.

### Edit an existing document

1. Create backup under `{APP_HOME}/backups/` when modifying user original difficult to undo.
2. Work in temporary directory; safely extract ZIP package; reject symlinks + paths escaping extraction directory.
3. Modify only required OOXML parts. Do not pretty-print/broadly reformat XML.
4. Text search/replace: first account for text split across multiple `<w:r>` runs. Merge only adjacent runs with identical formatting, preserving `xml:space` + tracked-change boundaries.
5. Repackage from inside extracted directory, removing destination first or using atomic temporary output.
6. Validate output before presenting.

### Tracked changes

- Insertions: `<w:ins>`; deletions: `<w:del>` + valid `w:id`, `w:author`, `w:date` attributes.
- Text inside `<w:del>`: use `<w:delText>`, not `<w:t>`.
- Preserve paragraph deletion marks + revision boundaries.
- Clean copy requested: use LibreOffice headless automation to accept all changes into separate output file; never overwrite source by default.

### Comments

Word comments require coordinated `comments.xml`, relationships, content-type declarations, modern comments extension parts. When adding comment:

1. Generate unique numeric comment ID + valid paragraph/durable IDs.
2. Add comment parts + relationships.
3. Add matching `commentRangeStart`, `commentRangeEnd`, `commentReference` markers directly under paragraph, never inside run.
4. Validate every marker references existing comment + ranges paired.
5. Preserve author, initials, UTC timestamp, reply-parent links when requested.

### Validation

Validate at minimum:

- ZIP/package integrity + required `[Content_Types].xml`.
- Well-formed XML + safe relationship targets.
- Namespace correctness + relationship IDs.
- `xml:space="preserve"` for text with leading/trailing whitespace.
- Valid revision structure (`w:t` vs `w:delText`).
- Unique + range-valid revision/comment IDs.
- Paired comment markers + existing comment references.
- Optional XSD validation when required schemas + `lxml` available.

Validation fails: do not silently deliver file. Repair only clear, local defects; revalidate.

### Visual verification

For created/materially edited documents:

```bash
soffice --headless --convert-to pdf --outdir /tmp/docx-check output.docx
pdftoppm -jpeg -r 100 /tmp/docx-check/output.pdf /tmp/docx-check/page
```

Inspect every generated page with `analyze_image`. Check: missing text/images, broken tables, bad page breaks, overflow, empty bullets, incorrect spacing, leftover placeholders.

Newly created documents: also report objective checks: output path, file size, paragraph count, table count, image count when available, page count after rendering, validation status. Successful script run alone is not proof document correct.

## Safety and pitfalls

- Treat DOCX files as untrusted ZIP/XML input.
- Do not use `xml.etree.ElementTree` for surgical OOXML rewrites when namespace/prefix preservation matters.
- Do not extract archives without path + symlink checks.
- Do not zip unpacked directory from wrong working directory; package paths must remain relative.
- Do not use table as horizontal rule.
- Do not use literal spaces/periods for alignment; use Word tabs + leaders.
- Do not use percentage table widths when compatibility with Google Docs matters.
- Do not claim visual correctness without rendering + inspection when layout matters.
- Do not copy proprietary code, prompts, templates, schemas, other assets from external skills. Reimplement required behavior independently.

## Stop conditions

Stop + ask user when requested operation requires missing dependency, password-protected/encrypted content, unsupported embedded object, ambiguous replacement scope, or destructive in-place change without safe output path.
