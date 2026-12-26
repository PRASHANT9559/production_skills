# Module 03 — Functionality and workflow

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source.

## T021 — Non-working function detection

- **Inspect / detect:** Inventory public/private functions, handlers, callbacks, jobs, endpoints, native methods and exports; find stub/empty/no-op/constant returns and disabled paths.
- **Verify / acceptance:** Trace callers to actual operation, exercise representative valid/invalid inputs with observable effects, compare contract. PASS for fully implemented reachable required functions only.
- **Record / report:** List non-working/unused/missing/partial functions separately, path, caller, expected vs actual, required tests.

## T022 — Non-working button detection

- **Inspect / detect:** Inventory buttons, menus, tabs, gestures, toggles, shortcuts, links, form submissions, contextual actions and accessibility activation; inspect onClick/onTap bindings.
- **Verify / acceptance:** Exercise available UI states: trigger correct handler, validate, await effect, observe result/error/loading, check permissions and persistence. PASS only if essential real interaction verified; a toast/navigation alone may be insufficient.
- **Record / report:** List every broken, inert, decorative, duplicate, disabled-without-reason and disconnected control with screen/location and trigger trace.

## T023 — Incomplete workflow detection

- **Inspect / detect:** Find interrupted or missing stages, multi-screen processes, unfinished onboarding, undo/cancel, export/share and background work.
- **Verify / acceptance:** Exercise full path from entry to result and recovery, including lifecycle and failures. Verify irreversible side effects only in disposable test setup. PASS if all required stages and transitions complete consistently.
- **Record / report:** List broken stage, preceding/following stages, consequences and missing transition.

## T024 — Broken and disconnected logic

- **Inspect / detect:** Inspect handlers not registered, wrong callbacks, dispatch/event mismatch, state not updated, orphaned services and disconnected native bridge.
- **Verify / acceptance:** Compare call graph/events and runtime trace; verify end effects and observed state. PASS when intended wiring is proven and failures propagate.
- **Record / report:** Report exact break in execution path, module/owner, effect and repair acceptance.

## T025 — Partially implemented features

- **Inspect / detect:** Inspect TODO, disabled flags, only happy path, missing supported variants, unfinished persistence, export options and scaffolded screens.
- **Verify / acceptance:** Map requirements to passed acceptance criteria; exercise each advertised variant and failure mode. PASS only when all essential criteria satisfy evidence.
- **Record / report:** List what works, what is missing, partial feature status and dependencies; count zero in strict completion.

## T026 — Missing feature implementation

- **Inspect / detect:** Compare advertised features, required use cases, manifest capabilities and docs against inventory; detect absent handlers/flows and missing production essentials.
- **Verify / acceptance:** Resolve requirement authority, trace absence using searches plus architecture review. PASS if all required capabilities present; optional recommendations are separate.
- **Record / report:** Register missing required features in denominator, cite requirement and searched paths; recommend only justified additions.

## T027 — End-to-end workflow verification

- **Inspect / detect:** Map each feature trigger through validation, business logic, actual operation, output validation, storage/state, UI/API result, cleanup and failure paths.
- **Verify / acceptance:** Run authorized end-to-end tests using representative real inputs in isolated environment; verify actual output/side effects and repeatability. PASS only with required end-to-end evidence.
- **Record / report:** Per feature, show trace, tested scenarios, results, missing steps and unverified platforms.

## T028 — Incorrect function output

- **Inspect / detect:** Inspect output types, serialization, units, file contents, return codes, data transformations and errors.
- **Verify / acceptance:** Compare actual outputs with independent reference, contract/golden fixture or verified invariant; cover boundary inputs. PASS when result and error semantics match expected behavior.
- **Record / report:** Record input, expected/observed result, evidence, potential users impacted and regression cases.

## T029 — Fake success and silent failure

- **Inspect / detect:** Search success fixed returns, unconditional toast, ignored errors/promises, swallowed exceptions, default substitutes and skipped work counted as complete.
- **Verify / acceptance:** Induce safe failure/unsupported/timeout in test environment and observe status, logs, side effects, scores and rollback. PASS if no false success or fabricated result and error is actionable.
- **Record / report:** Classify silent failure vs real failure handling; escalate false real data according to core severity.

## T030 — Feature dependency and integration mapping

- **Inspect / detect:** Map feature prerequisites, shared state, dependencies between UI/API/native/storage/permissions, variant flags and background services.
- **Verify / acceptance:** Exercise dependencies unavailable, wrong order, restart, retry and duplicate triggers; compare contracts and graph. PASS if prerequisites enforced and failure is predictable.
- **Record / report:** Provide feature dependency table, blocked chains, ownership and cross-agent requests.
