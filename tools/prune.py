#!/usr/bin/env python3
"""Preview or delete old run transcripts, run logs/folders and interaction logs.

Preview is the default; nothing is deleted without --apply. Saved chats are
left alone unless --include-chats is given.

    uv run tools/prune.py                    # what would go (90 days)
    uv run tools/prune.py --older-than 30 --apply
"""

from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path
from typing import List, Optional, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.engine.config import get_config


def old_files(root: Path, cutoff: float) -> List[Path]:
    """Regular files under root last modified before cutoff (symlinks skipped)."""
    if not root.is_dir() or root.is_symlink():
        return []
    found = []
    for dirpath, _dirnames, filenames in os.walk(root):
        for name in filenames:
            path = Path(dirpath) / name
            if not path.is_symlink() and path.stat().st_mtime < cutoff:
                found.append(path)
    return found


def remove_empty_dirs(root: Path) -> None:
    """Drop folders emptied by pruning, never root itself."""
    for dirpath, _dirnames, _filenames in os.walk(root, topdown=False):
        path = Path(dirpath)
        if path != root and not path.is_symlink() and not any(path.iterdir()):
            path.rmdir()


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--older-than", type=int, default=90, metavar="DAYS", help="Age cutoff in days (default 90)")
    parser.add_argument("--include-chats", action="store_true", help="Also prune saved chats (sessions/)")
    parser.add_argument("--apply", action="store_true", help="Delete; without it only a preview is printed")
    args = parser.parse_args(argv)
    if args.older_than < 1:
        parser.error("--older-than must be at least 1 day")

    config = get_config()
    roots = {
        "run transcripts": config.run_session_dir,
        "runs": config.runs_dir,
        "logs": config.log_dir,
    }
    if args.include_chats:
        roots["chats"] = config.session_dir

    cutoff = time.time() - args.older_than * 86400
    total = 0
    for label, root in roots.items():
        root = Path(root).expanduser()
        files = old_files(root, cutoff)
        size_mb = sum(path.stat().st_size for path in files) / 1_000_000
        print(f"{label}: {len(files)} files, {size_mb:.1f} MB older than {args.older_than} days ({root})")
        if args.apply and files:
            for path in files:
                path.unlink(missing_ok=True)
            remove_empty_dirs(root)
        total += len(files)

    print(f"Deleted {total} files." if args.apply else "Preview only. Add --apply to delete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
