# PRODUCTION AUDIT — [Project name]

Snapshot: [revision] | Date: [actual] | Mode: AUDIT_ONLY | Status: [COMPLETE or PROVISIONAL]

Replace every bracketed instruction with evidence-backed project findings or an explicit N/A/unverified reason. This is a report skeleton, not a result. Link detailed ledgers with relative paths. Use core 04 for arithmetic and core 05 for final self-audit.

## 01. Executive summary

[Fill: Snapshot, scope, strict functional completion, overall weighted score, coverage, verified/unverified shares, severity counts, real-data status, top blockers, verdict.]

## 02. Project profile

[Fill: Purpose, requirements, languages/versions, platform, actual architecture, stores/integrations, flags, active domain packs, assumptions and constraints.]

## 03. Repository inventory and scope

[Fill: Included/excluded paths/counts, coverage equation, skipped/partial files, baseline and method.]

## 04. File-by-file review

[Fill: List all in-scope paths or link complete coverage ledger. Role, inspected range/method, issues, implementation status OK/NEEDS WORK/BROKEN/UNUSED or unverified, evidence/finding IDs.]

## 05. Code quality

[Fill: T001–T010 checks, complexity, standards, maintainability evidence.]

## 06. Architecture

[Fill: Actual dependency/data flow, boundaries, FFI, scaling, coupling and deviations.]

## 07. Dead and duplicate code

[Fill: Reachability, unused symbols, duplicate logic, false positives and removal risks.]

## 08. Non-working functions

[Fill: Function/path, expected, actual, trigger/caller, effect, evidence and corrective acceptance.]

## 09. Non-working buttons and controls

[Fill: Screen/route, control, binding, actual effect and state, failure evidence.]

## 10. Incomplete workflows

[Fill: Feature trace trigger → validation → handler/logic → operation → effect → storage/state → response → cleanup/recovery; missing stage.]

## 11. Missing features

[Fill: Required/advertised absent features vs optional recommendations; feature counts and dependencies.]

## 12. Fake/mock/demo and real data authenticity

[Fill: All occurrences grouped by T041 category, production connectivity, claims source, identity, method, estimation/cache/availability labels, provenance and corrective action.]

## 13. Business logic and domain accuracy

[Fill: Formula/rule traces, known expected/actual, edge cases, all activated packs and results with links.]

## 14. Performance optimization

[Fill: Workloads, thresholds, measurements, timing/throughput, hot spots, actual vs estimated; optimization tradeoffs.]

## 15. Memory and resources

[Fill: Peak RAM, CPU/GPU, battery, size, background tasks, file/handle leaks, low-end/thermal conditions and verified/unverified measurements.]

## 16. UI/UX

[Fill: Screen states, navigation, responsive layout, accessibility, theme and localization tests.]

## 17. Security

[Fill: Trust boundaries, vulnerabilities, authorization, dependencies, permissions, control verification; redact secrets.]

## 18. Privacy

[Fill: Data collection, retention/deletion, consent, outbound/local processing and sensitive sinks.]

## 19. Database and storage

[Fill: Schema, migrations, transactions, ownership, queries/indexes, file integrity, backup/restore.]

## 20. Dependency audit

[Fill: Runtime/dev/transitive packages, necessity, license, pinning, compatibility, advisory evidence and limitation.]

## 21. Stability and reliability

[Fill: Crashes, concurrency, retry/cancel, offline, process death, recovery/soak evidence.]

## 22. Platform compatibility

[Fill: Target matrix; tested/unsupported/unverified, restrictions and actual artifact/device evidence.]

## 23. Build and compilation

[Fill: Commands, actual exit states, artifacts, warnings, failures, blocked environments.]

## 24. Testing and verification

[Fill: Unit/integration/E2E/regression/load results, coverage quality, test assertion and fixture caveats, unrun tests.]

## 25. Technical debt

[Fill: Debt register, impact, priority, owner, dependencies and estimated relative effort.]

## 26. Production quality scorecard

[Fill: M01–M19 metrics counts + M20 aggregate, seven-dimensional weights, strict feature completion, coverage and unknowns; show all arithmetic.]

| Metric ID / name | PASS | FAIL | UNVERIFIED | N/A | Score | Evidence / limitations |
|---|---:|---:|---:|---:|---:|---|

| Overall dimension | Weight | PASS | Applicable | Score | Weighted contribution |
|---|---:|---:|---:|---:|---:|

Show sums, denominators, renormalized weights and file coverage.

## 27. Complete findings register

[Fill: Canonical IDs sorted by severity; include evidence, confidence, impact, root cause, locations, recommendations, acceptance and effort; dedup map.]

| ID | Severity | Topic | Location | Basis / evidence | Impact | Recommendation | Acceptance test | Effort | Status |
|---|---|---|---|---|---|---|---|---|---|

## 28. Prioritized improvement roadmap

[Fill: Ordered risks and dependencies, finding IDs, minimal fix action, acceptance test and regression plan.]

## 29. Unverified items and audit limitations

[Fill: Unknown/unverified checks, paths, target variants, tool/device/credentials limitations, residual risk and next actions; no claims of completion unsupported by evidence.]

## 30. Final production release verdict

[Fill: Exactly one core 04 verdict with blocker evidence, remaining risk, necessary conditions to change and STOP pending explicit approval.]
