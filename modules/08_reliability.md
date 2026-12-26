# Module 08 — Reliability and stability

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source.

## T071 — Crash and exception handling

- **Inspect / detect:** Trace startup/core paths, errors, exception handlers, panics, async rejection and malformed data behavior.
- **Verify / acceptance:** Exercise safe failure scenarios, review crash logs, confirm error propagation and cleanup, recovery without corrupt state. PASS when expected failures are contained and core crashes absent in required scenarios.
- **Record / report:** Record reproduction/environment, stack/symbol, impact, recovery and regression test.

## T072 — Race conditions and deadlocks

- **Inspect / detect:** Inspect shared state, locks/order, concurrent mutations, queues, cancellation and event interactions.
- **Verify / acceptance:** Use safe concurrency/stress tests, thread/race detectors where available, reason about happens-before and lock order; absence of reproduction is not proof.
- **Record / report:** Report interleaving evidence, affected invariants and minimal synchronization or design correction.

## T073 — Thread safety and async execution

- **Inspect / detect:** Check thread affinity, Send/Sync or equivalent, shared ownership, blocking on async/main thread, task lifecycle and pool limits.
- **Verify / acceptance:** Trace execution context and test parallel operations/timeout/cancel; inspect executor configuration. PASS for defined concurrency contract with validated behavior.
- **Record / report:** Record task/thread ownership, blocked paths, race risks, actual measurements and correction.

## T074 — Fault tolerance

- **Inspect / detect:** Identify single points of failure, interrupted tasks, dependency outages, resource exhaustion and transaction boundaries.
- **Verify / acceptance:** Inject safe failures in isolated environment, observe containment, consistency and restart/recovery. PASS if expected faults do not cause wider corruption or false success.
- **Record / report:** Report fault scenario, blast radius, recovery path and missing safeguard.

## T075 — Graceful degradation

- **Inspect / detect:** Inspect optional capabilities, fallback logic, feature flags and unsupported backend/device modes.
- **Verify / acceptance:** Disable optional dependency or capability in test environment, verify honest unavailable state and independent features continue. PASS if degradation preserves correctness and communicates limits.
- **Record / report:** Record degraded mode, actual behavior, feature effect and fallback correctness.

## T076 — Offline functionality verification

- **Inspect / detect:** Map network-dependent calls, bundled assets, local-only workflows, caches and sync expectations.
- **Verify / acceptance:** Test fresh install/launch and critical claimed-offline actions with network denied; verify no hidden requests or fake fallback. PASS when offline contract, storage and error UX hold.
- **Record / report:** List offline/online-only features, network dependency, test and missing local path (activate K).

## T077 — Timeout, retry and cancellation

- **Inspect / detect:** Inspect operation deadlines, retry policy/backoff, cancellation propagation, idempotency, resource cleanup and progress controls.
- **Verify / acceptance:** Test slow/failing service and cancel mid-operation with disposable data. PASS if bounded and retry-safe, no duplicate effects or stale success.
- **Record / report:** Record timeout/retry values from code, observed state cleanup and required safeguards.

## T078 — Process death and state restoration

- **Inspect / detect:** Inspect lifecycle transitions, persistence checkpoints, session reconstruction, background suspend and interrupted operations.
- **Verify / acceptance:** Terminate/restart only test processes, verify stored state, incomplete jobs and auth validity. PASS when recovery and user-visible statuses match actual work.
- **Record / report:** Report lost/stale state, reproducible sequence, platform restrictions and restoration plan.

## T079 — Data corruption and recovery

- **Inspect / detect:** Inspect atomic writes, transactions, checksums, file format/version, temporary files, backups and integrity validation.
- **Verify / acceptance:** Use disposable corrupted/truncated or interrupted test artifacts, restore backup and verify correct handling. PASS if corruption detected and recovery safe; never damage real data.
- **Record / report:** Report corruption paths, failed recovery items, integrity evidence and data-loss severity.

## T080 — Long-running stability and stress testing

- **Inspect / detect:** Inspect unbounded queues/caches/logs, resource limits, long job state and concurrent workload risks.
- **Verify / acceptance:** Run bounded authorized soak/stress on isolated environment with workload, duration and resource limits recorded; observe errors, memory growth and throughput. PASS against predefined thresholds.
- **Record / report:** Report measured duration/workload/limits and residual risks; don't claim longer runs or capacity unsupported by evidence.
