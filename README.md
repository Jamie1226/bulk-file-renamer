# bulk-file-renamer

Simple Python CLI script for renaming multiple files at once. No external dependencies.

## Usage

```bash
python renamer.py ./folder --prefix "2026_" --replace-spaces
```

### Options
- `--prefix` – text to add at the start of filenames
- `--suffix` – text to add before the file extension
- `--replace-spaces` – replace spaces with underscores
- `--lowercase` – convert filenames to lowercase
- `--regex` / `--replace` – regex find and replace
- `-r`, `--recursive` – include subdirectories
- `--dry-run` – preview changes without renaming anything
