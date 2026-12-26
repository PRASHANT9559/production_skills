# 05 — Global Quality Gate & Central Approval Gate

> **Orchestration Layer:** Mandatory release-gate logic and edit-approval barrier governing **all five packs**. Prev: [04_conflict_resolution.md](04_conflict_resolution.md) · Index: [../README.md](../README.md)

## 1. Central Mandatory Approval Gate (applies to ALL packs)

No pack — including `fullstack_verify/` (Steps 2 & 4) and `enterprise_structure/` (§11 split/move rules) — may modify application source, tests, configs, lockfiles, migrations, dependencies, directory layout, or production data unless **explicit user approval** exists for the current session and scope.

- **During `AUDIT_ONLY` / `LAUNCH_VERIFY`:** write only the audit report (and optional audit-only workspace artifacts, excluded from app coverage). After delivering the report, **STOP**.
- **Valid approval format:** explicit instruction naming scope, e.g., `APPROVED: F-0001, F-0004`, `APPROVED: P0 and P1`, or an explicit greenfield build/scaffold request specifying what to create.
- **Ambiguous approval:** ask for clarification before editing. Selecting `AUDIT_THEN_FIX` or pasting a review alone is **not** approval for unreviewed changes.
- **Post-approval change rules:**
  1. Confirm the repository snapshot has not drifted from the audited baseline (if it changed, re-inspect affected items first).
  2. Make minimal, reversible edits strictly limited to approved IDs/scope; no unrelated refactors, renames, dependency upgrades, or destructive migrations.
  3. Mark repaired items `FIXED_PENDING_VERIFY` until re-verified with actual before/after checks; upgrade to `VERIFIED_FIXED` only with matching evidence.
  4. Reopen regressions and deliver a concise change summary, verification results, residual risks, and rollback notes.

## 2. Unified Release Gate (no score alone earns readiness)

Assign **exactly one** verdict per audited snapshot. Evaluate rules **strictly in order 1 → 2 → 3 → 4 (first match wins)** so different agents produce the same verdict from the same evidence. Percentage scores are **supporting context only** — they never override blockers, failed critical checks, or material verification gaps.

| Order | Verdict | Deterministic rule (first match wins) |
| --- | --- | --- |
| **1** | **`NOT READY FOR PRODUCTION`** | Any open `P0`/`Critical` with severe/systemic core, security, cross-tenant, secret-leak, data-loss/corruption, or critical-rule impact **OR** unclear/architectural remediation; **OR** any applicable core gate (`L3`/`L4`/`L8`/`L13` or profile-equivalent critical check) is **`FAIL`**; **OR** strict layer score `< 70%` (when 13-layer verification is run); **OR** `UNVERIFIED`/`BLOCKED` gaps make even controlled testing unsafe. |
| **2** | **`READY AFTER CRITICAL FIXES`** | _Reached only if Rule 1 does not match._ One or more open `P0`/`Critical` findings exist, **AND** every open `P0` is localized (no architectural rewrite, concrete fix plan + verification test defined), no applicable core gate is `FAIL`, strict score `≥ 70%` (if run), and controlled testing is safe once those `P0`s are remedied. **NOT release or broad-beta approval.** |
| **3** | **`PRODUCTION READY`** | _Reached only if Rules 1 & 2 do not match (zero open `P0`)._ **ALL** must hold: (1) zero open `P1`/`High` (**all open `P1`/`High` block this verdict — no partial exceptions**); (2) **ALL** applicable critical/gate checks **`PASS`** (every applicable profile-critical gate, not only `L3/L4/L8/L13`, plus `CRITICAL_RULES` & real-data checks); (3) zero material `UNVERIFIED`/`BLOCKED` checks; (4) `100%` in-scope file coverage for full-repo audits (or explicitly scoped release boundary with no unreviewed critical paths); (5) strict layer score `≥ 90%` (when 13-layer verification is run — necessary, never sufficient); (6) remaining `P2`/`P3` risks documented. |
| **4** | **`READY FOR CONTROLLED TESTING`** _(maps to `BETA / SOFT-LAUNCH ONLY`)_ | _Fallback only when Rules 1, 2, and 3 do not match._ Zero open `P0`/`Critical` and no Rule 1 disqualifiers, **but** at least one Rule 3 condition is unmet (e.g., limited documented open `P1`/`High` without uncontrolled safety/data/tenant/secret risk, strict score `70–89%`, or bounded non-safety `UNVERIFIED` checks). Must state explicit test restrictions and upgrade conditions. |

### Key anti-loophole rule

If an app scores **12/13 (92.3%)** because `L12` (error tracking/logs) or `L9` (rate limiting on an exposed login API) or `L1` (release build) is `FAIL` or `UNVERIFIED`, it does **NOT** earn `PRODUCTION READY`. Score-only verdicts are explicitly forbidden across all packs.

## 3. Pre-delivery global self-audit checklist

Before returning any multi-pack audit or verification report, verify:

- [ ] Mode (`AUDIT_ONLY` / `LAUNCH_VERIFY` / `RESEARCH` / `DESIGN` / `BUILD_WITH_APPROVAL`) and environment policy recorded.
- [ ] Applicability matrix applied — no irrelevant cloud/CDN/scaling failures on offline-only apps, and no hard checks falsely marked `N/A`.
- [ ] Every confirmed finding passed the unified Evidence Gate ([03_unified_evidence_schema.md](03_unified_evidence_schema.md)) — real path, valid line range, **non-empty** verbatim redacted snippet.
- [ ] All findings deduplicated across packs with `source_ids[]` and `cross_tags` preserved.
- [ ] Confirmed counts exclude `INFERRED`, `ASSUMED`, `UNKNOWN`, `NEEDS_VERIFICATION`, and `BLOCKED`.
- [ ] Strict score shown as primary (numerator/denominator explicit); any `PARTIAL = 0.5` figure clearly labeled secondary.
- [ ] Verdict matches the strict gate table above — no score-only `PRODUCTION READY`.
- [ ] No secrets, tokens, passwords, private URLs, or personal data leaked in the report.
- [ ] Repository baseline checked — zero unauthorized source/config/lockfile changes in `AUDIT_ONLY` / `LAUNCH_VERIFY`.
- [ ] Report saved to agreed deliverable path, links valid, and agent **STOPs** for approval if fixes remain.
