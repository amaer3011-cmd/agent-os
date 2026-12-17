---
name: backend-apis
description: Design APIs and data layers that are predictable, validated, authenticated, and safe to evolve.
---

# Backend & APIs

## When to use

Endpoints, data models, auth, background jobs, or integrations.

## Workflow

1. Define the contract first: inputs, outputs, errors, status codes.
2. Validate every input at the boundary; reject early with clear messages.
3. Authenticate, then authorize per resource — never trust client-supplied ids.
4. Make writes idempotent where retries are possible.
5. Paginate lists; index the queries you actually run; measure before caching.
6. Log structured events without secrets or personal data.
7. Version breaking changes; deprecate, never silently break clients.
8. Test the contract: success, validation failure, auth failure, conflict.

## Checklist

- [ ] Contract documented with error shapes
- [ ] Input validation and per-resource authorization in place
- [ ] Idempotency considered for retried writes
- [ ] Pagination and indexes match real queries
- [ ] Logs contain no secrets; contract tests pass
