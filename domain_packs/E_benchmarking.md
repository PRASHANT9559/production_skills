# Domain pack E — Measurement, benchmarking and scoring

**Activation:** Activate for benchmarking, hardware diagnostics, scoring, sensor-based measurements or telemetry claims. Related T031–T040,T043–T046,T094.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs E-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## E-01 — Authentic workload

- **Inspect:** Trace real hardware/API/workload and result pipeline; detect RNG, hardcoded scores, estimated or simulated data, unsupported API defaults.
- **Verify:** Execute workload and verify actual measured effect, identity/timestamp and unsupported/failed cases; no fabricated fallback score.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## E-02 — Method validity

- **Inspect:** Inspect timers, monotonic clock, calibration, warmup, sample size, percentile/outlier handling, units, variance and formula weights.
- **Verify:** Repeat benchmark with documented device, OS/build, power/charging/thermal/background conditions, dataset; record raw sanitized measurements and repeatability.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## E-03 — Overhead and comparability

- **Inspect:** Review the tool's measurement overhead, concurrent tests, thermal throttling and cross-device normalization.
- **Verify:** Compare controlled conditions where feasible; do not compare incompatible conditions or equate synthetic score to real-world claim.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## E-04 — Persistence

- **Inspect:** Trace result storage, history, export and environment identity; failed/partial tests must not be scored as success.
- **Verify:** Test restart, device/session switching and missing inputs; show detected/estimated/cached labels, stored units and correct score exclusions.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
