# 08 — Test-driven implementation and regression verification

Tests are independent evidence, not decorations. In BUILD_WITH_APPROVAL add/modify tests only as authorized by the task. In audit-only, inspect/run safe existing tests where permitted and recommend missing cases; do not edit tests or production source. Use [core evidence and scoring](../core/04_evidence_scoring_and_release.md) and [canonical evidence schema](../orchestration/03_unified_evidence_schema.md).

## Before implementation

Define acceptance criteria from user requirements and authoritative domain contracts rather than copying expected values from buggy implementation. Identify relevant existing tests and current failures; run the narrow baseline if safe. For a localized bug, create a regression test that fails for the intended reason on the old version when authorized. If the baseline cannot run, clearly state that and use static reasoning only for static properties.

Use representative test inputs, known reference calculations/outputs, disposable files or DB records and explicit state. Test behavior and real effects rather than method existence, call counts alone, or mocks that always pass. Legitimate isolated test fixtures may use synthetic data; never treat test data as production measurements.

## Test design matrix

| Test layer | What to validate |
| --- | --- |
| Unit | Function/domain invariants, boundary values, valid/invalid data, error types |
| Contract | API/schema/FFI contracts, versions, ownership and serialization |
| Integration | Actual adapters, database/files/native bridge, errors and side effects |
| End-to-end | User trigger to correct output/state/storage and truthful feedback |
| Regression | Original bug, impacted routes/callers, previous working behavior |
| Property/metamorphic | Invariants across representative inputs (order, round-trip, equivalence) |
| Resource/performance | Representative workload, baseline comparison and output correctness |
| Failure/recovery | Cancel, timeout, interruption, retries, denied permissions or malformed input |

Use only applicable layers; explain N/A. Include empty, duplicates, extremes, malformed inputs and timing/lifecycle cases when relevant. Test outputs independently (e.g., reopen a generated PDF, compare schema/count/checksum, calculate a score from a reference), not merely success status. For numerical tolerances, define units and why. Avoid nondeterministic flaky fixtures; if concurrency/randomness matters, record conditions and seed where possible.

## Red → green → refactor (where appropriate)

1. **Red:** observe a real failing regression or unsatisfied acceptance criterion. Demonstrate correct failure; if unavailable, note it, never claim red executed.
2. **Green:** implement the smallest authorized change that satisfies the contract; run targeted test and relevant real behavior.
3. **Refactor:** simplify only as justified, preserve behavior, re-run targeted and broader tests.
4. **Review:** inspect tests and implementation for weak assertions, false success, hidden mocks, skipped failures, inappropriate tolerances or production/dev leaks.

Do not weaken security, remove assertions, modify expected results without a requirement change, or suppress warnings to obtain a green run. Do not install missing tools or download data without authorization; inspect scripts, use isolated outputs and never run destructive tests on user/production data.

## Evidence and test log

Record stable check/feature ID, baseline and candidate hashes, command or controlled steps, environment/tool versions, input/expected/observed output, exit code/warnings, duration and actual artifact/path when relevant. Redact sensitive details. Distinguish passed, failed, skipped/blocked/unverified and N/A. A successful exit code is necessary for many checks but not proof of the intended effect; verify acceptance. A flaky result cannot silently become PASS after repeated retries.

Track scope coverage separately from correctness and test coverage. A 100% line coverage statistic does not establish absence of bugs or real workflow success. Mark missing target, device, permissions or external service explicitly. Report what the user must run in an authorized environment to close the gap.
