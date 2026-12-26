# Domain pack R — Libraries, SDKs and frameworks

**Activation:** Activate when code is distributed for integration by other developers. Related T003,T011–T020,T067,T087,T091,T095,T098.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs R-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## R-01 — Public API

- **Inspect:** Inventory exported types/functions and examples, semver/deprecation, error contracts, thread safety and resource ownership.
- **Verify:** Compile example consumers and test public APIs, bad inputs and compatibility promises; verify examples actually call implementation.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## R-02 — Packaging

- **Inspect:** Inspect manifest, feature flags, native binaries, transitive dependencies, generated bindings and licenses.
- **Verify:** Build/test package in controlled consumer fixture across supported versions/targets; verify no accidental dev/test assets.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## R-03 — Backwards compatibility

- **Inspect:** Review API/ABI changes, serialization compatibility, migration guidance and versioning.
- **Verify:** Run contract tests against supported versions if available; document breaking changes and untested surfaces.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## R-04 — Maintenance

- **Inspect:** Inspect documentation accuracy, minimal dependencies, security response and test matrix.
- **Verify:** Follow safe examples and test cleanup/error paths, confirm correct version/provenance; no publish.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
