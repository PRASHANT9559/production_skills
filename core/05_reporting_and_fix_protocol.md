# 05 — Reporting, quality gate and remediation

Write the full findings and audit summary to OUTPUT_FILE (default production_audit.md) using template 04. For large repos attach detailed ledgers as relative links; the report itself must contain conclusions, counts, individual critical/high findings and actionable roadmap, and point to every file/feature/check detail. No dumping source or secrets. Every listed section is required or explicitly N/A with justification. Do not merely print a chat summary.

## Required report sections

1 Executive summary; 2 project profile; 3 repository inventory/scope/coverage; 4 file-by-file review; 5 code quality; 6 architecture; 7 dead/duplicate code; 8 non-working functions; 9 non-working buttons; 10 incomplete workflows; 11 missing features; 12 fake/mock/demo data; 13 business logic and domain accuracy; 14 performance; 15 memory/resources; 16 UI/UX; 17 security; 18 privacy; 19 database/storage; 20 dependency audit; 21 stability/reliability; 22 platform compatibility; 23 build/compilation; 24 tests/verification; 25 technical debt; 26 quality scorecard; 27 complete findings register; 28 prioritized roadmap; 29 unknowns/scope limits; 30 final release verdict.

Include data authenticity details in section 12: source of truth, collection/provenance, identity (owner/entity/device/session/tenant), type (detected/estimated/cached/user-entered/default/derived/unavailable), restrictions and correct labels. Report every fixture occurrence and classification; legitimate tests are not defects. Feature sections include trigger→handler→validation→effect→state/storage→UI/output→recovery. Business logic/domain sections list verified calculations, incorrect/incomplete/missing ones and activated pack outcomes. Build/test section lists exact safe commands, outcome, warnings, failures, and what could not execute. Include file roles, reviewed ranges, statuses, fake data, functional/logic/performance/security findings and recommendations; group trivial paths only if each is still listed. Final report counts must reconcile with ledgers.

## Prioritized roadmap

Order by actual risk/dependencies: (1) P0 corrections, (2) fake/mock exposure, (3) data authenticity & identity, (4) calculation/domain correctness, (5) incomplete workflows/features, (6) performance/stability, (7) security/privacy (escalate urgent security to 1), (8) operability/documentation, (9) full re-verification. Every item: finding IDs, prerequisites, minimal corrective action, expected effect, relative effort, acceptance test and risk of regression. Avoid broad rewrites or speculative optimizations. Explain cost/complexity tradeoffs and feature suggestions separately.

## Final self-audit

- Inventory every assigned file, feature, topic and activated pack; disclose skipped/partial ranges and exclusions. Ensure no unowned task or unresolved cross-agent request is falsely called complete.
- All findings have snapshot-matched evidence, basis, severity, impact and actionable correction. Deduplicate; keep all affected locations. No fabricated line numbers, commands or results.
- All passes supported by required static/executed evidence. All percentages have numerator, denominator, weights where relevant, file coverage and unknown share; no P0 ignored.
- Check real data and identity all the way through presentation/export. Legitimate tests/fixtures remain distinguishable. Missing capabilities beyond advertised features are recommendations unless required.
- Confirm baseline/source/config/lockfiles not modified; inspect status/diff, note any pre-existing changes and generated audit artifacts. Do not revert user changes. No secret values, credentials, personal records or unauthorized network/production actions.
- Report path exists and is readable; relative ledger links resolve; verdict consistent with gates. If incomplete, save checkpoint and label provisional.

## Approval gate (mandatory)

After delivering report, STOP. No source changes. Ask for explicit approval, e.g. `APPROVED: F-0003, F-0007` or `APPROVED: P0 and P1` referring to the delivered baseline. If approval ambiguous, ask which findings and constraints. Approval for one finding does not authorize unrelated redesign or deployment. If snapshot changed, identify drift and reconfirm material scope changes.

After approval: record approved IDs, snapshot, planned files, dependency impacts, rollback strategy and acceptance checks. Make smallest reversible changes consistent with project conventions; retain behavior, fixture tests and data authenticity. No destructive migrations, production deployment, credential changes or unrelated dependency upgrades without separate authorization. Verify before/after with actual tests/commands under same conditions where possible; add meaningful regression tests. Mark FIXED_PENDING_VERIFY until verified; update affected file/feature/check ledgers and re-score only on consistent baseline. Reopen regressions, document unverified fixes and remaining risks, deliver change summary and rollback notes. Repeat approval cycle for further changes. See template 05.
