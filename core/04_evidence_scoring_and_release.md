# 04 — Evidence, severity, scorecards and release gates

## Atomic check states

- PASS: acceptance criteria satisfied by required evidence; STATIC suffices only for static properties, EXECUTED required for runtime claims, tests, performance, compatibility or workflow effects where static evidence cannot prove them.
- FAIL: applicable check contradicted by evidence; link one or more findings.
- UNVERIFIED: missing/incomplete evidence, tool/device/permission absent, or unresolved conflict. Include next verification and blocker. Static suspicion can be a finding with INFERRED basis but cannot be runtime PASS.
- N/A: genuinely outside product scope, with reason. It is not a substitute for UNVERIFIED.

Checks have evidence type, snapshot, actual/expected result, path/symbol/line or command/log excerpt, relevant environment and timestamp. Separate observations from interpretations. Record exit status and result for each command, warnings/errors (redacted), elapsed time where measured, SDK/device/platform, inputs/config and artifact location. Do not equate successful exit with correct output; verify acceptance. Record only actually performed operations. For exact line references use current snapshot; if lines unavailable use symbol/path.

## Findings register format

- ID F-0001; short title; primary topic/pack; related topics, checks, feature IDs and affected files.
- Severity P0/P1/P2/P3; basis VERIFIED_STATIC / VERIFIED_EXECUTED / INFERRED / ASSUMED / UNKNOWN, confidence high/medium/low.
- Location path:line/range or symbol, expected vs observed, sanitized corroborating code/log evidence, exact reproducible steps if safe.
- Affected platform/variant and impact (users, security, data, correctness, resources), root cause vs symptom, prerequisites/limits.
- Specific minimal recommendation, acceptance criteria, regression tests/verification plan, dependencies, effort S/M/L (relative, not promised ETA).
- Status OPEN / NEEDS_VERIFICATION / APPROVED / FIXED_PENDING_VERIFY / VERIFIED_FIXED / ACCEPTED_RISK / REOPENED. In audit-only leave findings open or needs verification, unless prior accepted risk is documented.

Severity:
- P0 Critical: violates CRITICAL_RULE; fabricated/wrong data presented as real (not harmless fixture); core workflow broken/crashes; release/build blocked; serious security exposure, data loss/corruption, cross-tenant breach. Critical unresolved risk must block release.
- P1 High: serious accuracy, security, functional or reliability issue with limited blast radius/workaround. Production-connected unfinished mock is at least P1; P0 if presented as real data or violates critical rule.
- P2 Medium: material performance, maintainability, partial nonessential functionality or UX issue.
- P3 Low: minor cleanup, naming, small polish. Priority may consider dependencies/reach as well as severity; do not down-rank blockers to improve metrics.

## Score arithmetic

Freeze inventories/check catalog before evaluating; report revisions and rationale. Do not score based on file count, appearance, subjective quality, confidence or assumed completion. Each atomic check counts once in its metric; cross-reference rather than duplicate. Equal weight within a metric unless an explicit, documented predeclared weighting applies. Exclude N/A, show counts.

- File coverage = inspected / in-scope × 100. Zero denominator = N/A. List partial/skipped separately.
- Functional completion = FULLY_WORKING / total required or advertised inventoried features × 100. PARTIAL, NON_WORKING, MISSING, UNVERIFIED count zero toward strict full completion. Optional partial-credit view = (fully working + 0.5 × partial)/total × 100, explicitly label as secondary; never substitute it for strict score. State counts incl. unknowns.
- Each metric = PASS / (PASS + FAIL + UNVERIFIED) × 100. Verification share = (PASS + FAIL)/applicable ×100; unverified share = UNVERIFIED/applicable ×100. If denominator zero, metric N/A with reason. Show exact counts and rounding.
- Domain packs supplement, not inflate; assign each atomic check a primary metric and optional non-scoring cross-tags. Show every metric with applicability, evidence IDs, coverage and score.

### Twenty-metric mapping

Default primary topic groups (cross-cutting checks receive the closest one primary metric). Topic T100 is the final release assessment procedure, not a self-awarded check.

| Metric | Typical topics |
|---|---|
| M01 Code quality | T001–T006 |
| M02 Architecture quality | T011–T017,T019,T020 |
| M03 Maintainability | T007–T010 |
| M04 Feature completion | T025,T026 |
| M05 Functionality correctness | T021,T022,T024,T028,T029 |
| M06 Workflow completion | T023,T027,T030 |
| M07 Performance optimization | T033,T036,T037 |
| M08 Resource efficiency | T031,T032,T034,T035,T038–T040 |
| M09 Data authenticity | T041–T045 |
| M10 Business logic accuracy | T046–T050 |
| M11 UI/UX | T051–T060 |
| M12 Security | T061–T069 |
| M13 Privacy | T070 |
| M14 Reliability | T071–T080,T083–T085,T088 |
| M15 Scalability | T018,T081,T082,T089,T090 |
| M16 Platform compatibility | T086,T087,T096 |
| M17 Testing quality | T091–T094 |
| M18 Documentation quality | documentation/license checks in T098 |
| M19 Deployment readiness | T095,T097,T099 |
| M20 Overall production readiness | weighted aggregation below, not independent checks |

M04 metric measures feature-completion checks; strict feature completion percentage above is separate and MUST also appear. For e.g. T098 licensing, classify license release blockers appropriately and use M18 for documentation/license compliance checks. Record mapping per check; avoid duplication even if finding affects many metrics.

### Overall weighted score

Retain seven base dimensions: functional correctness 25 (M04/05/06/10/11), data authenticity 15 (M09), security 15 (M12/13), build & tests 15 (M16/17), stability & performance 10 (M07/08/14), operability 10 (M01/02/03/15/18/19), data integrity 10 (identity, lineage, constraints, consistency checks carved from applicable metrics for this dimension). For overall scoring assign each atomic check exactly one of these seven dimensions at catalog freeze; data-integrity checks belong exclusively to data integrity, not both. The metric mapping and dimension mapping are independent views, not double counting within the aggregate. Compute each dimension with the same PASS/applicable formula. Overall = sum(weight × dimension score)/sum(applicable weights); exclude N/A and renormalize. Any project-specific changes must be justified before scoring. Show dimension counts, weights, arithmetic, unverified share and file coverage. Do not hide failures behind averages.

## Release gate (exactly one verdict — evaluate in order 1 → 4, first match wins)

1. NOT READY FOR PRODUCTION: open P0 with core/security/data/critical-rule impact or substantial/unclear remediation; OR any applicable critical gate check FAIL; OR critical verification gap that makes controlled testing unsafe. (Checked FIRST.)
2. READY AFTER CRITICAL FIXES: only if rule 1 does not match — open P0 exists, every P0 is localized with a specific fix and verification plan, and controlled testing is safe once remedied; NOT release approval.
3. PRODUCTION READY: only if rules 1–2 do not match — zero open P0 AND zero open P1, full applicable critical workflows verified, all essential build/release/test checks executed and passing, 100% in-scope file coverage, no material UNVERIFIED checks, release constraints satisfied. Remaining P2/P3 risks documented. A score alone never grants this verdict.
4. READY FOR CONTROLLED TESTING: fallback when rules 1–3 do not match — zero open P0, limited documented open P1 or bounded non-safety gaps, relevant build/tests executed and safe for limited test use with explicit restrictions.

See `orchestration/05_global_quality_gate.md` for the unified cross-pack evaluation table (including 13-layer threshold mapping).

Incomplete audit or unavailable required verification cannot receive production ready. Choose NOT READY if evidence cannot support another verdict; explain gap rather than claiming defect. A real-data or security P0 cannot be waived by score or informal acceptance. Record conditions that would change verdict and residual risks. Readiness is an evidence-based assessment at a particular snapshot, not certification.
