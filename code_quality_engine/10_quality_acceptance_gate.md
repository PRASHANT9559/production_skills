# 10 — Quality acceptance gate and evaluation protocol

This is a **change-level acceptance gate**, not another production readiness score or release policy. [Global quality gate](../orchestration/05_global_quality_gate.md) is the only source of truth for release verdicts. [Unified evidence schema](../orchestration/03_unified_evidence_schema.md) governs claims and findings. Audit-only cannot apply fixes even if a check passes.

## Gate for an authorized change

Define applicable checks before implementation and record which evidence is required. Use canonical PASS, FAIL, UNVERIFIED and N/A (document reason); split partial criteria or mark failing/unverified portions accurately. Use existing finding/check IDs, add only distinct checks.

| Check | PASS only if |
| --- | --- |
| Q01 Scope | Actual diff matches request/approved IDs; no unauthorized changes or drift |
| Q02 Correctness | Required behaviors and real effects match acceptance criteria |
| Q03 Integration | Required end-to-end paths/contracts verified, no inert controls or fake responses |
| Q04 Code quality | Project conventions, ownership, types and necessary boundary checks reviewed |
| Q05 Failure paths | Applicable invalid inputs, cancellation, cleanup, recovery and errors verified |
| Q06 Data and security | Data authenticity, permissions, ownership, privacy and integrity preserved |
| Q07 Regression | Original bug and affected working features pass meaningful tests |
| Q08 Resource budgets | Relevant size/latency/memory constraints checked; quantified improvement only measured |
| Q09 Compatibility | Required build/ABI/platform/storage contracts and migration constraints verified |
| Q10 Evidence | Actual observed results, commands, paths, baseline and limitations recorded with no secrets |

Evaluate actual diff and required evidence, not the model's explanation. If a required check FAILs, repair only approved scope or report blocker. If required runtime/platform/resource evidence is unavailable, keep UNVERIFIED and state prerequisites. Do not mark full acceptance or verified fix with a material verification gap. Mark repaired finding FIXED_PENDING_VERIFY until verified against matching baseline and tests, then VERIFIED_FIXED; reopen any introduced regression. Record N/A only for genuinely irrelevant checks, not difficult checks. Never turn off a failing test or weaken the acceptance criteria.

For an audit, report findings under existing modules, apply the canonical release gate, and STOP for approval. For an authorized build, conclude with task-level status (verified within tested scope, partial/unverified, or blocked), actual evidence and rollback notes; no blanket production-ready claim from change verification alone.

## Change summary template

- Request/approved IDs, execution mode, baseline and affected scope.
- Acceptance criteria and Q01–Q10 applicability, actual evidence and statuses.
- Actual changed files/symbols, rationale, contract impacts and preserved behavior.
- Commands/test cases actually run, environments, outcomes and artifacts.
- Measured baseline/candidate comparison only where applicable, including units, workload and conditions.
- Failed/unverified checks, known limitations, follow-up and rollback path.

## Evaluate whether this engine improves a coding model

This protocol defines how to run an optional benchmark; it does not ship a measured result or require a paid API. Use an authorized disposable repository/test environment and fixed model/tool versions.

1. Construct at least 20–30 representative implementation/fix tasks spanning code quality, workflow, data/logic, performance, native boundaries or reliability, including known-correct tasks to measure false positives. Use independent expected behavior, hidden or held-out tests, known baseline and task-specific limits; no real secrets or live targets. Keep test answers unavailable to the coding agent during execution.
2. Compare the same model on the same task with two arms: ordinary task prompt and existing project instructions (A), same prompt plus this engine's minimal routed files (B). If desired, compare another model in a separate arm using the same harness. Use clean identical snapshots, tool access, time/token budgets, dependency versions and environment. Randomize order/fresh sessions and repeat stochastic trials; never reuse prior solutions.
3. Independently score completed tasks against predetermined acceptance tests including regressions, actual effects, evidence validity and unauthorized changes. Check static quality with applicable project tools; count feature success only when required behavior is verified. Do not ask the same model to assign its own benchmark score.
4. Record input/output tokens when the provider exposes them (otherwise unavailable), elapsed time, number of repair attempts, measured cost, task acceptance, regressions, false positives, fabricated evidence and resources where relevant. Keep free access and provider pricing factual and distinguish zero cost from missing billing data.
5. Report per-task results and aggregate success = accepted tasks / applicable attempted tasks, regression rate with denominator, evidence error rate, precision/recall for audit detection tasks with ground truth, and cost/time per accepted task. Exclude only genuine N/A with counts/reasons; failures/unverified remain visible. Show variability, tested stacks, sample size and limits. Do not attribute improvement to the skill without controlled comparison.
6. Add a smaller regression suite for future skill changes. The existing [evals harness](../evals/README.md) validates structural hygiene and a narrow deterministic secret pre-scan; it does **not** execute this end-to-end coding benchmark. Keep evaluation notes and data in test scope, not runtime production paths.

The goal is verified quality and cost per accepted result, not maximizing length, token output, model confidence or an arbitrary 10/10 rating.
