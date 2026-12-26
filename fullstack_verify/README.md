# Full-Stack Production Verify Pack (Modular)

Modular split of [`verify-SKILL.md`](../reference/fullstack_verify_original.md) (`fullstack-production-verify`), packaged in this repository as an optional **13-layer launch verification pack** covering Frontend/Client, APIs, Database, Auth, Hosting/Release, Cloud, CI/CD, Security/RLS, Rate Limiting, Caching/CDN, Load Balancing/Scaling, Error Tracking/Logs, and Availability/Recovery.

> **Mode & approval gate (read first):** All packs in this repository obey [`../orchestration/05_global_quality_gate.md`](../orchestration/05_global_quality_gate.md). During `AUDIT_ONLY` or `LAUNCH_VERIFY` runs (without explicit approval to edit code), **Step 2 (BUILD) and Step 4 (Fix loop) are disabled** — run Intake → Layer Plan (using [`../orchestration/01_master_router.md`](../orchestration/01_master_router.md) applicability matrix) → Verify → Report, then STOP.

## Quick start (by target)

- **Web (`web`):** read [01_workflow_and_scoring.md](01_workflow_and_scoring.md) + [02_web_verify_prompts.md](02_web_verify_prompts.md) + [04_report_template.md](04_report_template.md).
- **App (`app` — Flutter, Kotlin/Android, iOS, RN, desktop):** read [01_workflow_and_scoring.md](01_workflow_and_scoring.md) + [03_app_verify_prompts.md](03_app_verify_prompts.md) (+ shared server checks from `02` for L2–L4, L8–L13) + [04_report_template.md](04_report_template.md).
- **Both (`both`):** load `01`, `02`, `03`, and `04`; verify shared backend layers (L2–L4, L8–L13 server side) once and cross-reference.

## File routing table

| File | Original part | Purpose | When to load |
| --- | --- | --- | --- |
| [01_workflow_and_scoring.md](01_workflow_and_scoring.md) | Intro, Metadata | 13 layers overview, Steps 0–5 workflow, scoring formula & verdict rules, tone, don'ts | Always |
| [02_web_verify_prompts.md](02_web_verify_prompts.md) | Part A | Web Master Prompt + L1–L13 verify prompts | `web` or `both` |
| [03_app_verify_prompts.md](03_app_verify_prompts.md) | Part B | App Master Prompt + L1–L13 app-specific verify prompts | `app` or `both` |
| [04_report_template.md](04_report_template.md) | Part C | Report-Generation Prompt + `PRODUCTION_READINESS_REPORT.md` template + output notes | Reporting (Step 5) |

Original file (byte-for-byte backup): [../reference/fullstack_verify_original.md](../reference/fullstack_verify_original.md).

## Coexistence with Production Audit v2.0 & Red Team & Crash Audit

Do **not** mix report schemas, scores, or verdicts across packs without an explicit mapping table.

| Aspect | Production Audit v2.0 (`../core/`) | Red Team & Crash Audit (`../redteam_crash_audit/`) | Full-Stack Verify (`./`) |
| --- | --- | --- | --- |
| Primary focus | Full codebase audit (all files, T001–T100) | Flutter red-team security & crash forensics | 13-layer infra/ops/launch verification (web/app) |
| Default mode | `AUDIT_ONLY` (STOP before fix) | Audit only | Build + Verify + Fix loop (disable fix in audit-only) |
| Deliverable | `production_audit.md` | `AUDIT_REPORT.md` | `PRODUCTION_READINESS_REPORT.md` |
| Severity scale | `P0` / `P1` / `P2` / `P3` | `Critical` / `High` / `Medium` / `Low` / `Info` | `CRITICAL` / `HIGH` / `MEDIUM` / `LOW` |
| Status vocabulary | `PASS / FAIL / UNVERIFIED / N/A` | `REPRODUCED / PROVEN_BY_CODE / VERIFIED_CONFIGURATION / NEEDS_VERIFICATION / BLOCKED / NOT_APPLICABLE` | `PASS / PARTIAL / FAIL / UNVERIFIED / N/A` |
| Gate / verdict | 4 verdicts + 20 metrics + 7-dim weighted score | Confirmed counts + attack chains + quality gate | 3 verdicts (first-match-wins; strict ≥90% + all applicable critical layers PASS, zero open CRITICAL/HIGH, no material UNVERIFIED) |
| Best paired with | `domain_packs/A–T` | `03_discovery_and_prescan.md`, `06_crash_forensics.md` | `../domain_packs/B_backend_api.md`, `C_web_frontend.md`, `H_devops.md` |

In restricted phone/Termux environments where builds, device tests, or network/cloud commands cannot run, mark those checks `UNVERIFIED` and provide the exact commands for the user to run on an authorized machine.
