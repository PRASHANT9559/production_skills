> **Red Team & Crash Audit Navigation:** Covers **Part 10** (Remediation, regression test plan, quality gate, final response) and **Appendix** (Quick usage notes). Prev: [09_report_template.md](09_report_template.md) · Index: [README.md](README.md)

# PART 10 — Remediation, regression and quality gate

## 10.1 Remediation roadmap

| Priority | Finding IDs | File / component | Recommended fix | Regression acceptance criteria |
|---|---|---|---|---|
| Today — Critical/High quick wins | | | | |
| This week — Medium/core flows | | | | |
| Hardening backlog — Low/defense-in-depth | | | | |

Do not include unverified candidates as confirmed remediation items. Put `NEEDS_VERIFICATION` items in their own follow-up list.

## 10.2 Regression test plan

Cover, where relevant to confirmed findings:

- Positive path and expected success state.
- Negative/boundary inputs: null, empty, malformed, oversized, negative numbers, duplicate actions, invalid IDs.
- Lifecycle: cold start, resume/background, dispose during async work, navigation after await.
- Offline/online transitions, timeout, retry, 401/refresh, partial response.
- Permission denial/revocation and platform availability.
- Role/ownership/tenant isolation: user A cannot access user B's object; branch A cannot access branch B's data.
- Business invariants: fee totals, payment idempotency, reward/coupon limits, attempt limits, certificate/record integrity.
- Release-only checks in an authorized environment: manifest permissions, R8 keep rules, ABI packaging.

Separate **existing tests** from **proposed tests**.

## 10.3 Final quality gate

Before returning the report, verify:

- [ ] Actual repository source was inspected; scope and category are grounded in code.
- [ ] Every confirmed finding has precise source evidence and a distinct root cause.
- [ ] Evidence Gate / manual exact-match check passed for every finding.
- [ ] Reproduced failures include actual recorded output and execution conditions.
- [ ] Code-proven cases are not described as observed crashes.
- [ ] Suspected issues and blocked checks are clearly separate from confirmed totals.
- [ ] No invented citations, CVEs, benchmarks, logs, line numbers, dependencies or tool results.
- [ ] Every relevant domain and detected platform is checked or marked blocked/not applicable.
- [ ] No real secrets, user/customer data or unsafe external testing instructions are included.
- [ ] Repository policy and audit-only source-integrity constraints were respected.
- [ ] Findings, summary, severity counts, coverage ledger and remediation references agree.
- [ ] Report exists as the final consolidated `AUDIT_REPORT.md`, or a clearly disclosed fallback is provided.

## 10.4 Final response to the user

After completing the real audit, state concisely:

- Whether the report was saved and its exact path.
- Confirmed issue totals by severity, using actual report counts.
- Reproduced crash count and code-proven uncaught failure count separately.
- Top confirmed risks and the most important blocked/unverified areas.
- Any checks not performed (including policy-blocked build/test commands) and whether any source changes were made.

---

# Appendix — Quick usage notes

1. **Full agent audit:** give the agent this whole file, the repository path and user authorization. Require `AUDIT_REPORT.md` and forbid source edits.
2. **Crash-focused audit:** supply `adb logcat -b crash` / `flutter run` stack trace as `crashLog`; otherwise apply Part 6 static checks.
3. **Release-only crash:** check main `AndroidManifest.xml` INTERNET permission, R8/ProGuard keep rules and ABI packaging first.
4. **Small local model:** use Part 7 JSON prompts with constrained decoding/grammar and temperature 0.0–0.2. Run Part 3 prescan deterministically. Always keep the Evidence Gate on.
5. **New project type:** add one module to Part 5 (crown jewels + abuse cases); the rest of the pipeline stays valid.
6. **Never** weaken TLS, disable auth/security controls, use real credentials, touch production systems, execute SQL/migrations, install packages or run forbidden commands on a restricted device.
7. **NextGen/Termux reminder (when running in a restricted phone/Termux environment):** code review and report writing only. Any `flutter`/`dart`/Gradle/npm/pub command is `BLOCKED` — report it honestly instead of running it.

**Start with repository discovery now. Read actual source before drawing conclusions. The goal is a defensible, actionable `AUDIT_REPORT.md`, not an impressive but unverified list of bugs.**
