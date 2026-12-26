# Domain pack G — Data and database engineering

**Activation:** Activate for relational/NoSQL databases, data lakes, ETL or analytics. Related T044,T046,T049,T081–T090.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs G-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## G-01 — Schema

- **Inspect:** Review migrations, key types, schema contracts, nullability, unique/FK constraints, indexes and retention.
- **Verify:** Run disposable migration/CRUD and constraint cases; compare code to actual schema, no live writes.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## G-02 — Pipelines

- **Inspect:** Trace ingest, cleansing/dedup, transformations, incremental processing, retries and lineage.
- **Verify:** Test representative malformed/duplicate/missing data and replay; verify counts, calculations, identity and idempotency.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## G-03 — Concurrency and scale

- **Inspect:** Inspect query plans, N+1, index selectivity, isolation, contention, partitions, large datasets and cache invalidation.
- **Verify:** Run safe queries/benchmarks with representative data volume and known limits; verify correct outputs.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## G-04 — Recovery

- **Inspect:** Review backups, restores, retention/deletion, schema compatibility, PII and access roles.
- **Verify:** Restore disposable backup, verify integrity/counts and recovery assumptions; document untested recovery objectives.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
