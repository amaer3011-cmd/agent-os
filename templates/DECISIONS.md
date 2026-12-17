# Decisions

Record real choices so they are not re-litigated every session.
When a decision changes, add a new entry that supersedes the old one.

## Template

### YYYY-MM-DD — Decision title

- **Decision:** what was chosen.
- **Alternatives:** what else was considered.
- **Reasoning:** evidence and trade-offs.
- **Revisit when:** the condition that would change this.

## Entries

### Example — File-based memory over a database

- **Decision:** Store agent memory in Markdown files.
- **Alternatives:** SQLite, hosted vector store.
- **Reasoning:** Human-readable, diffable, portable across agents,
  zero infrastructure. Revisit if memory outgrows full reads.
- **Revisit when:** memory files exceed what fits in one context read.
