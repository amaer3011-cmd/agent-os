# Getting Started

AgentOS works with any agent that can read files. Setup takes about a minute.

## 1. Install

```bash
git clone https://github.com/amaer3011-cmd/agent-os.git
cd agent-os
python tools/install.py --target ~/my-agent
```

This copies `AGENT.md`, `skills/`, `templates/`, and `docs/` into the target.
Existing files are never overwritten unless you pass `--force`.

## 2. Point your agent at the core

Tell your agent to read `AGENT.md` at the start of every session, or paste its
contents into your agent's system instructions. The core defines the work loop,
the 9/10 quality gate, memory rules, and safety rules.

## 3. Start memory

Copy the templates into your workspace and fill in what is already true:

- `templates/MEMORY.md` → durable facts and preferences
- `templates/LESSONS.md` → mistakes converted into rules
- `templates/PROJECT.md` → one per active project
- `templates/DECISIONS.md` → choices and why they were made

## 4. Use skills on demand

Do not load all skills at once. When a task matches a skill's description,
load that one `SKILL.md`, follow its workflow, and finish with its checklist.

## 5. Verify your setup

```bash
python tools/validate.py
```

A healthy install reports every skill as valid with zero errors.
