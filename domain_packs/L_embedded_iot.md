# Domain pack L — Embedded systems and IoT

**Activation:** Activate for MCUs, firmware, sensors, drivers and hardware interfaces. Related T031–T040,T044,T045,T068,T074,T079,T095,T096.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs L-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## L-01 — Hardware contracts

- **Inspect:** Inspect board/SoC variants, pin mapping, datasheet requirements, sensor ranges, units, drivers and calibration.
- **Verify:** Verify with simulation/owned safe test hardware and known reference inputs; no unsafe physical actuation; missing bench evidence UNVERIFIED.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## L-02 — Realtime and resources

- **Inspect:** Review interrupt handlers, watchdog, timing deadlines, buffers, RTOS concurrency, memory/power budgets.
- **Verify:** Measure safe workload timing, reset behavior and resource limits using approved setup; no unsupported hardware assumptions.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## L-03 — Communication and update

- **Inspect:** Review framing/checksum, reconnect, provisioning, auth, firmware integrity, version compatibility and rollback.
- **Verify:** Test controlled malformed input/drop/reconnect and recovery in isolated hardware/simulator; never flash real devices without approval.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## L-04 — Failure safety

- **Inspect:** Inspect power loss, sensor unavailable/invalid, safe default state and fault containment.
- **Verify:** Verify non-destructive simulation or authorized bench tests; document material safety gaps, not a device safety certification.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
