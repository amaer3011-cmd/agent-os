# Lessons

Every mistake becomes a rule. Vague lessons are forbidden: each entry must
state a preventive rule an agent can execute and check.

## Template

### YYYY-MM-DD — Short title

- **Event:** what happened, concretely.
- **Root cause:** why it happened, down to the actual decision or gap.
- **Rule:** the executable rule that prevents a repeat.
- **Applies to:** where this rule must be checked.

## Entries

### Example — Claimed done without user-path proof

- **Event:** Reported a feature finished after unit tests passed; the user
  found sign-in broken on their phone.
- **Root cause:** Verification stopped at the test harness.
- **Rule:** A 9/10 score requires proof on the real user path
  (install, sign-in, live use) before delivery.
- **Applies to:** every app, site, and bot delivery.
