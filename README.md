# AgentOS — The Professional Agent Kit

[العربية](README.ar.md)

[![CI](https://github.com/amaer3011-cmd/agent-os/actions/workflows/ci.yml/badge.svg)](https://github.com/amaer3011-cmd/agent-os/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-12-blue.svg)](skills/)
[![Python](https://img.shields.io/badge/python-3.9%2B-green.svg)](tools/)

**One small kit that turns any AI agent into a professional — in one minute.**

Most people "train" their agent with thousands of words of theory. The agent
forgets, repeats mistakes, claims work it never verified, and starts from zero
every session. AgentOS replaces that with three things an agent can actually
execute:

1. **A short operating core** ([`AGENT.md`](AGENT.md)) — the work loop, quality
   gate, memory rules, and safety rules, in instructions an agent can measure.
2. **12 practical skills** ([`skills/`](skills/)) — each one a workflow with a
   verification checklist, loaded only when the task needs it.
3. **A memory system** ([`templates/`](templates/)) — so the agent learns from
   every mistake and never pays for the same lesson twice.

No framework lock-in. Works with any agent that can read Markdown files.

## Install in one minute

```bash
git clone https://github.com/amaer3011-cmd/agent-os.git
cd agent-os
python tools/install.py --target ~/my-agent
```

Or copy three things by hand into your agent's workspace:

```text
AGENT.md      → your agent's system / instructions file
skills/       → load a skill only when its task appears
templates/    → MEMORY.md, LESSONS.md, PROJECT.md, DECISIONS.md
```

Then tell your agent: *"Read AGENT.md and follow it."* That is the whole setup.

## The loop

```text
Understand → Plan → Execute → Verify → Learn
     ↑                                   │
     └───────── memory & lessons ────────┘
```

Every task runs the loop. Nothing ships below **9/10** on the quality gate.
Every failure becomes a written lesson. Every claim must be verified before
it is reported. See [`docs/quality-gates.md`](docs/quality-gates.md).

## Skills

| Skill | Use it when |
|---|---|
| [software-engineering](skills/software-engineering/SKILL.md) | Building or changing code |
| [debugging-testing](skills/debugging-testing/SKILL.md) | Something is broken or unproven |
| [ui-ux-design](skills/ui-ux-design/SKILL.md) | Designing interfaces people enjoy |
| [frontend](skills/frontend/SKILL.md) | Web UI, components, performance |
| [backend-apis](skills/backend-apis/SKILL.md) | APIs, data models, auth |
| [devops-deployment](skills/devops-deployment/SKILL.md) | Shipping and operating software |
| [research](skills/research/SKILL.md) | Facts must be found and verified |
| [documentation](skills/documentation/SKILL.md) | Writing docs people actually read |
| [automation](skills/automation/SKILL.md) | Repetitive work should run itself |
| [security-review](skills/security-review/SKILL.md) | Secrets, inputs, permissions |
| [product-planning](skills/product-planning/SKILL.md) | Deciding what to build next |
| [memory-and-learning](skills/memory-and-learning/SKILL.md) | Keeping context across sessions |

## Repository structure

```text
agent-os/
├── AGENT.md            # the operating core (start here)
├── skills/             # 12 skills, one folder each
├── templates/          # memory, lessons, project, decisions
├── tools/              # validate.py + install.py
├── docs/               # getting started, architecture, authoring
├── examples/           # the loop applied to real tasks
├── tests/              # pytest suite for the tools
└── .github/            # CI, issue and PR templates
```

## Validate your copy

```bash
python tools/validate.py     # checks every skill's structure
python -m pytest tests/ -q   # runs the tool test suite
```

## Documentation

- [Getting started](docs/getting-started.md)
- [Architecture](docs/architecture.md)
- [Writing your own skill](docs/skill-authoring.md)
- [The memory system](docs/memory-system.md)
- [Quality gates](docs/quality-gates.md)
- [Examples](examples/coding-task.md)

## Roadmap

- [ ] More skills: data analysis, mobile apps, content writing
- [ ] Skill packs per role (developer, designer, researcher, operator)
- [ ] One-command installers for popular agent runtimes
- [ ] Community skill registry with validation in CI

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md)
first — every skill must pass `tools/validate.py` and ship with a checklist.

## License

[MIT](LICENSE) — use it, fork it, build on it.
