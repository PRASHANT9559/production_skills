# 03 — Unified Evidence, Severity & Status Schema

> **Orchestration Layer:** Single canonical schema and mapping tables across all five packs so findings, scores, and counts are comparable and never silently distorted. Prev: [02_cross_pack_coordination.md](02_cross_pack_coordination.md) · Next: [04_conflict_resolution.md](04_conflict_resolution.md)

## 1. Canonical severity mapping

Every finding in a multi-pack run carries **one canonical severity (`P0–P3` + `INFO`)** and may preserve its source pack's native label as metadata.

| Canonical | `core/04` | `redteam_crash_audit/` | `fullstack_verify/` | Meaning / release impact |
| --- | --- | --- | --- | --- |
| **`P0`** | `P0` (Critical) | `Critical` | `CRITICAL` | Critical-rule violation; fabricated data presented as real; severe unauthorized access/cross-tenant breach; secret leak; direct money/data loss; no backup/recovery on stateful prod app; core startup crash or broken release build. **Blocks release.** |
| **`P1`** | `P1` (High) | `High` | `HIGH` | Serious security, correctness, data-integrity, or repeated crash defect with meaningful impact or limited workaround; unfinished production-connected mock; missing critical operational gate (e.g., auth/RLS/rate-limit/error-tracking gap on exposed app). **Blocks `PRODUCTION READY` while open (no partial P1 exceptions).** |
| **`P2`** | `P2` (Medium) | `Medium` | `MEDIUM` | Material but bounded performance, UX, maintainability, or non-critical workflow/structure issue. Documented with roadmap priority. |
| **`P3`** | `P3` (Low) | `Low` | `LOW` | Minor defect, naming/cleanup, or defense-in-depth hardening gap with limited impact. |
| **`INFO`** | Observation (non-scoring) | `Info` | Advisory note | Verified observation or optional improvement with no demonstrated defect or exploitability. Excluded from defect blocker counts. |

## 2. Canonical evidence status mapping

### Finding proof basis (how strongly a claim is supported)

| Canonical basis | `core/01,04` | `redteam_crash_audit/` | `research_reasoning/` | Allowed for confirmed count? |
| --- | --- | --- | --- | --- |
| **`VERIFIED_EXECUTED`** | `VERIFIED_EXECUTED` | `REPRODUCED` | `FACT` + `VERIFIED` (empirical) | **Yes** |
| **`VERIFIED_STATIC`** | `VERIFIED_STATIC` | `PROVEN_BY_CODE` | `FACT` + `VERIFIED` (source) | **Yes** (not for runtime-only claims) |
| **`VERIFIED_CONFIG`** | `VERIFIED_STATIC` (config) | `VERIFIED_CONFIGURATION` | `FACT` + `VERIFIED` (config) | **Yes** (config scope only) |
| **`INFERRED`** | `INFERRED` | `NEEDS_VERIFICATION` | `INFERENCE` / `PLAUSIBLE` / `SUPPORTED` | **No** — report separately |
| **`ASSUMED`** | `ASSUMED` | `NEEDS_VERIFICATION` | `ASSUMPTION` | **No** — report separately |
| **`UNKNOWN`** | `UNKNOWN` | `NEEDS_VERIFICATION` | `UNKNOWN` / `UNCERTAIN` | **No** — report separately |

### Check evaluation status (pass/fail ledger)

| Canonical check state | `core/04` | `redteam_crash_audit/` | `fullstack_verify/` | Score weight (strict) |
| --- | --- | --- | --- | --- |
| **`PASS`** | `PASS` | Verified no defect (in scope) | `PASS` | `1.0` |
| **`PARTIAL`** | Split into atomic checks (`PASS`/`FAIL`) or `FAIL` | Partially verified / bounded defect | `PARTIAL` | `0.0` strict (`0.5` secondary display only) |
| **`FAIL`** | `FAIL` | Confirmed defect | `FAIL` | `0.0` |
| **`UNVERIFIED`** | `UNVERIFIED` | `BLOCKED` / `NEEDS_VERIFICATION` | `UNVERIFIED` | `0.0` (counted in unverified share) |
| **`N/A`** | `N/A` | `NOT_APPLICABLE` | `N/A` | Excluded from denominator (reason mandatory) |

> **Never mix strict and partial-credit scores silently.** Any percentage displayed with `PARTIAL = 0.5` must be labeled *secondary partial-credit view* alongside the strict count (`PASS / applicable`).

## 3. Canonical finding record

Use one record per **distinct root cause** (deduplicated across packs). Keep all affected locations inside `locations[]`.

```yaml
id: F-0001                        # Canonical ID assigned by coordinator
source_ids: ["SEC-001", "L8-01"]  # Original IDs from contributing packs (preserved)
source_pack: redteam_crash_audit  # Primary owner pack
cross_tags:
  topics: ["T062"]                # core/modules topic IDs
  domain_packs: ["B", "S"]        # A-T domain packs
  layers: ["L4", "L8"]            # fullstack_verify layers
  modules: ["M2"]                 # redteam_crash_audit modules
title: "Clear, specific defect title"
severity: P1                      # P0 | P1 | P2 | P3 | INFO
native_severity: High             # Optional preserved label from source_pack
basis: VERIFIED_STATIC            # VERIFIED_EXECUTED | VERIFIED_STATIC | VERIFIED_CONFIG | INFERRED | ASSUMED | UNKNOWN
confidence: high                  # high | medium | low
evidence_gate: PASS               # PASS | FAIL | N/A (for conceptual research)
snapshot: "<git-sha-or-hash>"
locations:
  - file: "relative/path.ext"
    line_start: 10
    line_end: 18
    snippet: "<minimal verbatim redacted snippet>"
trace: "SOURCE -> PATH -> SINK (required for security/logic)"
trigger: "Exact input, state, request, or user step"
expected: "Rule, contract, or invariant"
actual: "Observed or code-proven behavior"
counterevidence_checked: "Guards, catches, validation, tests, server rules checked"
impact: "Concrete user/security/data/business impact"
missing_context: []               # Required if INFERRED/UNKNOWN
recommendation: "Minimal focused fix (NOT applied in AUDIT_ONLY)"
acceptance_test: "Specific verification step or regression test"
effort: S                         # S | M | L (relative)
status: OPEN                      # OPEN | NEEDS_VERIFICATION | APPROVED | FIXED_PENDING_VERIFY | VERIFIED_FIXED | ACCEPTED_RISK | REOPENED
```

## 4. Unified Evidence Gate (mandatory across all packs)

Before any finding enters **confirmed totals** (`VERIFIED_EXECUTED`, `VERIFIED_STATIC`, `VERIFIED_CONFIG`):

1. `file` exists in the audited `snapshot` (no invented paths, no unnormalized `..` traversal or external paths).
2. `line_start >= 1`, `line_end >= line_start`, and `line_end <= total_lines` (when line numbers apply).
3. `snippet` is **non-empty** (after trimming whitespace) and matches verbatim inside `file[line_start..line_end]` after whitespace normalization (sensitive values redacted only at display time, not fabricated).
4. For `VERIFIED_EXECUTED`, record the exact command/steps, environment, exit code, and sanitized observed output.
5. For security/crash/business-logic findings, `trigger` and `counterevidence_checked` are non-empty.
6. Any candidate failing items 1–5 **cannot** be reported as confirmed — reject it (log count) or downgrade to `INFERRED`/`UNKNOWN` (`NEEDS_VERIFICATION`) with explicit `missing_context`.
