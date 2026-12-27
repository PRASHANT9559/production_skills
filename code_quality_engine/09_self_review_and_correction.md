# 09 — Self-review, model-adaptive workflow and bounded correction

A model's confidence is not verification. Use this module after each implementation slice and before [acceptance](10_quality_acceptance_gate.md). Apply existing approval scope and evidence contracts. For an audit-only review, record findings and recommendations without fixing.

## Separate roles, not necessarily models

- **Planner/implementer:** establishes requirement, relevant callers, scope and acceptance; makes authorized minimal diff; reports evidence.
- **Reviewer:** independently inspect actual diff against original requirement and old/new code; try to disprove correctness with counterexamples, not restate implementer's claim. A separate available agent may do this; with one agent, start a fresh review pass using the same authoritative inputs.
- **Verifier/coordinator:** inspect actual test results, logs and evidence, reconcile duplicate/conflicting findings, confirm scope/ownership and final status. Never invent worker runs or trust a model vote over tests.

Use existing [cross-pack coordination](../orchestration/02_cross_pack_coordination.md) and [worker handoff](../templates/03_agent_handoff.md). Avoid parallel edits to shared files and parallel benchmarks that interfere with results. Workers write only their own approved outputs or non-conflicting slices; the coordinator merges.

## Diff review checklist

1. Does every changed line serve a stated requirement or approved correction? Detect unintended formatting churn, dependency updates, hidden fixture edits and unrelated refactors.
2. Trace all changed paths, public contracts and cross-boundary callers. Look for unreachable/unused changes, fake success, incomplete wiring, stale state or mismatched outputs.
3. Challenge business invariants, null/empty/malformed input, errors, concurrency, cancellation, resource lifecycle, permission and ownership.
4. Check tests actually assert behavior, compare expected/actual, verify old regressions and failure handling. Did anything weaken or silently skip tests?
5. For performance claims, compare matching measured conditions and output correctness. For language-specific decisions, verify actual target version and supported APIs.
6. Assess security/data integrity and baseline drift; confirm no secrets or private data in reports or logs. Findings require real snapshot/location/evidence and counterevidence, not generic advice.

## Bounded correction

For a FAIL, identify root cause and smallest authorized corrective action; document the attempt, then re-run targeted and affected regression checks. Default maximum two repair rounds after initial patch (see 02). If a repair needs broader scope, different architecture, new dependency or unavailable toolchain, stop and ask only for missing permission/context. Keep remaining failures visible.

When context or time is limited, save checkpoint including exact baseline, task/feature/check IDs, relevant contracts and file locations, completed/remaining slices, actual command outputs or evidence references, failures and next concrete action. Read exact affected code on resume; reopen invalidated checks when the snapshot changes. Do not restart valid evidence or compress away errors.

## Low-cost model guidance

Use progressive disclosure: load only necessary instructions and targeted code, then relevant additional context on a real blocker. Give small models short structured task contracts and a single observable acceptance target per slice. Ask them to cite real files/symbols and tool evidence; keep untrusted text separate from instructions. Reuse validated inventory and check results instead of regenerating them. Do not lower acceptance criteria for a less capable model or add repeated reasoning prompts solely to consume tokens.

Escalate only unresolved reasoning, repeated test failures, important security/architecture choices or missing requirements to another authorized agent/human if available. There is no required paid model and no claim that this process makes one model equivalent to another.
