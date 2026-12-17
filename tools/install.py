#!/usr/bin/env python3
"""Install AgentOS into a target directory.

Copies AGENT.md, skills/, templates/, and docs/ from this repository into
the target. Existing files are skipped unless --force is given, so user
memory and customizations are never silently overwritten.

Usage: python tools/install.py --target ~/my-agent [--force]
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

PAYLOAD = ("AGENT.md", "skills", "templates", "docs")


def install(source_root: Path, target: Path, force: bool = False) -> dict[str, list[str]]:
    """Copy the payload into target. Returns {'copied': [...], 'skipped': [...]}."""
    copied: list[str] = []
    skipped: list[str] = []
    target.mkdir(parents=True, exist_ok=True)
    for item in PAYLOAD:
        src = source_root / item
        if not src.exists():
            skipped.append(f"{item} (missing in source)")
            continue
        dst = target / item
        if src.is_dir():
            for file in sorted(src.rglob("*")):
                if file.is_dir():
                    continue
                rel = file.relative_to(source_root)
                out = target / rel
                if out.exists() and not force:
                    skipped.append(str(rel))
                    continue
                out.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(file, out)
                copied.append(str(rel))
        else:
            if dst.exists() and not force:
                skipped.append(item)
                continue
            shutil.copy2(src, dst)
            copied.append(item)
    return {"copied": copied, "skipped": skipped}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install AgentOS into a target directory.")
    parser.add_argument("--target", required=True, help="Directory to install into")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = parser.parse_args(argv)
    source_root = Path(__file__).resolve().parent.parent
    target = Path(args.target).expanduser().resolve()
    result = install(source_root, target, force=args.force)
    print(f"Installed AgentOS into {target}")
    print(f"  copied:  {len(result['copied'])} files")
    print(f"  skipped: {len(result['skipped'])} existing files (use --force to overwrite)")
    print("\nNext: tell your agent to read AGENT.md, then fill in templates/MEMORY.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
