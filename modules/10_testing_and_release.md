# Module 10 — Testing, deployment and production readiness

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source.

## T091 — Unit testing quality

- **Inspect / detect:** Inspect assertions, test isolation, meaningful inputs, domain edge cases, test data and mocks; detect tests asserting constants or merely exercising code.
- **Verify / acceptance:** Run unit tests as available, examine failure paths, verify critical behavior assertions and coverage method. PASS if agreed critical/edge unit coverage and results satisfied.
- **Record / report:** Record command/results/coverage, weak tests, missing cases and isolated fixture legitimacy.

## T092 — Integration and end-to-end testing

- **Inspect / detect:** Inspect cross-component, database/FFI/network and full-product scenarios including real effects and failures.
- **Verify / acceptance:** Run safe integration/e2e tests on representative environments, verify outcomes and side effects. PASS if required contracts/workflows verified; mock-only cannot prove actual integration.
- **Record / report:** Report scenario/variant, executed vs unavailable results, gaps and needed environment.

## T093 — Regression testing

- **Inspect / detect:** Map past defects, high-risk features, migrations and changed areas to tests; review flaky/skipped tests.
- **Verify / acceptance:** Run regression suite where safe, compare with known baseline and reproduce failures. PASS if critical existing behavior preserved under tested scenarios.
- **Record / report:** List regressions and missing targeted tests, baseline and coverage limitations.

## T094 — Load, stress and benchmark testing

- **Inspect / detect:** Inspect benchmark methodology, realistic workloads, resource budgets, sample size and stress boundaries.
- **Verify / acceptance:** Execute authorized bounded workload in isolation, warmup/repeats, metrics and output correctness; report latency distribution/throughput/error rate where relevant. PASS against predefined targets.
- **Record / report:** Record reproducible environment, commands, inputs, sample count/variance, bottlenecks and test limits.

## T095 — Build and release configuration

- **Inspect / detect:** Inspect build scripts, variants, manifests, signing expectations, environment flags, package outputs and native linking.
- **Verify / acceptance:** Run safe debug/release build and package verification on declared targets when possible; inspect release for dev hooks/mocks/secrets. PASS when required artifact builds and is usable; signing absent is UNVERIFIED.
- **Record / report:** Report commands, exit states, warnings, artifacts, missing toolchains/signing and release blockers.

## T096 — Platform and device compatibility

- **Inspect / detect:** Inventory OS/browser/min versions, ABI/architecture, device capability, permissions and restricted APIs.
- **Verify / acceptance:** Test declared device/platform matrix or available emulators with stated limits, verify unsupported capability and fallback handling. PASS per tested required target only.
- **Record / report:** Record tested/untested combinations, platform restrictions and user-facing labels.

## T097 — CI/CD and deployment verification

- **Inspect / detect:** Inspect pipeline triggers, stages, artifacts, reproducibility, environments, secrets, migration, approvals/rollback and deployment configs.
- **Verify / acceptance:** Validate config and safe local/dry-run/test pipeline evidence; no production deployment. PASS when required pipeline/release steps and recovery verified in controlled scope.
- **Record / report:** Report failed/missing gates, environment drift, artifact provenance and rollback evidence.

## T098 — Documentation and license compliance

- **Inspect / detect:** Compare README, setup, requirements, API/user docs, changelog and OSS/asset/model licenses with actual code and distribution requirements.
- **Verify / acceptance:** Follow safe setup steps in isolated environment, check manifests/NOTICE/license sources and documented claims. PASS if docs accurate and applicable distribution obligations identified/satisfied; unresolved legal issues require review.
- **Record / report:** Report stale instructions, missing licenses/attribution and assumptions; not legal certification.

## T099 — Logging, monitoring and observability

- **Inspect / detect:** Inspect error reporting, structured logs, metrics, traces, health, alert hooks, debug logs, privacy and operational visibility (including offline apps).
- **Verify / acceptance:** Trigger safe representative error/health cases and verify actionable redacted evidence, bounded logs and opt-in/consent where needed. PASS if operations diagnosable without privacy breach.
- **Record / report:** Report missing signals, noisy/sensitive logs, retention/cost and remediation suitable for deployment model.

## T100 — Final production readiness assessment

- **Inspect / detect:** Review scope, critical requirements, file/feature/check ledgers, activated packs, findings, commands and deployment constraints.
- **Verify / acceptance:** Reconcile totals and evidence, compute strict completion and weighted scores per core 04, apply gates, verify report exists and baseline unchanged. This procedure is not an extra self-scoring atomic check.
- **Record / report:** Deliver exact release verdict, blocking findings, unknowns, limitations, prioritized roadmap and approval gate; never claim readiness based solely on percentages.
