# Module 09 — Database, storage and integrations

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source.

## T081 — Database schema quality

- **Inspect / detect:** Review entities, keys, constraints, types, nullability, relationship cardinality and schema/code drift.
- **Verify / acceptance:** Inspect migrations and schema in test DB, validate representative CRUD and constraints. PASS when schema encodes invariants and supports requirements.
- **Record / report:** Record mismatch, affected records and compatible migration recommendation.

## T082 — Query and index optimization

- **Inspect / detect:** Review query paths, N+1, missing/unused indexes, full scans, pagination and query construction.
- **Verify / acceptance:** Use safe query plans/benchmarks on isolated representative dataset; compare latency/resource budgets and correct results. PASS when critical query behavior meets scale targets.
- **Record / report:** Report query locations, plan observations, index tradeoffs, dataset and measurement.

## T083 — Transaction and data consistency

- **Inspect / detect:** Inspect atomicity, isolation, multi-step writes, optimistic locks, idempotency, uniqueness and referential integrity.
- **Verify / acceptance:** Test concurrent/conflicting writes and interruption in disposable DB, verify rollback and no lost/duplicate/orphan records. PASS if invariants hold.
- **Record / report:** Document transaction boundary, inconsistency scenario, impact and regression test.

## T084 — Cache management and invalidation

- **Inspect / detect:** Inspect cache keys, TTL, size/eviction, identity/tenant scope, invalidation and offline stale policy.
- **Verify / acceptance:** Exercise writes, identity switch, expiration and offline/online transition; measure bounded memory. PASS if cached data freshness/identity correct and stale labels accurate.
- **Record / report:** Report bad key/invalidation, affected features and fix strategy.

## T085 — File system and storage management

- **Inspect / detect:** Inspect file paths/permissions, temp files, atomic writes, formats, quotas, free-space checks, cleanup and content identity.
- **Verify / acceptance:** Test read/write/import/export with test files, denied access, low-space simulation and interruption. PASS if outputs correct, paths safe, errors honest and no leaked temp data.
- **Record / report:** Report filesystem boundary, corruption/path/truncation risk and cleanup evidence.

## T086 — API contract and integration

- **Inspect / detect:** Compare clients/server schemas, versioning, errors, auth, pagination, network deadlines, idempotency and platform API/FFI/plugin contracts.
- **Verify / acceptance:** Test authorized local/explicitly allowed endpoints or contract tests; verify error and version compatibility. PASS if actual integration behavior meets contract, not just mocked client.
- **Record / report:** Record endpoint/bridge, request/response shape redacted, contract mismatch, availability and test gaps.

## T087 — Dependency version compatibility

- **Inspect / detect:** Inspect locked versions, API changes, platform minimums, ABIs, manifests, transitive constraints and toolchain pins.
- **Verify / acceptance:** Build/test resolved dependency set in supported environments without upgrades; compare existing docs and compatibility. PASS if declared targets validated; untested variants UNVERIFIED.
- **Record / report:** Report conflicts/warnings/unsupported combinations, safe patch options and regression risk.

## T088 — Backup, restore and migration

- **Inspect / detect:** Inspect schema/file format revisions, forward/rollback strategy, backup scope, corruption recovery and retention.
- **Verify / acceptance:** Run migrations and restore on disposable copies, verify record counts/constraints/checksums and compatibility. PASS if documented recovery requirements demonstrated.
- **Record / report:** Report migration/restore result, data-loss/downtime risks and recovery prerequisites.

## T089 — Network and bandwidth optimization

- **Inspect / detect:** Inspect payload sizes, compression, batching, retries, pagination, connection pools, sync delta and duplicate requests.
- **Verify / acceptance:** Measure request counts, bytes, latency and retry behavior on test network/controlled bandwidth and verify correctness. PASS against documented budget.
- **Record / report:** List high-cost flows, actual measurements/conditions, network dependencies, offline and privacy impact.

## T090 — Third-party dependency necessity

- **Inspect / detect:** Map runtime/build dependencies, transitive packages, external API services, licenses, functionality and cost/maintenance.
- **Verify / acceptance:** Verify actual use and necessity, compare realistic local/standard library alternatives without removing dependencies. PASS if required dependencies are justified, documented and compatible.
- **Record / report:** Report unused/redundant/excessive dependencies with measured size/resource/cost if available, tradeoffs and removal tests.
