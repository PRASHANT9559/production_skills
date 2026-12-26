# Domain pack O — Game development

**Activation:** Activate for games or interactive simulation. Related T021–T030,T033,T037,T043,T046,T051–T060,T071–T080,T094.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs O-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## O-01 — Gameplay

- **Inspect:** Inspect rules, state machines, inputs, scoring, inventory, collision, progression, save/load and win/loss paths.
- **Verify:** Play/test supported modes from start to completion, validate score/rules, pause/resume and boundary inputs.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## O-02 — Assets and UI

- **Inspect:** Review original/licensed asset provenance, resolution/loading, menus, gamepad/touch mappings, HUD and accessibility.
- **Verify:** Test on supported screens/controllers, verify asset availability and navigation and license records.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## O-03 — Performance

- **Inspect:** Inspect game loop, frame pacing, allocations, physics, audio resource lifecycle and scene transitions.
- **Verify:** Measure frame time, memory and sustained workload on target device; check deterministic rules when required.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## O-04 — Persistence and fairness

- **Inspect:** Trace save identity, cloud sync if present, purchases/entitlements, multiplayer fairness and disconnect behavior.
- **Verify:** Use test saves/accounts and safe simulated network conditions; verify no data loss or false success, document limitations.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
