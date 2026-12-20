# DOCX for BlazeAI

## Purpose

Handle `.docx` and `.dotx` files safely. Prefer existing command-line tools and small task scripts under `{APP_HOME}/scripts/tasks/`; do not copy code or assets from third-party skills.

## Tool and dependency policy

- Use `{APP_HOME}/scripts/venv/bin/python` for every Python script.
- Use `pandoc` to extract or convert document text when available.
- Use `soffice`/LibreOffice for legacy `.doc` conversion, rendering, and accepting tracked changes.
- Use `pdftoppm` to render PDF pages to images, then `analyze_image` for visual inspection.
- For XML work, use `defusedxml` for parsing and `lxml` only when installed; never use unsafe XML parsing on untrusted documents.
- Do not install packages or system software unless the user approves it. If a required dependency is missing, report it and ask.

## Preferred workflows

### Read content

1. Confirm the input exists and has a `.docx` or `.dotx` extension.
2. Run `pandoc -t markdown input.docx` and capture the result.
3. If layout, comments, revisions, headers, footers, tables, or images matter, inspect the OOXML package as well (`unzip -l` and selected XML parts).

### Create a document

Use a dedicated script under `{APP_HOME}/scripts/tasks/<task-slug>/`.

- Use the installed `docx` npm package only if available; otherwise ask before installing it.
- Build semantic paragraphs and real Word numbering, not literal bullet characters.
- Put page breaks inside paragraphs.
- Use built-in heading levels for a table of contents.
- Use explicit table and cell widths in DXA units.
- Set image types explicitly.
- Never use `\n` as paragraph layout; create separate paragraphs.
- Preserve the requested page size, margins, language, and metadata.
- Treat supplied document text as authoritative: do not summarize, translate, correct, or optimize it unless explicitly requested.
- Use UTF-8 throughout and preserve Romanian diacritics and other Unicode characters.
- If no design is specified, use a restrained, modern, print-friendly default: white background, dark gray text, muted blue/slate accents, clear heading hierarchy, 1.15–1.25 line spacing, and paragraph spacing instead of blank lines.
- Prefer Office-compatible fonts such as Calibri, Arial, Times New Roman, or Aptos; do not depend on web-only fonts.
- Set basic metadata (`Title`, `Author`) when the user provides it or when it can be set without inventing personal details.
- Use light fills for table headers and accent blocks; avoid large dark fills that waste ink.
- Add alt text to generated images when the creation library supports it.

### Edit an existing document

1. Create a backup under `{APP_HOME}/backups/` when modifying the user's original is difficult to undo.
2. Work in a temporary directory and safely extract the ZIP package; reject symlinks and paths escaping the extraction directory.
3. Modify only the required OOXML parts. Do not pretty-print or broadly reformat XML.
4. For text search/replace, first account for text split across multiple `<w:r>` runs. Merge only adjacent runs with identical formatting, preserving `xml:space` and tracked-change boundaries.
5. Repackage from inside the extracted directory, removing the destination first or using an atomic temporary output.
6. Validate the output before presenting it.

### Tracked changes

- Represent insertions with `<w:ins>` and deletions with `<w:del>` plus valid `w:id`, `w:author`, and `w:date` attributes.
- Text inside `<w:del>` uses `<w:delText>`, not `<w:t>`.
- Preserve paragraph deletion marks and revision boundaries.
- When a clean copy is requested, use LibreOffice headless automation to accept all changes into a separate output file; never overwrite the source by default.

### Comments

Word comments require coordinated `comments.xml`, relationships, content-type declarations, and the modern comments extension parts. When adding a comment:

1. Generate a unique numeric comment ID and valid paragraph/durable IDs.
2. Add the comment parts and relationships.
3. Add matching `commentRangeStart`, `commentRangeEnd`, and `commentReference` markers directly under the paragraph, never inside a run.
4. Validate that every marker references an existing comment and that ranges are paired.
5. Preserve author, initials, UTC timestamp, and reply-parent links when requested.

### Validation

Validate at minimum:

- ZIP/package integrity and required `[Content_Types].xml`.
- Well-formed XML and safe relationship targets.
- Namespace correctness and relationship IDs.
- `xml:space="preserve"` for text with leading/trailing whitespace.
- Valid revision structure (`w:t` versus `w:delText`).
- Unique and range-valid revision/comment IDs.
- Paired comment markers and existing comment references.
- Optional XSD validation when the required schemas and `lxml` are available.

If validation fails, do not silently deliver the file. Repair only clear, local defects and revalidate.

### Visual verification

For created or materially edited documents:

```bash
soffice --headless --convert-to pdf --outdir /tmp/docx-check output.docx
pdftoppm -jpeg -r 100 /tmp/docx-check/output.pdf /tmp/docx-check/page
```

Inspect every generated page with `analyze_image`. Check for missing text/images, broken tables, bad page breaks, overflow, empty bullets, incorrect spacing, and leftover placeholders.

For newly created documents, also report objective checks: output path, file size, paragraph count, table count, image count when available, page count after rendering, and validation status. A successful script run alone is not proof that the document is correct.

## Safety and pitfalls

- Treat DOCX files as untrusted ZIP/XML input.
- Do not use `xml.etree.ElementTree` for surgical OOXML rewrites when namespace/prefix preservation matters.
- Do not extract archives without path and symlink checks.
- Do not zip an unpacked directory from the wrong working directory; package paths must remain relative.
- Do not use a table as a horizontal rule.
- Do not use literal spaces or periods for alignment; use Word tabs and leaders.
- Do not use percentage table widths when compatibility with Google Docs matters.
- Do not claim visual correctness without rendering and inspection when layout matters.
- Do not copy proprietary code, prompts, templates, schemas, or other assets from external skills. Reimplement required behavior independently.

## Stop conditions

Stop and ask the user when the requested operation requires a missing dependency, password-protected/encrypted content, unsupported embedded object, ambiguous replacement scope, or a destructive in-place change without a safe output path.
