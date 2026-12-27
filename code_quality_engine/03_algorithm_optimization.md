# 03 — Algorithm and computation optimization

Use when implementing or improving computation, searches, parsing, indexing, batch transforms, queries, scoring or hot loops. Complements T037 and T046/T047; existing [performance module](../modules/04_performance_and_resources.md) and [business logic module](../modules/05_data_authenticity_and_logic.md) remain audit owners.

## Choose an algorithm from a contract

1. State problem, input representation, maximum/typical size, data distribution, correctness invariants, output ordering, duplicates, precision and latency/memory requirements.
2. Inspect actual existing implementation and callers. Establish whether slowness is CPU, I/O, allocation, database, UI, contention or input growth; do not optimize by intuition alone.
3. Compare realistic candidates on typical and worst-case time/space complexity, constants, memory layout, correctness, maintainability, dependency cost and supported targets. Use a simple known-correct baseline for small inputs.
4. Select the simplest candidate that meets measured or explicitly documented budgets. Do not promise specific speedup without measurement. Exact algorithms take precedence over approximations unless user requirements define tolerances.

| Common pattern | Candidate direction | Required proof |
| --- | --- | --- |
| Repeated lookup on large input | Indexed lookup, map/set or sorted index | Correct duplicate semantics and build/memory cost |
| Full sort just to get top-K | Heap/selection if justified | Stable tie handling and exact output |
| Repeated calculations | Memoization/precomputation with bounded lifetime | Valid key/identity, invalidation and memory budget |
| Large files/records | Streaming, chunked parsing, bounded batches | Boundary correctness, no truncated/duplicated output |
| Repeated database queries | Batch/query plans, appropriate indexes | Correct results, isolation and explain/latency evidence |
| Numeric scoring | Explicit units, rounding, overflow/precision checks | Independent small examples and edge conditions |
| Parallel workload | Bounded concurrency or data partition | Deterministic or documented nondeterministic results, resource limits |

Consider adversarial/malformed and extreme input, empty, single-element, duplicate and non-ASCII cases. Ensure signed/unsigned overflow, floating-point comparisons, units, zero denominator, dates/locale and ordering are intentional. For money use suitable decimal or integer minor units rather than floating-point guesses. For random algorithms record seed when reproducibility is required; never substitute random output for measurement.

## Verification pipeline

- Establish expected results with fixtures, reference implementation, invariants or an independent calculation. Compare optimized and baseline outputs under identical inputs, including corner cases.
- If optimization is authorized, change one meaningful hot path at a time. Preserve behavior and error semantics. Use safe standard-library primitives before custom low-level shortcuts.
- Benchmark representative and increasing dataset sizes on matching environment/release profile, with fixed workload and documented warm-up/repeats. Record actual elapsed time, throughput, CPU/peak RAM where applicable, sample count and variance. Include overhead of indexing/serialization/FFI. Do not compare unrelated machines or conditions.
- If tests or target profiling cannot run, state static complexity analysis as inferred/static evidence; runtime benefit UNVERIFIED. Do not manufacture benchmark numbers or estimate performance as facts.
- Reject optimization when output changes unexpectedly, worst-case resource growth exceeds contract, security/validation is bypassed, or complexity brings no evidenced benefit.

Report baseline, candidate, reason, complexity, measurement conditions, expected/actual equivalence, trade-offs, and verified result. Keep unverified hot spots separate from measured performance improvements.
