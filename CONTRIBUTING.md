# Contributing to AgentOS

Thanks for helping make agents professional. Contributions are welcome:
new skills, sharper checklists, better templates, tooling fixes, docs.

## Ground rules

1. **Practical over theoretical.** Every skill is a workflow an agent can
   execute and verify. If a step cannot be checked, rewrite it until it can.
2. **Short wins.** A skill that needs 500 lines is two skills or a bad skill.
3. **Original wording.** Write from your own practice. Do not copy licensed
   material from other projects.
4. **No secrets, no personal data** in any file, example, or test fixture.

## Adding or changing a skill

1. Create `skills/<name>/SKILL.md` following [docs/skill-authoring.md](docs/skill-authoring.md).
2. Frontmatter must contain `name` (matching the folder) and `description`.
3. Required sections: `## When to use`, `## Workflow`, `## Checklist`.
4. Run the validator and tests before opening a PR:

   ```bash
   python tools/validate.py
   python -m pytest tests/ -q
   ```

5. Update the skills table in `README.md` and add a `CHANGELOG.md` entry.

## Pull requests

- One skill or one fix per PR; keep diffs reviewable.
- Explain the real task that exposed the gap your change closes.
- CI must be green: structure validation, tests, and internal-link check.

## Reporting issues

Use the issue templates. For a skill that misled your agent, include the task,
what the agent did, and which step or checklist item should have caught it.
