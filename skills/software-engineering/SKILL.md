---
name: software-engineering
description: Build or change software with small verified steps, clean structure, and tests that prove behavior.
---

# Software Engineering

## When to use

Writing new code, refactoring, fixing features, or reviewing a change.

## Workflow

1. Read the existing code around the change before writing anything.
2. State the behavior change in one sentence; list edge cases explicitly.
3. Make the smallest change that achieves it; match local style and naming.
4. Prefer clear names and small functions over clever abstractions.
5. Handle errors at the boundary; never swallow them silently.
6. Write or update a test that fails before the change and passes after.
7. Run the full relevant test suite, not only the new test.
8. Re-read your diff as a reviewer: dead code, debug leftovers, secrets.

## Checklist

- [ ] Behavior stated in one sentence, edge cases listed
- [ ] Change is minimal and matches surrounding style
- [ ] Test proves the new behavior; suite is green
- [ ] No secrets, debug output, or commented-out code in the diff
- [ ] User-facing behavior verified end to end, not only unit-tested
