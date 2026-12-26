# Domain pack K — Offline-first / on-device

**Activation:** Activate for offline claims, local processing/storage or background sync. Related T031–T040,T044,T049,T070,T076,T078,T084,T088,T090.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs K-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## K-01 — Offline proof

- **Inspect:** Find every network client, CDN/model dependency, telemetry, remote config, ad/entitlement dependency and external fallback.
- **Verify:** Run fresh test launch and claimed offline workflows with network blocked; verify real local output and honest unavailable status.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## K-02 — Local data

- **Inspect:** Inspect local encrypted storage as required, data retention, migration, export/import, backup and identity.
- **Verify:** Test restart, corruption and recovery on disposable data; verify no unexpected remote transmission.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## K-03 — Resource adaptation

- **Inspect:** Review adaptive batch sizes, streaming, native FFI, model footprint, low-RAM detection and background idle strategy.
- **Verify:** Run representative low-end workload and measure memory/CPU/size/latency; no unverified speed/battery claims.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## K-04 — Sync when applicable

- **Inspect:** Inspect queued writes, conflict resolution, idempotency, reconnect, sync scope and stale cache labels.
- **Verify:** Exercise offline edits then reconnect with test data, conflict and identity changes; N/A if intentionally no sync.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
