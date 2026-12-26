# Domain pack I — Desktop applications

**Activation:** Activate for Windows/macOS/Linux GUI/desktop distributions. Related T020,T022,T053,T054,T068,T078,T085,T095,T096.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs I-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## I-01 — Lifecycle and integration

- **Inspect:** Inspect window management, minimize/tray, close behavior, clipboard, system file associations, menus, multiple instances and local permissions.
- **Verify:** Exercise supported OS sessions, restart and cancellation with test files; check process/handle cleanup.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## I-02 — Responsiveness

- **Inspect:** Inspect UI thread blocking, native bindings, large files and drag/drop.
- **Verify:** Profile representative workload and render scaling/high-DPI/keyboard across available platforms.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## I-03 — Distribution

- **Inspect:** Inspect package format, installer/uninstaller, dependencies, updater/signing, architecture and configuration paths.
- **Verify:** Build/test installer safely in disposable environment; verify launch/upgrade/uninstall preserves user data as required, no unauthorized install.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## I-04 — Local privacy

- **Inspect:** Trace storage locations, logs, temp exports and network activity.
- **Verify:** Test local data ownership/permissions, offline claims and secure cleanup; disclose unsupported OS features.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
