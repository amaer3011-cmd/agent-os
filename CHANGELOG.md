# Changelog

All notable changes to AgentOS are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Planned
- Additional skills: data analysis, mobile apps, content writing.
- Role-based skill packs.

## [0.1.0] - 2026-12-17

### Added
- `AGENT.md` operating core: work loop, 9/10 quality gate, truth, memory,
  and safety rules.
- 12 skills: software-engineering, debugging-testing, ui-ux-design, frontend,
  backend-apis, devops-deployment, research, documentation, automation,
  security-review, product-planning, memory-and-learning.
- Memory templates: `MEMORY.md`, `LESSONS.md`, `PROJECT.md`, `DECISIONS.md`.
- Tools: `tools/validate.py` (structure checker) and `tools/install.py`
  (installer), with `install.sh` / `install.ps1` wrappers.
- Docs: getting started, architecture, skill authoring, memory system,
  quality gates. Examples: coding task and design task.
- CI workflow validating skill structure, internal links, and tests.
