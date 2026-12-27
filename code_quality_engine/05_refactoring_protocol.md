# 05 — Behavior-preserving refactoring

Refactoring improves internal structure, not product requirements. Use only in explicit implementation scope. Audit-only may diagnose and propose a plan but must never move, rename, delete or rewrite application code. See [core fix protocol](../core/05_reporting_and_fix_protocol.md) and [architecture audit](../modules/02_architecture.md).

## Refactor contract

- Record the defect/technical debt or approved task, exact baseline, affected symbols/files, callers, API/ABI, data format and user-visible behavior that must remain unchanged.
- Separate a real correctness fix (behavior intentionally changes according to a specified invariant) from a structural refactor (behavior must be preserved). Do not hide feature changes in a cleanup.
- Identify caller/registration uses including reflection, code generation, FFI, plugins, build features, conditional compilation and assets. A text search with no result is not sufficient proof a public API or callback is dead.
- Characterize current behavior with existing tests and narrow contract/regression tests. Existing known bugs are documented, not silently normalized as the desired behavior. Separate baseline test failures from introduced ones.

## Decision rules and safe transformations

| Symptom | Preferred action | Guard |
| --- | --- | --- |
| Repeated business logic | One authoritative implementation and typed inputs | Verify each call site's semantics and edge cases |
| Oversized function | Extract coherent operation with explicit contract | Preserve errors, order and side effects |
| Deep nesting | Guard clauses or explicit state transition | Preserve conditions, authorization and cleanup |
| Unclear ownership or coupling | Narrow interface or dependency boundary | No needless abstraction or service locator |
| God object or screen | Isolate domain state and genuine component responsibility | Follow project conventions and calibrated limits |
| Obsolete symbol | Remove only after reachability and variant verification | Preserve exported/reflective ABI or document approved break |
| Incompatible schema/API | Versioned migration and compatibility plan | Explicit approval and disposable migration tests |

Plan a sequence of small independently verifiable steps. Change imports/exports and references atomically with an authorized move. Keep generated output in sync through its approved generator rather than editing generated files manually. Never impose a generic layout, reformat the entire tree, upgrade unrelated dependencies or rewrite a working feature solely because a different pattern is fashionable.

## Verify and deliver

- Compare actual before/after behavior, including public contracts, errors, data ownership/storage, cancellation, ordering and side effects.
- Run focused regression and relevant broader tests, static analysis and supported build variants when authorized.
- Inspect actual diff for accidental moves, lost functionality, test changes, weakened security and unrelated files. Baseline existing failures remain visible.
- If a required behavior breaks, repair the authorized slice or report it blocked; do not revert unrelated work. If behavior cannot be verified, mark FIXED_PENDING_VERIFY rather than VERIFIED_FIXED.
- Report what, why, changed files, evidence, compatibility, remaining debt and rollback. Do not claim maintainability improvement purely from fewer lines/files; give concrete rationale.
