# Python EPUB Skill

## Reference Data

- `python.venv.path` = `{APP_HOME}/scripts/venv/`
- `python.venv.python` = `{APP_HOME}/scripts/venv/bin/python`
- Before use: test import: `{APP_HOME}/scripts/venv/bin/python -c "import ebooklib; from ebooklib import epub"`. Import fail (missing): report, ask before installing `ebooklib` into that venv only; never install into system Python.

## Workflow

- Always use project venv Python: `{APP_HOME}/scripts/venv/bin/python`.
- Default command pattern:

```
{APP_HOME}/scripts/venv/bin/python -c "import ebooklib; from ebooklib import epub; ..."
```

### Reading Metadata

- Use `epub.read_epub(path)`; then query metadata:
  - Title: `book.get_metadata('DC', 'title')`
  - Creator: `book.get_metadata('DC', 'creator')`

### Writing Metadata

- Modify `EPUB` object; save: `epub.write_epub(path, book)`.
- Full metadata editing (title, author, series, etc.): prefer task script under `{APP_HOME}/scripts/tasks/`.

## Remote File Handling

- NAS Calibre library path: not mounted locally.
- Before editing: transfer files to/from NAS via SSH or SCP.
