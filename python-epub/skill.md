# Python EPUB Skill

## Reference Data

- `python.venv.path` = `{APP_HOME}/scripts/venv/`
- `python.venv.python` = `{APP_HOME}/scripts/venv/bin/python`
- Before use, test import: `{APP_HOME}/scripts/venv/bin/python -c "import ebooklib; from ebooklib import epub"`. If import fails (missing), report and ask before installing `ebooklib` into that venv only; never install into system Python.

## Workflow

Always use the project venv Python interpreter: `{APP_HOME}/scripts/venv/bin/python`.

Default command pattern:

```
{APP_HOME}/scripts/venv/bin/python -c "import ebooklib; from ebooklib import epub; ..."
```

### Reading Metadata

Use `epub.read_epub(path)` then query metadata:

- Title: `book.get_metadata('DC', 'title')`
- Creator: `book.get_metadata('DC', 'creator')`

### Writing Metadata

Modify the `EPUB` object and save with `epub.write_epub(path, book)`.

For full metadata editing (title, author, series, etc.), prefer writing a task script under `{APP_HOME}/scripts/tasks/`.

## Remote File Handling

The NAS Calibre library path is not mounted locally. Transfer files to/from the NAS using SSH or SCP before editing.
