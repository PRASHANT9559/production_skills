# 01 — Quality standards and decision criteria

Read [engine index](README.md), [canonical approval gate](../orchestration/05_global_quality_gate.md) and applicable project conventions. Audit topics T001–T010 remain in [module 01](../modules/01_code_quality.md); reference their check IDs instead of creating duplicate audit counts. The following criteria guide actual design and implementation.

## Establish project-specific acceptance

Identify product requirements, supported platforms, baseline behavior, architecture, naming, error conventions, toolchain/version policy, compatibility and resource budgets from actual files/tests or explicit user instructions. Record assumptions; do not guess business rules. Define expected inputs, outputs, observable side effects, failure modes and acceptance checks before touching code. Distinguish mandatory constraints, conventions and preferences.

| Quality attribute | Required practice | Evidence of acceptance |
| --- | --- | --- |
| Correctness | Implement actual behavior and preserve documented invariants | Contract tests or independently verified expected/actual outputs |
| Simplicity | Small cohesive changes; abstractions justified by repeated behavior or boundary | Diff and caller review; no unnecessary layers |
| Readability | Intentional names, focused responsibilities, meaningful types and comments on why | Relevant static review plus existing lint checks |
| Maintainability | Clear ownership, dependencies and testable units | Inspect boundaries and regression tests |
| Safety | Validate untrusted input, ownership, failure paths and permissions | Negative tests and checked guards |
| Data authenticity | No fabricated real results, success, device data or cached values mislabeled | Source-to-effect trace and observed outputs |
| Reliability | Bound work and support relevant cleanup, recovery and cancellation | Failure and repeat-run checks |
| Performance | Choose justified algorithms and resource usage | Workload comparison or explicitly unverified budget |
| Compatibility | Preserve required contracts, supported platform variants and stored data | Contract/migration/target checks |
| Testability | Assertions validate real effects and domain rules | Failing-before/fixed-after test where appropriate |

## Clean code mechanics

- Use strong, meaningful domain types, explicit nullable/optional cases, exhaustive state transitions and unambiguous units. Do not replace type safety with dynamic casts or global mutable state without necessity.
- Keep functions focused on a coherent operation, with explicit dependencies and predictable errors. Use early validation/returns where they clarify intent. Avoid hiding important behavior in utility blobs.
- Separate domain logic from presentation and infrastructure according to actual project design; keep data source adapters at boundaries. Ensure UI state is a truthful reflection of the actual result.
- Extract shared logic only when semantics and change ownership genuinely match. Similar text is not always the same business rule. Prefer simple code over speculative abstractions or premature micro-optimization.
- Use existing linter, formatter and file/layout conventions. [Enterprise limits](../enterprise_structure/04_hard_limits_and_quality.md) are calibrated guidance unless explicitly adopted; do not split cohesive code just to satisfy line count.
- Comments explain non-obvious invariants, side effects, compatibility and trade-offs. Remove misleading comments only within scope. Never add filler documentation to appear complete.
- Use existing libraries/tools first; a new package, network call, database, framework, dependency or server requires a concrete need and authorization. Respect offline-only and existing language/runtime constraints.
- Legitimate fixtures, mock dependencies in isolated tests, feature flags and reference constants are allowed. Production workflows must never present simulated output as real data.

## Handling trade-offs

Prefer correctness and data safety first, then reliability, readability and efficiency. Resolve tension with explicit requirements and observed evidence; a faster but incorrect feature fails. Avoid sweeping rewrites, unsafe optimization, test deletion, warning suppression or broad error catch to hide defects. If a requested change conflicts with an existing contract or scope, explain the trade-off and ask only the minimal relevant question.

Report discovered defects using the canonical evidence schema, not a new severity scheme. Mark unavailable execution UNVERIFIED. No pass or readiness claim is earned by formatting, complexity reduction or a model's confidence alone.
