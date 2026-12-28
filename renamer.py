import argparse
import re
import sys
from pathlib import Path


def bulk_rename(
    directory,
    prefix="",
    suffix="",
    replace_spaces=False,
    lowercase=False,
    regex="",
    replace="",
    recursive=False,
    dry_run=False,
):
    root = Path(directory)
    if not root.is_dir():
        print(f"Directory not found: {directory}", file=sys.stderr)
        return 0

    files = root.rglob("*") if recursive else root.iterdir()
    count = 0

    for path in sorted(files):
        if not path.is_file():
            continue

        stem = path.stem
        ext = path.suffix

        if regex:
            stem = re.sub(regex, replace, stem)
        if replace_spaces:
            stem = stem.replace(" ", "_")
        if lowercase:
            stem = stem.lower()
            ext = ext.lower()

        new_path = path.with_name(f"{prefix}{stem}{suffix}{ext}")
        if new_path == path:
            continue

        if new_path.exists():
            print(f"skip: {new_path.name} already exists")
            continue

        if dry_run:
            print(f"{path.name} -> {new_path.name}")
        else:
            path.rename(new_path)
            print(f"{path.name} -> {new_path.name}")
            count += 1

    return count


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("directory")
    p.add_argument("--prefix", default="")
    p.add_argument("--suffix", default="")
    p.add_argument("--replace-spaces", action="store_true")
    p.add_argument("--lowercase", action="store_true")
    p.add_argument("--regex", default="")
    p.add_argument("--replace", default="")
    p.add_argument("-r", "--recursive", action="store_true")
    p.add_argument("--dry-run", action="store_true")

    args = p.parse_args()
    bulk_rename(
        args.directory,
        prefix=args.prefix,
        suffix=args.suffix,
        replace_spaces=args.replace_spaces,
        lowercase=args.lowercase,
        regex=args.regex,
        replace=args.replace,
        recursive=args.recursive,
        dry_run=args.dry_run,
    )
