# Writing a Skill

A skill is one folder with one file: `skills/<name>/SKILL.md`.

## Format

```markdown
---
name: my-skill
description: One sentence saying what it does and when to load it.
---

# My Skill

## When to use

The situations that should trigger this skill.

## Workflow

1. Numbered, executable steps in order.
2. Each step produces something checkable.

## Checklist

- [ ] Verifiable conditions that must all hold before delivery
```

## Rules

- `name` matches the folder name, lowercase with hyphens.
- `description` is the trigger: an agent decides to load the skill from it.
  Include the task types, not marketing words.
- Workflow steps are imperatives with observable outcomes.
- Checklist items are yes/no verifiable. No "quality is good" items.
- Keep it under roughly 60 lines. Split instead of bloating.
- Original wording only; never paste licensed material from other projects.
- No secrets, personal data, or project-specific names in a public skill.

## Validate before submitting

```bash
python tools/validate.py
python -m pytest tests/ -q
```

Both must pass. Then add the skill to the README table and CHANGELOG.
