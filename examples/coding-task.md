# Example: Coding Task Through the Loop

**Request:** "The export button downloads an empty CSV for large accounts."

## Understand

Goal: exports contain all rows for any account size. Constraint: no downtime.
Done when: a 50k-row export downloads complete and a regression test exists.
Skill loaded: `debugging-testing`, then `software-engineering`.

## Plan

1. Reproduce with a seeded large account.
2. Find where rows are lost.
3. Fix root cause, add regression test, verify end to end.

## Execute

Repro confirmed: exports stop at exactly 10,000 rows. Hypothesis: a default
page limit in the query layer. Confirmed by reading the export query — it
fetches one page and never follows the cursor. Fix: stream pages until the
cursor is exhausted; cap memory by writing rows incrementally.

## Verify

- Regression test with 25k rows: failed before, passes after.
- Full suite green. Manual export from staging: 50,213 rows, checksum matches
  a direct database count.
- Quality gate: correctness 9, verification 9, clarity 9 → deliver.

## Learn

Lesson recorded: "List/export code must state its pagination behavior
explicitly; silent default limits are data-loss bugs." Added to the
backend checklist for future reviews.
