# Domain pack D — Native systems / Rust / C / C++ / Go

**Activation:** Activate for native libs, systems code, FFI/JNI, cargo/CMake or hardware APIs. Related T020,T031–T040,T061,T065,T067,T072,T073,T095,T096.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs D-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## D-01 — Memory safety

- **Inspect:** Inspect unsafe blocks/invariants, pointer bounds, ownership/lifetimes, allocator symmetry, use-after-free, overflow, undefined behavior and panics/exceptions across FFI.
- **Verify:** Run safe static checks and relevant unit/FFI tests or sanitizers on disposable workloads; document tool limitations; volatile pointers and foreign inputs require explicit validation.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## D-02 — ABI and bridging

- **Inspect:** Compare generated/handwritten C ABI, JNI/platform bridge, struct layout/alignment, encoding, callbacks, error codes and async thread ownership.
- **Verify:** Build/link supported architecture targets; test actual cross-language calls, repeated allocation/free, cancellation and invalid inputs.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## D-03 — Concurrency

- **Inspect:** Review locks/order, atomics, Send/Sync or equivalent, async runtime and blocking, pool and task lifetime.
- **Verify:** Use appropriate safe race/deadlock checks; controlled parallel tests, cleanup and error propagation; report actual coverage.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## D-04 — Binary and dependencies

- **Inspect:** Review cargo features, CMake config, compiler flags, native library distribution, licensing and binary size.
- **Verify:** Check existing read-only lint/build configuration (e.g. clippy without fix), release artifacts, architecture variants and cross-compilation evidence.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
