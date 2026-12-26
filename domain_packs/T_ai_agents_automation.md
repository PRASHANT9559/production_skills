# Domain pack T — AI agents and automation systems

**Activation:** Activate for AI coding agents, orchestration, scheduled jobs, tool calling and agentic workflows. Related T023,T029,T030,T061,T068,T070,T072–T078,T099.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs T-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## T-01 — Execution contract

- **Inspect:** Inspect task scheduler, tool schemas, tool result validation, agent state, task dependencies, authorization and bounded budgets.
- **Verify:** Run authorized test tool calls and failure/timeout/cancel scenarios; verify real effects, no fake completed task or silent fallback.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## T-02 — Agent boundaries

- **Inspect:** Review prompt/data separation, untrusted tool results, permissions, confirmation, secret handling and delegated access.
- **Verify:** Test benign injected instructions and denied tool requests in sandbox; verify authority is not inherited from untrusted data.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## T-03 — Multi-agent and resume

- **Inspect:** Inspect ownership conflicts, shared files/locks, task dedup, checkpoints, snapshot/version identity and reconciliation.
- **Verify:** Exercise interrupted task, duplicate assignment, conflicting results, retry and restart; verify exactly-once or explicit idempotency semantics.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## T-04 — Quality and observability

- **Inspect:** Review evaluation, provenance, action logs, human approval, cost/token caps and privacy; don't equate model self-report with evidence.
- **Verify:** Use representative tasks and independent validation of actual output; record latency/cost when measured, false success, unverified external effects and limitations.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
