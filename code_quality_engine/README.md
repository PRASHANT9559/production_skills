# Code Quality Engineering Engine

A selective implementation and refactoring supplement for Production Skills. The original audit modules remain authoritative for identifying, scoring and reporting defects. This engine explains **how to produce and verify quality code**, not how to invent a new production verdict. It is model-neutral, works with free coding agents, and needs no hosted API or extra dependency.

## Entry and authorization

Start with the root [SKILL.md](../SKILL.md) and [global approval gate](../orchestration/05_global_quality_gate.md). Use existing modes, not a new execution mode:

- `AUDIT_ONLY` / `LAUNCH_VERIFY`: read source, inspect quality, suggest specific corrections and verification; never edit app source, tests, configs, dependencies, or layout. Stop at the chosen audit report. Use canonical existing check IDs/findings instead of duplicating them.
- `DESIGN`: produce a plan, acceptance criteria and trade-offs only unless the user explicitly authorized a scaffold scope. A planning request alone is not implementation permission.
- `BUILD_WITH_APPROVAL`: implement a directly requested feature or approved finding(s) only. Record the exact scope. No automatic fixes based on passing a score, no unrelated cleanup. Existing [remediation protocol](../core/05_reporting_and_fix_protocol.md) applies.

Restricted environments: follow [master router policy](../orchestration/01_master_router.md). If commands, devices, tools or dependencies are unavailable or prohibited, record UNVERIFIED/BLOCKED and needed prerequisites. Never install tools or contact services just to improve a score.

## Lean reading order

Load this index and the three common modules (01, 02, 10) for a normal nontrivial authorized implementation. Load 09 for the review pass, and other modules only when the task matches. Read only the matching subsection(s) of 07. Do not paste the whole engine or the original reference backups into every prompt.

| File | Activate for |
| --- | --- |
| [01 Quality standards](01_quality_standards.md) | All nontrivial engineering tasks |
| [02 Code generation protocol](02_code_generation_protocol.md) | Planning, implementation, bug correction |
| [03 Algorithm optimization](03_algorithm_optimization.md) | Search, parsing, processing, queries, computation and hot paths |
| [04 Memory and resource efficiency](04_memory_resource_efficiency.md) | Native, mobile, media, AI, offline and long-running jobs |
| [05 Refactoring protocol](05_refactoring_protocol.md) | Structural changes, dead/duplicate logic, debt |
| [06 Error handling](06_error_handling.md) | External inputs, file/network/DB boundaries, async/native work |
| [07 Language-specific rules](07_language_specific_rules.md) | Read only matched languages, frameworks and boundaries |
| [08 Test-driven development](08_test_driven_development.md) | New behavior, bug fixes, migrations and risky changes |
| [09 Self-review and correction](09_self_review_and_correction.md) | Before accepting any implementation |
| [10 Quality acceptance gate](10_quality_acceptance_gate.md) | Every changed slice; evaluation of the engine |

## Model-adaptive execution

For limited-context/fast models: split one requested outcome into bounded slices with a single acceptance objective; include exact relevant code and callers, interfaces, constraints, known tests, authorized paths and prior evidence. Prefer an existing tool result to a long paraphrase. Never drop an invariant to fit context. Ask for the missing file or checkpoint and continue rather than guessing. For a capable model, keep the same acceptance bar, but group related slices when safe.

The coordinator owns scope, file/check IDs, baseline and final merge. Optional workers may plan, implement separate non-conflicting authorized slices or review a diff; each must use the same baseline/evidence, unique output and ownership. See [cross-pack coordination](../orchestration/02_cross_pack_coordination.md). Single-agent tools execute these roles sequentially. No fake delegation or model-vote-as-evidence.

## Example task prompt

> Read the root SKILL.md and code_quality_engine/README.md. Classify my task and load only applicable modules. Keep my current stack, security, offline and resource constraints. Establish acceptance criteria, baseline, and the smallest authorized change before coding. Implement only my request/approved finding IDs, then review the actual diff, run authorized verification, and report evidence plus unresolved risks. If this is an audit rather than an explicit implementation request, stop at findings and do not edit source.

Use the normal project deliverable: the canonical audit report for audit-only, a concise change/verification summary for a build. No universal code-quality score or benchmark improvement is awarded solely because these instructions were loaded.
