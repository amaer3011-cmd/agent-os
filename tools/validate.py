#!/usr/bin/env python3
"""Validate AgentOS skill structure.

Checks every skills/*/SKILL.md for:
  - YAML frontmatter with `name` and `description`
  - `name` matching its folder name
  - required sections: ## When to use, ## Workflow, ## Checklist
  - at least one checklist item

Usage: python tools/validate.py [repo_root]
Exit code 0 when valid, 1 when any error is found.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = ("## When to use", "## Workflow", "## Checklist")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Return frontmatter key/value pairs, or None if absent/malformed."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        match = re.match(r"^([A-Za-z_-]+):\s*(.+)$", line.strip())
        if match:
            fields[match.group(1)] = match.group(2).strip()
    return fields


def validate_skill(skill_file: Path) -> list[str]:
    """Return a list of error strings for one SKILL.md (empty means valid)."""
    errors: list[str] = []
    text = skill_file.read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(text)
    if frontmatter is None:
        return ["missing or malformed frontmatter"]
    for key in ("name", "description"):
        if not frontmatter.get(key):
            errors.append(f"frontmatter missing '{key}'")
    folder = skill_file.parent.name
    if frontmatter.get("name") and frontmatter["name"] != folder:
        errors.append(f"name '{frontmatter['name']}' does not match folder '{folder}'")
    for section in REQUIRED_SECTIONS:
        if section not in text:
            errors.append(f"missing required section '{section}'")
    if "- [ ]" not in text:
        errors.append("checklist has no '- [ ]' items")
    return errors


def validate_repo(root: Path) -> dict[str, list[str]]:
    """Validate all skills under root/skills; returns {skill: errors}."""
    skills_dir = root / "skills"
    results: dict[str, list[str]] = {}
    if not skills_dir.is_dir():
        return {"<repo>": [f"skills directory not found: {skills_dir}"]}
    for skill_file in sorted(skills_dir.glob("*/SKILL.md")):
        results[skill_file.parent.name] = validate_skill(skill_file)
    if not results:
        results["<repo>"] = ["no skills found"]
    return results


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    root = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent
    results = validate_repo(root)
    failed = 0
    for skill, errors in results.items():
        if errors:
            failed += 1
            print(f"FAIL {skill}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"OK   {skill}")
    total = len(results)
    print(f"\n{total - failed}/{total} skills valid")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
