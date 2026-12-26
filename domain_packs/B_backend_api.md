# Domain pack B — Backend and API

**Activation:** Activate for servers, API gateway, RPC, webhook, queues or worker services. Related T027,T062,T063,T072,T077,T081–T089,T094,T097,T099.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs B-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## B-01 — Route contracts

- **Inspect:** Enumerate routes/handlers, docs, versioning, input schemas, pagination, error shape and auth per route.
- **Verify:** Run authorized local contract tests, valid/invalid/denied requests; verify actual effects and correct HTTP/RPC status.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## B-02 — Data and tenant safety

- **Inspect:** Trace object authorization, transactions, query indexes, idempotency keys, cache partition, migrations and tenant ownership.
- **Verify:** Exercise isolated role/tenant fixtures, retries, concurrent writes; verify no cross-tenant data, duplicate effects or partial writes.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## B-03 — Throughput and resiliency

- **Inspect:** Inspect deadlines, backpressure, queues, retry limits, worker acknowledgement, pool sizing, rate limits and graceful shutdown.
- **Verify:** Bounded test load and controlled dependency failure; measure throughput/error/latency with known dataset and shutdown behavior.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## B-04 — Operability

- **Inspect:** Review per-environment config, health, logs/traces, metrics/alerting, secrets and rollback.
- **Verify:** Validate non-production environment, sanitized logs and recovery tests; no live deployment or load testing.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
