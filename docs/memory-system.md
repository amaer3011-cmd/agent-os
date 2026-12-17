# The Memory System

Agents fail the same way twice when lessons live only in conversation.
AgentOS memory is four small files with strict jobs.

| File | Holds | Updated |
|---|---|---|
| `MEMORY.md` | Durable facts, preferences, constraints | When a lasting fact is learned |
| `LESSONS.md` | Mistakes → root cause → preventive rule | After every failure or correction |
| `PROJECT.md` | One project's goal, state, next steps | After every work session |
| `DECISIONS.md` | Choices, alternatives, reasoning, date | When a real decision is made |

## Rules that make it work

1. **Read before work.** Memory unread is memory wasted.
2. **Date every entry.** Undated facts rot into false confidence.
3. **One truth per fact.** When reality changes, edit the old entry.
4. **Lessons are rules, not stories.** "Verify on the real device before
   scoring 9/10" prevents repeats; "the app had a bug" does not.
5. **Small enough to read fully.** Archive detail into topic files and link.
6. **Never store secrets.** No tokens, passwords, or one-time codes, ever.

## The learning loop

```text
mistake / correction
  → write lesson (event, cause, rule, scope)
  → check lessons before similar work
  → rule applied → mistake does not recur
  → if it recurs, the rule was too vague: sharpen it
```
