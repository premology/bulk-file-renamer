#!/usr/bin/env python3
"""
bulk-file-renamer — rename many files at once, safely.

Features:
  * --dry-run by default: it only PRINTS what would happen until you add --apply
  * Sequential numbering, find & replace, prefix/suffix, lowercase, spaces -> dashes
  * Never overwrites an existing file; collisions are reported and skipped

Examples:
    python rename.py ./photos --prefix "holiday-" --number
    python rename.py ./docs --replace "draft" "final" --apply
    python rename.py ./music --lower --spaces-dashes --apply

Python 3.8+, standard library only.
"""

import argparse
import sys
from pathlib import Path


def build_plan(folder, args):
    files = sorted(p for p in Path(folder).iterdir() if p.is_file())
    if args.ext:
        files = [p for p in files if p.suffix.lower() == args.ext.lower()]
    plan = []
    for i, path in enumerate(files, 1):
        stem = path.stem
        if args.replace_old is not None and args.replace_new is not None:
            stem = stem.replace(args.replace_old, args.replace_new)
        if args.spaces_dashes:
            stem = stem.replace(" ", "-").replace("_", "-")
        if args.lower:
            stem = stem.lower()
        if args.number:
            stem = f"{i:0{args.digits}d}-{stem}"
        if args.prefix:
            stem = args.prefix + stem
        if args.suffix:
            stem = stem + args.suffix
        new = path.with_name(stem + path.suffix.lower() if args.lower else stem + path.suffix)
        plan.append((path, new))
    return plan


def main():
    ap = argparse.ArgumentParser(description="Bulk rename files safely (dry-run by default).")
    ap.add_argument("folder", help="Folder containing the files")
    ap.add_argument("--prefix", default="", help="Text added before every file name")
    ap.add_argument("--suffix", default="", help="Text added after every file name (before extension)")
    ap.add_argument("--replace", nargs=2, metavar=("OLD", "NEW"), help="Replace text in file names")
    ap.add_argument("--number", action="store_true", help="Add sequential numbers: 001-name, 002-name, ...")
    ap.add_argument("--digits", type=int, default=3, help="Digits for numbering (default 3)")
    ap.add_argument("--lower", action="store_true", help="Lowercase names and extensions")
    ap.add_argument("--spaces-dashes", action="store_true", help="Replace spaces and underscores with dashes")
    ap.add_argument("--ext", default="", help="Only process files with this extension, e.g. .jpg")
    ap.add_argument("--apply", action="store_true", help="Actually rename (without this flag it's a dry run)")
    args = ap.parse_args()
    args.replace_old, args.replace_new = (args.replace if args.replace else (None, None))

    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"Not a folder: {folder}")
        return 1

    plan = build_plan(folder, args)
    if not plan:
        print("No matching files.")
        return 0

    changed = skipped = 0
    for old, new in plan:
        if old == new:
            continue
        if new.exists():
            print(f"SKIP (target exists): {old.name} -> {new.name}")
            skipped += 1
            continue
        print(f"{old.name}  ->  {new.name}")
        changed += 1
        if args.apply:
            old.rename(new)

    mode = "APPLIED" if args.apply else "DRY RUN — nothing was changed. Add --apply to do it for real."
    print(f"\n{changed} file(s) to rename, {skipped} skipped. {mode}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
