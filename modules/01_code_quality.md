# Module 01 — Code quality and maintainability

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source. For detailed design, implementation, refactoring or targeted quality-improvement guidance, selectively read [Code Quality Engineering Engine](../code_quality_engine/README.md). It supplements T001–T010 without creating duplicate checks; this audit module remains read-only and fixes require explicitly authorized scope.

## T001 — Code quality analysis

- **Inspect / detect:** Inspect every in-scope source file, symbols, error paths, naming, types and lint configuration; distinguish generated/vendor code.
- **Verify / acceptance:** Run read-only lint/static analysis under the existing rules; manually inspect representative findings and all core paths. PASS when applicable correctness/style checks satisfy documented conventions; not merely when linter exits zero.
- **Record / report:** List violations by path/symbol, severity, root cause and minimal corrections; report tooling gaps and affected code.

## T002 — Clean code principles

- **Inspect / detect:** Review intent-revealing names, focused functions, explicit invariants, meaningful comments and consistency. Look for misleading abstractions or deeply nested branches.
- **Verify / acceptance:** Trace callers and compare intent to implementation; check whether a small change can be isolated and tested. PASS when the code is understandable and responsibilities/invariants are clear for the actual complexity.
- **Record / report:** Record confusing interfaces or control flow with example risk and focused refactor.

## T003 — Coding standards and best practices

- **Inspect / detect:** Identify project language conventions, formatter/lint rules, safe idioms, error handling and established project patterns.
- **Verify / acceptance:** Run check-only formatter/linter when safe, review language-specific unsafe/exception paths. PASS when the relevant agreed standards are met or a justified exception is documented.
- **Record / report:** Separate formatting from correctness and avoid auto-fixing; cite rule, location and risk.

## T004 — SOLID principles verification

- **Inspect / detect:** Review classes/interfaces/modules for responsibility, extension points, substitution, segregated contracts and dependency direction where applicable; avoid forcing OOP principles onto procedural code.
- **Verify / acceptance:** Trace implementations and contract callers; test substitutability/invariant preservation when relevant. PASS when boundaries serve real change and contract needs without unnecessary abstraction.
- **Record / report:** Record specific violation and impact, or N/A for irrelevant principle; propose smallest useful boundary change.

## T005 — DRY, KISS and YAGNI

- **Inspect / detect:** Find repeated business rules, unnecessary layers, speculative extensibility, overlong paths and unused experimental features.
- **Verify / acceptance:** Compare duplicated branches and behavior; verify whether abstraction actually reduces risk. PASS when authoritative rules are centralized where appropriate and complexity serves known requirements.
- **Record / report:** Report duplication or excess complexity with associated maintenance/change cost; distinguish legitimate repetition.

## T006 — Duplicate code and logic detection

- **Inspect / detect:** Search repeated functions, validators, constants, UI widgets, copy-paste branches and language-bridge duplicates.
- **Verify / acceptance:** Compare actual semantics, callers, tests and divergences; do not equate similar text with duplicate logic. PASS when remaining duplication is deliberate and inconsistent behavior absent.
- **Record / report:** Report related locations, canonical rule and divergence risk; suggest consolidation only if beneficial.

## T007 — Dead and unreachable code

- **Inspect / detect:** Inventory code not reached from entrypoints, compile-time flags, impossible branches, obsolete routes and commented-out production blocks.
- **Verify / acceptance:** Follow static refs including reflection, dynamic registration, native exports and feature flags; use coverage/trace where safe. PASS when no unexplained dead production paths remain.
- **Record / report:** Identify reachability evidence and removal risk; never delete code during audit.

## T008 — Unused functions, classes and variables

- **Inspect / detect:** Check unused imports, private symbols, exported interfaces, assets, listeners and dependencies; distinguish framework registration.
- **Verify / acceptance:** Use analyzer plus build variants and caller searches; verify dynamically referenced exports. PASS when unused elements are justified or absent.
- **Record / report:** List unused symbols and variant scope, likely savings, and verification needed before deletion.

## T009 — Code complexity and cognitive complexity

- **Inspect / detect:** Identify long functions, nesting, excessive branching, state combinations, complex queries and risky control flow.
- **Verify / acceptance:** Measure available complexity metrics and inspect critical cases; compare against project thresholds or state baseline. PASS when critical complexity is understood, appropriately tested and within justified limits.
- **Record / report:** Report measured values/thresholds or unverified metrics, hotspots and targeted simplification.

## T010 — Technical debt and code smells

- **Inspect / detect:** Inspect TODO/FIXME/HACK, temporary fallbacks, repeated defect patterns, incompatible interfaces, overly generic objects and unowned modules.
- **Verify / acceptance:** Trace whether debt affects current users/maintenance, confirm linked issue or owner, and separate urgent correctness from cleanup. PASS when debt is documented, bounded and not a blocker.
- **Record / report:** Create debt register with impact, priority, dependencies, effort and regression risk.
