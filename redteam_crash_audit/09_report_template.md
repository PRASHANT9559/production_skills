> **Red Team & Crash Audit Navigation:** Covers **Part 9** (Required `AUDIT_REPORT.md` structure & detailed finding/crash/security templates). Prev: [08_execution_workflow.md](08_execution_workflow.md) · Next: [10_remediation_and_quality_gate.md](10_remediation_and_quality_gate.md)

# PART 9 — Required report structure

Write this Markdown structure to `AUDIT_REPORT.md` and fill every field with actual evidence. Never leave placeholder rows masquerading as findings.

```md
# Flutter Application — Red Team, Functional & Crash Forensics Audit Report

## 1. Audit metadata
- Project and repository revision:
- Audit date:
- Category and classification evidence:
- Detected and tested platforms:
- Tool versions and environment:
- Authorization, scope and constraints:
- Repository policy constraints (e.g. build/test prohibited on restricted phone/Termux environment, if applicable):

## 2. Executive summary
- Confirmed distinct findings by severity and evidence status:
- Reproduced crashes vs code-proven uncaught failures:
- Other runtime errors, build failures and test failures (distinct types):
- Most important confirmed risks:
- Assessment limitations:

## 3. Project fingerprint and architecture
- Project types / stack / crown jewels / trust boundaries:
- Verified layers, packages, entry points and dependencies:
- Data/auth/trust boundaries and critical user journeys:
- Mermaid diagram based on actual architecture, if meaningful:

## 4. Audit coverage ledger
| Module / file or path group | Enumerated files | Reviewed | Partial / blocked | Exclusions and reasons |
| --- | ---: | ---: | --- | --- |
Provide a detailed file manifest or per-file appendix.
Do not use percentage coverage without a verified denominator.

## 5. Diagnostics and testing evidence
| Check | Exact command / method | Target | Exit code / observed result | Evidence / limitation |
| --- | --- | --- | --- | --- |

## 6. Confirmed findings summary
| ID | Severity | Status | Category | File:line | Affected workflow | Impact |
| --- | --- | --- | --- | --- | --- | --- |

## 7. Security and privacy findings
Use the detailed finding template for each confirmed finding.
If none: "No confirmed findings in the reviewed scope." Summarize coverage/limitations.

## 8. Crash and runtime failure forensics
Use the detailed crash record template. State whether each event was reproduced, code-proven, caught, fatal or non-fatal.
If no crash was reproduced, explicitly say so while separately reporting code-proven uncaught failures.
If none: "No confirmed findings in the reviewed scope."

## 9. Functional, business-logic and data findings
Use the detailed finding template. Include broken/incomplete UI actions and proven invariants.
If none: "No confirmed findings in the reviewed scope."

## 10. Build, native and dependency findings
Distinguish environment limitations from project defects.
If none: "No confirmed findings in the reviewed scope."

## 11. Performance, reliability, UI and maintainability findings
Separate measured evidence, proven inefficiency, visual/accessibility observations and recommendations.
If none: "No confirmed findings in the reviewed scope."

## 12. Attack chains (verified findings only)
For each chain: name, finding IDs, step-by-step, end impact, combined severity.
Use only verified finding IDs.

## 13. Domain-specific findings
Reference existing finding IDs; add new IDs only for distinct root causes.
Record activated modules and why (e.g. M1, M5, M8).
If none: "No confirmed findings in the reviewed scope."

## 14. Needs verification and blocked checks
| Candidate / check | Relevant source | Missing evidence | Safe validation next step |
| --- | --- | --- | --- |

## 15. Rejected candidates (transparency)
Count of candidates rejected by Evidence Gate / false-positive / verification checks: N
Briefly note recurring rejection reasons, without exposing sensitive data.

## 16. Remediation plan
| Priority | Finding IDs | File / component | Recommended fix | Regression acceptance criteria |
| --- | --- | --- | --- | --- |

## 17. Regression test plan
Positive, negative, boundary, lifecycle, offline, invalid input, permission, role/tenant isolation
and business-rule cases relevant to confirmed findings.
Separate existing tests from proposed tests.

## 18. Final assessment and residual risk
State exactly what was audited and what was not. Do not claim the app is secure,
crash-free, production-ready or certified solely from a limited review.

## Appendix — file coverage, commands and evidence
List actual first-party paths reviewed, blocked/excluded scope, redacted evidence references,
baseline/final source status if available.
```

## Detailed record for every confirmed finding

```md
### [ID] Clear, specific defect title
- **Severity:** Critical | High | Medium | Low | Info
- **Evidence status:** REPRODUCED | PROVEN_BY_CODE | VERIFIED_CONFIGURATION
- **Category / affected domain:** (verified mapping or "Unclassified")
- **Platform / build mode (if relevant):**
- **Exact location:** `relative/path.dart:START-END`
- **Affected symbols and call sites:**
- **Evidence:** minimal redacted code/configuration or actual test/log excerpt
  ```
  <verbatim snippet>
  ```
- **Trace (security/business findings):** SOURCE → PATH → SINK
- **Expected behavior:** supported by documented rule, type/contract or invariant
- **Actual behavior:** observed or conclusively established
- **Preconditions and reachable execution path:**
- **Trigger:** exact input/state/request/user steps
- **Root cause:**
- **Impact and affected scope:**
- **Counterevidence checked:** guards, catches, validation, tests, server rules, platform controls
- **Verification method:** local reproduction or code/configuration proof
- **Runtime verification outcome:** actual result or "Not executed"
- **Recommended correction:** focused suggested fix; do not apply automatically
- **Regression test:** concrete input/state, action, expected result
- **Limitations / severity rationale:**
```

For crash/runtime findings append:

```md
- **Event classification:** fatal_exception | uncaught_failure | caught_exception | build_failure | anr | freeze | os_kill | unknown
- **Likelihood:** ALWAYS | COMMON | EDGE | RELEASE_ONLY | DEVICE_SPECIFIC
- **Observed exception and real stack trace (if reproduced):**
- **First project-owned failing frame and traced cause:**
- **Reproduction scenario or code proof with specific values/conditions:**
- **Repeatability, observed process behavior and environment limitations:**
- **Suggested fix patch (not applied):**
- **Fix verification:** one-line or specific test
```

For security findings append:

```md
- **Trust boundary and violated security property:**
- **Reachability and role/ownership preconditions:**
- **Verified locally vs depends on server/platform enforcement:**
- **Redacted evidence and safe local regression assertion:**
```
