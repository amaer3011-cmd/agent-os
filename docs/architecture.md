# Architecture

AgentOS is three layers, deliberately boring and file-based.

```text
┌─────────────────────────────────────────────┐
│ AGENT.md — operating core (always loaded)   │
│ loop · quality gate · truth · memory · safe │
├─────────────────────────────────────────────┤
│ skills/ — loaded on demand, one per task    │
│ workflow steps + verification checklist     │
├─────────────────────────────────────────────┤
│ templates/ — persistent memory              │
│ MEMORY · LESSONS · PROJECT · DECISIONS      │
└─────────────────────────────────────────────┘
        tools/ validate + install · tests/ prove them
```

## Design principles

1. **Executable, not theoretical.** Every instruction must be checkable.
   "Be careful" is banned; "run the test and show output" is the standard.
2. **Small core, deep skills.** The always-loaded layer stays short so it is
   actually followed. Depth lives in skills loaded only when relevant.
3. **Memory is a file, not a hope.** Durable facts, lessons, and decisions
   are written down, dated, and read back before related work.
4. **Verification over confidence.** The quality gate requires evidence on
   the real user path before anything is called done.
5. **Portable.** Plain Markdown and Python standard library only. No vendor,
   framework, or runtime lock-in.

## How a task flows

1. Agent reads `AGENT.md` + memory files.
2. Task matches a skill → skill loaded, workflow followed.
3. Work verified against the skill checklist and the 9/10 gate.
4. Outcome, decisions, and any lesson written back to memory.
