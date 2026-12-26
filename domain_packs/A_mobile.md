# Domain pack A — Mobile / Android / iOS / cross-platform

**Activation:** Activate for mobile app, plugin, native bridge or mobile packaging. Related T020,T022,T031–T040,T053–T060,T068,T076,T078,T095,T096.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs A-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## A-01 — Lifecycle

- **Inspect:** Trace activity/scene/Flutter lifecycle, orientation, background, permission denial/revocation, process death and deep links.
- **Verify:** Exercise supported devices/emulators, suspend/restart test app and verify correct storage/session restoration and denial UX.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## A-02 — Main thread and resources

- **Inspect:** Inspect expensive work, native calls, frame budget, subscriptions, wake locks, background service limits and battery.
- **Verify:** Profile release-like app on representative low-end target; run idle/active workload and record CPU/RAM/frame/energy evidence when available.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## A-03 — Bridge and ABI

- **Inspect:** Review plugin registration, Flutter/RN/Kotlin/Swift bridges, ABI packaging, thread affinity, platform/vendor API restrictions.
- **Verify:** Build required ABIs and exercise real native operation; report unsupported/permission-restricted capabilities honestly.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## A-04 — Release and UI

- **Inspect:** Inspect signing, shrinker/obfuscation reflection/JNI rules, manifests, storage/scoped access, privacy declarations, store constraints, dark/light and text scaling.
- **Verify:** Validate release artifact on available device, launch core actions, verify asset integrity and no dev hooks. Do not publish.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
