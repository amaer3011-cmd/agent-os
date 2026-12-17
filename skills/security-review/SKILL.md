---
name: security-review
description: Review code and workflows for secret leaks, injection, broken authorization, and unsafe data flows.
---

# Security Review

## When to use

Before shipping anything that touches accounts, payments, uploads, or secrets.

## Workflow

1. Map the data: what enters, where it is stored, who can read it, where it leaves.
2. Secrets: search code, history, logs, and client bundles for credentials.
3. Inputs: every external value validated; queries parameterized; output escaped.
4. Authorization checked per resource on the server, never only in the UI.
5. Uploads: type, size, and storage isolation verified; never execute uploads.
6. Dependencies: known-vulnerability scan; pin and update deliberately.
7. Least privilege everywhere: tokens, roles, file permissions, network access.
8. Report findings by severity with a concrete fix for each.

## Checklist

- [ ] No secrets in code, history, logs, or client artifacts
- [ ] Injection surfaces parameterized/escaped
- [ ] Per-resource authorization enforced server-side
- [ ] Upload and dependency checks done
- [ ] Findings ranked with fixes, not just listed
