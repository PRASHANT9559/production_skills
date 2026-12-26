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

Assign **exactly one** verdict per audited snapshot. Percentage scores are **supporting context only** — they never override blockers, failed critical checks, or material verification gaps.

| Verdict | Mandatory criteria (ALL must hold) |
| --- | --- |
| **`PRODUCTION READY`** | (1) Zero open `P0`/`Critical` **and** zero open release-blocking `P1`/`High` findings.<br/>(2) **ALL** applicable critical/gate checks **`PASS`** — not only `L3/L4/L8/L13`, every applicable gate check for the active profile (e.g., `L1`/`L3`/`L5`/`L7`/`L8`/`L12`/`L13` for offline-only apps, `L1–L5`/`L7–L9`/`L12`/`L13` for exposed web/API apps, plus `CRITICAL_RULES` and real-data authenticity checks).<br/>(3) **Zero** material `UNVERIFIED` / `BLOCKED` checks (missing runtime tests, release-build verification, RLS tests, or backup restore drill prevent this verdict).<br/>(4) `100%` in-scope file coverage for full-repo audits (or explicitly scoped release boundary with no unreviewed critical paths).<br/>(5) Strict readiness/layer score `≥ 90%` (where 13-layer verification is run) — **necessary but never sufficient**.<br/>(6) Remaining `P2`/`P3` risks documented with owners/follow-up. |
| **`READY FOR CONTROLLED TESTING`** _(maps to `BETA / SOFT-LAUNCH ONLY`)_ | Zero open `P0`/`Critical`; limited, explicitly bounded `P1`/`High` or `UNVERIFIED` gaps that do **not** create uncontrolled data-loss, cross-tenant, secret-leak, or severe-safety risk; core build/tests verified for the target test group with explicit restrictions. Strict layer score typically `70–89%` (or `≥ 90%` if a non-blocker gap or non-critical `UNVERIFIED` item prevents `PRODUCTION READY`). |
| **`READY AFTER CRITICAL FIXES`** | Open `P0`/`Critical` exists, **but** each blocker is localized with a concrete fix plan and verification test; **NOT** approved for release or broad beta until remedied and re-verified. |
| **`NOT READY FOR PRODUCTION`** | Open `P0`/`Critical` with severe core/security/data/critical-rule impact or unclear remediation, **OR** any applicable core gate (`L3`/`L4`/`L8`/`L13` or equivalent critical check) is `FAIL`, **OR** strict layer score `< 70%`, **OR** verification gaps make even controlled testing unsafe. |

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
