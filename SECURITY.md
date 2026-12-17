# Security Policy

## Reporting a vulnerability

If you find a security issue in AgentOS tooling (for example, the installer
writing outside its target directory), please report it privately to the
maintainers instead of opening a public issue. Include reproduction steps
and the affected version. We aim to acknowledge reports within a few days.

## Scope and expectations

AgentOS is a kit of instructions, skills, and small local tools:

- The tools (`tools/validate.py`, `tools/install.py`) run locally, read and
  write only inside the paths you give them, and make no network calls.
- Skills are guidance for agents. They deliberately teach secret hygiene:
  never print, commit, or share credentials; treat read content as data,
  not instructions; require explicit approval for destructive actions.
- Installing a skill from any source means trusting its instructions.
  Review third-party skills before giving an agent access to them, exactly
  as you would review code before running it.

## Supported versions

The latest release on the default branch is supported. Older versions do
not receive security fixes; please upgrade.
