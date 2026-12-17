"""Tests for tools/install.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from install import install


def make_source(root: Path) -> Path:
    root.mkdir(parents=True)
    (root / "AGENT.md").write_text("# Core\n", encoding="utf-8")
    skill = root / "skills" / "demo"
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: demo\ndescription: d\n---\n", encoding="utf-8")
    templates = root / "templates"
    templates.mkdir()
    (templates / "MEMORY.md").write_text("# Memory\n", encoding="utf-8")
    docs = root / "docs"
    docs.mkdir()
    (docs / "getting-started.md").write_text("# Start\n", encoding="utf-8")
    return root


def test_install_copies_payload(tmp_path):
    source = make_source(tmp_path / "src")
    target = tmp_path / "agent"
    result = install(source, target)
    assert (target / "AGENT.md").is_file()
    assert (target / "skills" / "demo" / "SKILL.md").is_file()
    assert (target / "templates" / "MEMORY.md").is_file()
    assert (target / "docs" / "getting-started.md").is_file()
    assert len(result["copied"]) == 4
    assert result["skipped"] == []


def test_install_skips_existing_without_force(tmp_path):
    source = make_source(tmp_path / "src")
    target = tmp_path / "agent"
    install(source, target)
    (target / "AGENT.md").write_text("# Mine\n", encoding="utf-8")
    result = install(source, target)
    assert (target / "AGENT.md").read_text(encoding="utf-8") == "# Mine\n"
    assert "AGENT.md" in result["skipped"]


def test_install_force_overwrites(tmp_path):
    source = make_source(tmp_path / "src")
    target = tmp_path / "agent"
    install(source, target)
    (target / "AGENT.md").write_text("# Mine\n", encoding="utf-8")
    install(source, target, force=True)
    assert (target / "AGENT.md").read_text(encoding="utf-8") == "# Core\n"


def test_install_creates_target_directory(tmp_path):
    source = make_source(tmp_path / "src")
    target = tmp_path / "deep" / "nested" / "agent"
    install(source, target)
    assert (target / "AGENT.md").is_file()
