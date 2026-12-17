---
name: debugging-testing
description: Find root causes with reproduction and evidence, fix them once, and prove the fix with tests.
---

# Debugging & Testing

## When to use

Something is broken, flaky, slow, or merely believed to work.

## Workflow

1. Reproduce the failure reliably before changing anything. No repro, no fix.
2. Shrink the repro to the smallest case that still fails.
3. Form one hypothesis at a time; test it with logs or a targeted check.
4. Fix the root cause, not the symptom. Ask "why" until the answer is code.
5. Add a regression test that fails on the old code and passes on the fix.
6. Check neighboring behavior for the same bug pattern elsewhere.
7. Report: cause, fix, proof. Separate what you verified from what you assume.

## Checklist

- [ ] Failure reproduced before the fix
- [ ] Root cause identified, not just the symptom patched
- [ ] Regression test added and passing
- [ ] Same-pattern search done in nearby code
- [ ] Claims in the report match evidence actually collected
