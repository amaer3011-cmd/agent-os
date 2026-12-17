"""Tests for tools/validate.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from validate import parse_frontmatter, validate_repo, validate_skill

VALID_SKILL = """---
name: demo
description: A demo skill used in tests.
---

# Demo

## When to use

Testing.

## Workflow

1. Do the thing.

## Checklist

- [ ] Thing done
"""


def write_skill(root: Path, name: str, content: str) -> Path:
    skill_dir = root / "skills" / name
    skill_dir.mkdir(parents=True)
    skill_file = skill_dir / "SKILL.md"
    skill_file.write_text(content, encoding="utf-8")
    return skill_file


def test_parse_frontmatter_reads_fields():
    fields = parse_frontmatter(VALID_SKILL)
    assert fields == {"name": "demo", "description": "A demo skill used in tests."}


def test_parse_frontmatter_missing_returns_none():
    assert parse_frontmatter("# No frontmatter\n") is None


def test_valid_skill_has_no_errors(tmp_path):
    skill_file = write_skill(tmp_path, "demo", VALID_SKILL)
    assert validate_skill(skill_file) == []


def test_name_mismatch_is_reported(tmp_path):
    skill_file = write_skill(tmp_path, "other", VALID_SKILL)
    errors = validate_skill(skill_file)
    assert any("does not match folder" in e for e in errors)


def test_missing_section_is_reported(tmp_path):
    broken = VALID_SKILL.replace("## Checklist", "## Done")
    skill_file = write_skill(tmp_path, "demo", broken)
    errors = validate_skill(skill_file)
    assert any("## Checklist" in e for e in errors)


def test_missing_checklist_items_is_reported(tmp_path):
    broken = VALID_SKILL.replace("- [ ] Thing done", "All good.")
    skill_file = write_skill(tmp_path, "demo", broken)
    errors = validate_skill(skill_file)
    assert any("checklist" in e for e in errors)


def test_validate_repo_on_this_repository():
    root = Path(__file__).resolve().parent.parent
    results = validate_repo(root)
    assert len(results) == 12
    assert all(errors == [] for errors in results.values()), results


def test_validate_repo_without_skills_dir(tmp_path):
    results = validate_repo(tmp_path)
    assert results["<repo>"]
