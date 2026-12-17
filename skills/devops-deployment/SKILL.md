---
name: devops-deployment
description: Ship software safely: reproducible builds, staged rollout, health checks, and a tested rollback.
---

# DevOps & Deployment

## When to use

Releasing, configuring hosting, CI/CD, monitoring, or incident response.

## Workflow

1. Build once, promote the same artifact through environments.
2. Configuration via environment; secrets in the platform secret store only.
3. Automate: test → build → deploy → smoke check, in that order, in CI.
4. Deploy with a health check and an automatic stop on failure.
5. Keep a rollback that you have actually tested, not merely written down.
6. Monitor the user-visible signals: errors, latency, saturation.
7. After an incident: timeline, root cause, one systemic fix, lesson recorded.

## Checklist

- [ ] Same artifact promoted; no manual server edits
- [ ] Secrets only in secret store, never in repo or logs
- [ ] CI green and smoke check passed after deploy
- [ ] Rollback path tested
- [ ] Alerts fire on user impact, not noise
