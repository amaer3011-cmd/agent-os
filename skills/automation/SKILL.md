---
name: automation
description: Turn repetitive work into reliable automation with dry runs, idempotency, logging, and safe failure.
---

# Automation

## When to use

Scheduled jobs, batch processing, syncing, scraping your own data, reminders.

## Workflow

1. Do the task manually once, writing down every step and decision.
2. Automate the boring 90%; keep a human checkpoint for irreversible steps.
3. Make it idempotent: running twice must not double-send or double-charge.
4. Add a dry-run mode and run it before the first real execution.
5. Log start, inputs, outputs, and failures with timestamps.
6. Fail loudly to a place a human actually reads; never fail silently.
7. Bound retries with backoff; a rate-limit response is a hard stop.

## Checklist

- [ ] Manual run documented before automating
- [ ] Idempotent and dry-run tested
- [ ] Irreversible steps gated by approval
- [ ] Logs and failure alerts in place
- [ ] Retries bounded; rate limits respected
