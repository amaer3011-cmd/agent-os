# Quality Gates

Nothing ships below **9/10**. The score is honest, evidence-based, and
computed before delivery — not negotiated after.

## Scoring

Rate each dimension, then take the lowest as the score:

- **Correctness** — right behavior, edge cases handled, no regressions.
- **Verification** — proven on the real path the user will take
  (install, sign-in, live use), not only in a test harness.
- **Clarity** — the user can act on the result without a follow-up question.

## Below 9 means redo

1. Name the specific defects dragging the score down.
2. Fix them; do not explain them away.
3. Re-verify and re-score. Deliver only at 9 or above,
   or report honestly why 9 is currently unreachable and what blocks it.

## Common fake 9s (all actually below)

- "Tests pass" but the user path was never tried.
- "Deployed" but nobody opened the live page.
- "Fixed" but the original failure was never reproduced.
- "Complete" but a section is placeholder, empty, or copied filler.
- Numbers presented as measured when they are estimates.

## Evidence standard

Every completion claim carries its proof: command output, test result,
screenshot, link, or timestamp. If there is no proof, the claim is
downgraded to "attempted" and the gap is stated plainly.
