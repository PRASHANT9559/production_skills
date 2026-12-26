# Domain pack H — DevOps, CI/CD and infrastructure

**Activation:** Activate for hosted services, containers, CI pipelines, deployment/IaC and infrastructure. Related T067,T068,T088,T094,T095,T097–T099.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs H-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## H-01 — Supply and build

- **Inspect:** Inspect pipeline commands, pinned inputs, lockfiles, artifact provenance, secret handling, dependencies, container/image base and reproducibility.
- **Verify:** Validate safe local or test pipeline, check build artifact and sanitized logs; state external advisory limits.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## H-02 — Environment

- **Inspect:** Inspect config separation, least privilege, network/exposure, resource limits, IaC drift and environment parity.
- **Verify:** Review test environment against declared config; avoid live changes; validate dry-run where permitted.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## H-03 — Release and rollback

- **Inspect:** Review deployment, migration ordering, health checks, rollback/backup, graceful shutdown and disaster recovery.
- **Verify:** Exercise isolated staging/test or documented dry-run where available, verify recovery with disposable state, no production rollout.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## H-04 — Observability and cost

- **Inspect:** Inspect logs/metrics/traces, alert routing, retention, capacity, storage/egress and resource quotas.
- **Verify:** Verify health/error visibility and bounded costs using test evidence; report estimates with assumptions, no made-up bills.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
