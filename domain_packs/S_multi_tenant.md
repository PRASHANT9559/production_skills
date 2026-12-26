# Domain pack S — Multi-tenant SaaS

**Activation:** Activate for multi-tenant platforms/institute/admin applications. Related T049,T062,T064,T068–T070,T081–T088,T097.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs S-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## S-01 — Tenant isolation

- **Inspect:** Trace tenant ID from authenticated context, DB policies, queries, cache/storage keys, exports, background jobs and search.
- **Verify:** Use disposable two-tenant fixtures, negative cross-tenant tests, role/object checks; verify authoritative isolation, not UI only.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## S-02 — Roles and onboarding

- **Inspect:** Review super-admin/tenant-admin/member capabilities, invitations, blocking, branding/config separation, account lifecycle.
- **Verify:** Test each permitted/denied role action, tenant switch, blocked tenant and onboarding paths, verify data visibility and least privilege.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## S-03 — Limits and operations

- **Inspect:** Inspect tenant quotas, noisy-neighbor resource limits, rate limiting, metrics and billing integrity when applicable.
- **Verify:** Test bounded competing tenants and quota/failure behavior in lab, verify attribution and no false billing/events.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## S-04 — Recovery and privacy

- **Inspect:** Inspect export/deletion, retention, backup/restore and migrations with tenant identity.
- **Verify:** Restore disposable tenant data, ensure no leakage or cross-tenant modification, audit logs redacted and ownership maintained.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
