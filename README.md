# PyDevKit — Python Developer Toolkit

A small, beginner-friendly collection of everyday developer utilities,
written in pure Python using **only the standard library**. Nothing to
install beyond Python 3.9+.

## Features

| Tool | What it does |
| --- | --- |
| **Text analyzer** | Word/sentence/line counts, unique words, average word length, reading time, most common words |
| **JSON formatter & validator** | Pretty-print JSON with optional key sorting; validate with line/column error reporting |
| **Password generator** | Cryptographically secure passwords (via `secrets`) with guaranteed character categories |
| **File organizer** | Sort a folder's files into Images / Documents / Audio / Video / Code / … sub-folders, with dry-run and no-overwrite protection |
| **Duplicate file detector** | Find identical files by SHA-256 content hash (size pre-filter, recursive) |
| **Log analyzer** | Count log lines by level (DEBUG/INFO/WARNING/ERROR/CRITICAL), extract and rank errors |

Every tool is available both as a Python function and as a CLI command.

## Installation

```bash
git clone https://github.com/vasanthan7676-arch/pydevkit.git
cd pydevkit
pip install .
```

No runtime dependencies are required. To run the tests you only need
`pytest` (see `requirements.txt`).

## Usage

### Command line

```bash
# Text analysis
python -m pydevkit text "Hello world. Hello Python!"
python -m pydevkit text notes.txt --file

# JSON
python -m pydevkit json-format '{"b": 1, "a": 2}' --sort-keys
python -m pydevkit json-validate data.json --file

# Password (20 chars, no symbols)
python -m pydevkit password --length 20 --no-symbols

# Organize a folder (preview first with --dry-run)
python -m pydevkit organize ~/Downloads --dry-run
python -m pydevkit organize ~/Downloads

# Find duplicate files
python -m pydevkit duplicates ~/Documents

# Summarize a log file
python -m pydevkit logs app.log
```

If you installed the package with `pip install .`, the same commands are
available as `pydevkit <command> …`.

### As a library

```python
from pydevkit import (
    analyze_text,
    format_json,
    validate_json,
    generate_password,
    organize_files,
    find_duplicates,
    analyze_log,
)

print(analyze_text("Hello world. Hello Python!")["word_count"])  # 4
print(format_json('{"b": 1, "a": 2}', sort_keys=True))
print(validate_json("{]")["valid"])          # False
print(generate_password(20))                  # e.g. 'xK9!mQ2#...'
print(organize_files("~/Downloads", dry_run=True))
print(find_duplicates("~/Documents"))
print(analyze_log("app.log")["level_counts"])
```

## Running the tests

```bash
pip install pytest
python -m pytest
```

Tests also run automatically on every push and pull request via
GitHub Actions (Python 3.9–3.12).

## Project structure

```
pydevkit/
├── src/pydevkit/        # library code (one module per tool)
│   ├── text_analyzer.py
│   ├── json_tools.py
│   ├── passwords.py
│   ├── file_organizer.py
│   ├── duplicates.py
│   ├── log_analyzer.py
│   └── cli.py
├── tests/               # pytest test suite
├── .github/             # CI workflow, issue & PR templates
├── pyproject.toml
├── requirements.txt
├── CONTRIBUTING.md
└── LICENSE
```

## Contributing

Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
Good first contributions: a new file category, a new log format, or
extra tests.

## License

[MIT](LICENSE)
