# Red Team & Crash Forensics Audit Pack (Modular) — v1.0-hybrid

Modular split of [`AEGIS_UNIVERSAL_HYBRID_AUDIT_PROMPT.md`](../reference/redteam_crash_audit_original.md) (merged from `UNIVERSAL_FLUTTER_RED_TEAM_AUDIT_PROMPT.md` + `REDTEAM_AUDIT_PROMPT.md` / AEGIS-RT), packaged in this repository without modifying the Universal Production Audit v2.0 core.

This add-on provides **Flutter/Dart-focused defensive red-team review**, **Mode B trace-driven & static crash forensics**, **deterministic regex pre-scan candidates**, **an Evidence Gate**, **conditional abuse-case domain modules (M1–M11)**, and **a staged JSON pipeline (Stages 0–6)** suitable for both full coding agents and small local models (3B–7B).

## Quick start

Pick the run mode that matches your task:

### 1. Full hybrid audit (Mode A+B — default for a repository)

> Read `redteam_crash_audit/README.md`, then read files `01`–`04`, `06`, and `08`–`10` in `redteam_crash_audit/`. Activate only the matching domain modules in `05_domain_modules.md`. Execute in audit-only mode against the actual project root, enforcing the Evidence Gate (`01`) and rules E1–E13 (`02`). Save the consolidated report as `AUDIT_REPORT.md`. Do not modify application source, dependencies, configuration, or data.

### 2. Crash-only forensics (Mode B)

> Read `redteam_crash_audit/01_operating_config_and_pipeline.md`, `02_auditor_contract_and_rubrics.md`, `03_discovery_and_prescan.md` (Section 3B), `06_crash_forensics.md`, `08_execution_workflow.md` (Phases 4–6), `09_report_template.md`, and `10_remediation_and_quality_gate.md`. If a crash log / stack trace is provided, treat it as authoritative over static guesses.

### 3. Small local model / deterministic pipeline (3B–7B, Stages 0–6)

> Run deterministic file scoping and Part 3 regex pre-scan (`03_discovery_and_prescan.md`). Send `02_auditor_contract_and_rubrics.md` (Part 1 system contract) plus only the relevant stage prompt from `07_pipeline_prompts.md` per chunk (temperature 0.0–0.2, constrained JSON where available). Enforce the Evidence Gate from `01_operating_config_and_pipeline.md` (Part 0B) to reject fabricated paths, line ranges, or snippets before reporting.

## File routing table (original Part → modular file)

| File | Original section(s) | Purpose | When to load |
| --- | --- | --- | --- |
| [01_operating_config_and_pipeline.md](01_operating_config_and_pipeline.md) | Header, Sec. 0, Part 0, Part 0B | Modes, precedence & safety rules, config, Stage 0–6 overview, Evidence Gate | Always |
| [02_auditor_contract_and_rubrics.md](02_auditor_contract_and_rubrics.md) | Part 1 | System prompt, E1–E13 evidence rules, status & severity rubrics, attacker mindset | Always |
| [03_discovery_and_prescan.md](03_discovery_and_prescan.md) | Part 2, Part 3 | Scope inventory, architecture map, coverage ledger, Stage 1 fingerprint JSON, regex pre-scan (3A security, 3B crash) | Discovery / pre-scan |
| [04_review_checklist.md](04_review_checklist.md) | Part 4 (A–H) | Functional, Flutter crash, security, API/data, performance, UI/UX, build/native, maintainability | Mode A+B static review |
| [05_domain_modules.md](05_domain_modules.md) | Part 5 (M1–M11) | Conditional crown-jewel & abuse-case modules + OWASP MASVS baseline | Only matching project types |
| [06_crash_forensics.md](06_crash_forensics.md) | Part 6 | Mode B input priority, crash proof standard, C1–C4 rules, trace & static crash-site tables | Mode B / Mode A+B |
| [07_pipeline_prompts.md](07_pipeline_prompts.md) | Part 7 (7.1–7.7) | Structured JSON prompts for Stages 1, 2, 3, 3B, 4, 5, and 6 | Local-model / scripted pipeline |
| [08_execution_workflow.md](08_execution_workflow.md) | Part 8 | Phases 1–6 execution workflow, authorization gate, deduplication & ID assignment | Always (agent runs) |
| [09_report_template.md](09_report_template.md) | Part 9 | Required `AUDIT_REPORT.md` skeleton + finding/crash/security record templates | Reporting (Phase 6) |
| [10_remediation_and_quality_gate.md](10_remediation_and_quality_gate.md) | Part 10, Appendix | Remediation roadmap, regression test plan, quality gate, final response & usage notes | Reporting & handoff |

Original monolithic file (byte-for-byte backup — do **not** execute as a second instruction set): [../reference/redteam_crash_audit_original.md](../reference/redteam_crash_audit_original.md).

## Configurable restricted-environment policy (NextGen / Termux)

The original prompt (AEGIS-UNIVERSAL) was written for a restricted phone/Termux repository where running local build/test commands was forbidden. In this modular pack, **100% of that rule is preserved** as a **policy-triggered constraint** in `01`, `08`, `09`, and `10`:

- **When active** (on a restricted phone/Termux/NextGen environment, or whenever `AGENTS.md` / user instructions forbid execution): run static review and report writing only, and mark `flutter`, `dart`, `gradle`, `npm`, `pub get`, `dart analyze`, `flutter test`, `flutter build`, `flutter run`, `adb`, SQL execution, network downloads, and package installs as `BLOCKED`.
- **When inactive** (on an authorized PC/CI environment where repository policy permits safe local read-only checks): follow the authorization gate in [08_execution_workflow.md](08_execution_workflow.md).

## Coexistence with Universal Production Audit Pack v2.0

Keep Universal Production Audit v2.0 (`core/01–05`, `modules/01–10`, `domain_packs/A–T`) and `redteam_crash_audit/` cleanly separated — do **not** mix their schemas or totals inside one report without mapping through [`../orchestration/03_unified_evidence_schema.md`](../orchestration/03_unified_evidence_schema.md).

| Aspect | Production Audit v2.0 (`../core/`) | Red Team & Crash Audit (`./`) |
| --- | --- | --- |
| Primary focus | Universal multi-stack production readiness (all project types) | Flutter/Dart red-team security, functional & crash forensics (+ JSON pipeline) |
| Default deliverable | `production_audit.md` | `AUDIT_REPORT.md` |
| Severity scale | `P0` / `P1` / `P2` / `P3` | `Critical` / `High` / `Medium` / `Low` / `Info` |
| Confirmed evidence statuses | `VERIFIED_STATIC`, `VERIFIED_EXECUTED` | `REPRODUCED`, `PROVEN_BY_CODE`, `VERIFIED_CONFIGURATION` |
| Unverified / skipped statuses | `INFERRED`, `ASSUMED`, `UNKNOWN`, `UNVERIFIED`, `N/A` | `NEEDS_VERIFICATION`, `BLOCKED`, `NOT_APPLICABLE` |
| Finding IDs | `F-0001` | `SEC-001`, `CRASH-001`, `BUG-001`, `BUILD-001`, `DATA-001`, `PERF-001`, `UX-001`, `MAINT-001` |
| Domain extensions | `../domain_packs/A–T` (20 packs) | [05_domain_modules.md](05_domain_modules.md) (`M1–M11` + MASVS baseline) |

When running a **combined** audit, pick **one** primary report schema (usually Production Audit v2.0 `production_audit.md` for full-repo release gating) and pull in Red Team & Crash Audit files selectively as specialist supplements (e.g., [03_discovery_and_prescan.md](03_discovery_and_prescan.md) for pre-scan patterns, [05_domain_modules.md](05_domain_modules.md) for abuse cases, [06_crash_forensics.md](06_crash_forensics.md) for Mode B crash proof, and [07_pipeline_prompts.md](07_pipeline_prompts.md) for staged verification).
