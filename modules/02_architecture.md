# Module 02 — Software architecture

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source.

## T011 — Architecture quality and correctness

- **Inspect / detect:** Compare actual runtime components, boundaries and dependencies with requirements and architecture docs; inspect state and trust ownership.
- **Verify / acceptance:** Map key request/action flows and data/control boundaries, reconcile actual implementation and diagrams. PASS if architecture supports requirements and no material contradiction remains.
- **Record / report:** Document as-is architecture, mismatches, impacts and minimal proposed corrections.

## T012 — Folder and file structure

- **Inspect / detect:** Inspect feature/module layout, platform/native boundaries, manifests, tests, generated artifacts and naming; identify misplaced production logic.
- **Verify / acceptance:** Compare project conventions and build/module ownership; verify imports and portability. PASS when navigation/ownership are understandable and structure reflects actual boundaries.
- **Record / report:** Report confusing/duplicated folders and file ownership; do not impose a framework template.

## T013 — Separation of concerns

- **Inspect / detect:** Identify business rules in views/controllers, storage in UI, transport leaking into domain and platform specifics crossing boundaries.
- **Verify / acceptance:** Trace a feature from trigger to effect, map responsibilities; test independent domain logic where possible. PASS if separable concerns have clear interfaces and lifecycle handling.
- **Record / report:** List invasive coupling and concrete change/testing risks.

## T014 — Module independence and coupling

- **Inspect / detect:** Inspect dependency graph, shared global state, hidden singleton assumptions, imports and cross-feature effects.
- **Verify / acceptance:** Check whether modules can be independently built/tested/changed when expected; trace shared state consumers. PASS if coupling matches deliberate contracts and side effects are bounded.
- **Record / report:** Report dependency edges, hotspots, affected features and better contract direction.

## T015 — Circular dependency detection

- **Inspect / detect:** Check build graph, module imports, initialization cycles, service locator recursion and event feedback loops.
- **Verify / acceptance:** Use graph/manifest inspection, initialization trace or tests. PASS when there are no problematic cycles or documented safe cycles with stable behavior.
- **Record / report:** Record full cycle path and startup/build/runtime risk; propose break point.

## T016 — Design pattern validation

- **Inspect / detect:** Review documented/actual patterns: repository, state machine, adapter, factory, event bus, etc.; find misuse and unnecessary indirection.
- **Verify / acceptance:** Compare pattern to problem and lifecycle/error needs; test failure behavior. PASS when abstractions enforce contracts instead of hiding complexity.
- **Record / report:** Report pattern misuse, tradeoff, and simpler option if justified.

## T017 — Dependency injection

- **Inspect / detect:** Inspect construction, environment config, dependency scopes, service locators, singleton lifetime and test substitution.
- **Verify / acceptance:** Trace actual production graph, ensure test bindings cannot leak, verify initialization/disposal. PASS if dependencies resolve predictably with correct scope and no hidden production mocks.
- **Record / report:** Report miswired services, lifetime issues, incorrect bindings and test implications.

## T018 — Scalability and extensibility

- **Inspect / detect:** Identify expected workloads, growing datasets/features, concurrency limits, plugin contracts and bottleneck boundaries.
- **Verify / acceptance:** Compare realistic growth assumptions with load/capacity evidence; mark absent benchmarks UNVERIFIED. PASS when documented workload and extension needs are met.
- **Record / report:** Record capacity constraints and costs, realistic scaling path, avoid speculative distributed rewrite.

## T019 — Overengineering and underengineering

- **Inspect / detect:** Inspect layers, services, libraries and custom protocols against actual requirement size, reliability and budget.
- **Verify / acceptance:** Evaluate simpler alternatives and missing foundations using evidence. PASS when complexity and reliability controls match scope; not based on layer count.
- **Record / report:** Report unnecessary cost/maintenance or missing architecture controls with tradeoffs.

## T020 — Cross-language and FFI architecture

- **Inspect / detect:** Map Flutter/Rust/Kotlin/C/C++ or other bridges, ABI/version contracts, ownership, error conversion and async/thread behavior.
- **Verify / acceptance:** Inspect both ends and integration tests, build supported targets; verify lifecycle and safe memory ownership. PASS if contracts work in each supported variant; static inspection alone cannot prove integration.
- **Record / report:** Record mismatched signatures, copies, panic/exception boundaries, packaging and compatibility evidence; apply pack D.
