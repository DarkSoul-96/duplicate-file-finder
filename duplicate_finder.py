#!/usr/bin/env python3
"""Find duplicate files by content hash. Read-only: never deletes anything.

Built with AI assistance under Mohamed's supervision and review.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from collections import defaultdict
from pathlib import Path


def file_hash(path: Path, chunk_size: int = 65536) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicates(root: Path, min_size: int = 1) -> list[dict]:
    """Return groups of files with identical content under *root*.

    Files are first grouped by size (cheap), then only same-size files are
    hashed, so large unique files are never read.
    """
    by_size: dict[int, list[Path]] = defaultdict(list)
    for dirpath, _dirnames, filenames in os.walk(root):
        for name in filenames:
            path = Path(dirpath) / name
            try:
                if path.is_symlink() or not path.is_file():
                    continue
                size = path.stat().st_size
            except OSError:
                continue
            if size >= min_size:
                by_size[size].append(path)

    groups: list[dict] = []
    for size, paths in sorted(by_size.items()):
        if len(paths) < 2:
            continue
        by_hash: dict[str, list[Path]] = defaultdict(list)
        for path in paths:
            try:
                by_hash[file_hash(path)].append(path)
            except OSError:
                continue
        for digest, dupes in sorted(by_hash.items()):
            if len(dupes) > 1:
                groups.append({
                    "sha256": digest,
                    "size_bytes": size,
                    "wasted_bytes": size * (len(dupes) - 1),
                    "files": [str(p) for p in sorted(dupes)],
                })
    groups.sort(key=lambda g: g["wasted_bytes"], reverse=True)
    return groups


def human_size(num: int) -> str:
    value = float(num)
    for unit in ("B", "KiB", "MiB", "GiB", "TiB"):
        if value < 1024 or unit == "TiB":
            return f"{value:.0f} {unit}" if unit == "B" else f"{value:.1f} {unit}"
        value /= 1024
    return f"{num} B"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Find duplicate files by content (read-only, deletes nothing)."
    )
    parser.add_argument("folder", nargs="?", default=".", help="Folder to scan (default: .)")
    parser.add_argument("--min-size", type=int, default=1,
                        help="Ignore files smaller than this many bytes (default: 1)")
    parser.add_argument("--json", action="store_true", help="Print results as JSON")
    args = parser.parse_args(argv)

    root = Path(args.folder).expanduser()
    if not root.is_dir():
        print(f"Error: not a folder: {root}", file=sys.stderr)
        return 2

    groups = find_duplicates(root, min_size=max(0, args.min_size))
    if args.json:
        print(json.dumps(groups, indent=2, ensure_ascii=False))
        return 0

    if not groups:
        print("No duplicate files found. 🎉")
        return 0
    total_wasted = sum(g["wasted_bytes"] for g in groups)
    for group in groups:
        print(f"\n{len(group['files'])} copies · {human_size(group['size_bytes'])} each · "
              f"wasted {human_size(group['wasted_bytes'])}")
        for name in group["files"]:
            print(f"  {name}")
    print(f"\n{len(groups)} duplicate group(s), {human_size(total_wasted)} could be reclaimed.")
    print("Nothing was deleted — review the list and remove copies yourself.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
