# Universal Production Audit Pack

A modular, evidence-first engineering audit playbook for AI coding agents and human reviewers. This is a portable Markdown bundle with a lean auto-trigger entry point ([SKILL.md](SKILL.md)) and deterministic verification suite ([evals/README.md](evals/README.md)). It supports mobile, desktop, web, backend, native, offline-first, AI, CLI, embedded and other project types.

> **Context tip:** For auto-triggering or lean token usage, start at **[SKILL.md](SKILL.md)** instead of reading the entire repository. **Do NOT preload `reference/`** (~31% of repo bytes — kept solely as historical backups; can be moved to a separate branch or dropped from `main` since originals are preserved in Git history).

## Quick start

1. Extract this folder into or beside your project's root (e.g. `audit_pack/`).
2. Open your coding agent at the actual project root, not inside this pack.
3. Send the following instruction. Replace paths if necessary.

> Read `audit_pack/README.md` and all five files in `audit_pack/core/` in order. Execute the production-readiness audit against the actual project root, in AUDIT_ONLY mode. Use the routing table to read only the assigned audit modules and detected domain packs. Create the audit workspace, inventories and check ledger before assigning work. If parallel agents are available, use the coordination protocol; otherwise execute the same assignments sequentially. Save the evidence-backed consolidated report as production_audit.md. Do not change application source, dependencies, configuration or data without my explicit approval. Resume from the saved checkpoint rather than restarting. Do not claim anything is working unless the required evidence supports it.

Copy only that prompt to the agent; keep the Markdown pack accessible on disk. A user may fill the project context in the audit workspace using [the context template](templates/01_project_context.md), or let the agent discover it and record assumptions. Default: whole repository, audit only, offline/sandboxed verification where feasible, output `production_audit.md`.

## Reading order and routing

Every agent reads core files 01–05. The coordinator chooses scope and assigns topic IDs and domain packs. Workers read their assigned files plus directly relevant cross-references and project evidence. Do not paste all domain packs into one model context. All ten universal modules must be assessed; individual checks may be N/A with a documented reason. Activate every applicable domain pack, not only the primary technology.

| Core file | Purpose |
|---|---|
| [01 charter](core/01_audit_charter.md) | Authority, safety, evidence and immutable audit baseline |
| [02 discovery](core/02_discovery_and_coverage.md) | Project, inventory, scope, traceability |
| [03 orchestration](core/03_execution_and_multi_agent.md) | Phases, parallel/sequential jobs, handoffs and resume |
| [04 evidence](core/04_evidence_scoring_and_release.md) | Findings, scoring, coverage and release gates |
| [05 reporting](core/05_reporting_and_fix_protocol.md) | Final report and explicit approval before remediation |

| Module | Topic IDs | Recommended owner |
|---|---|---|
| [01 Code quality](modules/01_code_quality.md) | T001–T010 | Code & architecture |
| [02 Architecture](modules/02_architecture.md) | T011–T020 | Code & architecture |
| [03 Functionality](modules/03_functionality_and_workflow.md) | T021–T030 | Product & workflow |
| [04 Performance](modules/04_performance_and_resources.md) | T031–T040 | Performance & stability |
| [05 Real data & logic](modules/05_data_authenticity_and_logic.md) | T041–T050 | Product & workflow |
| [06 UI/UX](modules/06_ui_ux.md) | T051–T060 | Product & workflow |
| [07 Security](modules/07_security_and_privacy.md) | T061–T070 | Security & data |
| [08 Reliability](modules/08_reliability.md) | T071–T080 | Performance & stability |
| [09 Database & integrations](modules/09_storage_and_integrations.md) | T081–T090 | Security & data |
| [10 Testing & release](modules/10_testing_and_release.md) | T091–T100 | QA & release |

## Domain routing (A–T)

| Pack | Activate when project includes |
|---|---|
| [A Mobile](domain_packs/A_mobile.md) | Android, iOS, Flutter, React Native |
| [B Backend](domain_packs/B_backend_api.md) | Services, REST/GraphQL/RPC, workers |
| [C Web](domain_packs/C_web_frontend.md) | Browser UI, SSR or SPA |
| [D Native](domain_packs/D_native_systems.md) | Rust, C/C++, Go, FFI/JNI/native builds |
| [E Benchmark](domain_packs/E_benchmarking.md) | Measurements, hardware diagnostics, scoring |
| [F AI/ML](domain_packs/F_ai_ml.md) | Models, inference, LLM/SLM, training |
| [G Data](domain_packs/G_data_database.md) | Database, ETL, analytics |
| [H DevOps](domain_packs/H_devops.md) | CI, deployments, infrastructure |
| [I Desktop](domain_packs/I_desktop.md) | Windows/macOS/Linux desktop |
| [J CLI](domain_packs/J_cli.md) | Command-line utilities and scripts |
| [K Offline-first](domain_packs/K_offline_first.md) | Local-only workflows, sync, on-device compute |
| [L Embedded](domain_packs/L_embedded_iot.md) | Firmware, sensors, hardware |
| [M Cybersecurity](domain_packs/M_cybersecurity.md) | Security scanners, defensive tools |
| [N Distributed](domain_packs/N_p2p_distributed.md) | P2P, distributed coordination |
| [O Games](domain_packs/O_games.md) | Game engines, game logic |
| [P Documents](domain_packs/P_documents_pdf.md) | PDF, OCR, document conversion |
| [Q Media](domain_packs/Q_media.md) | Image, audio, video processing |
| [R SDK](domain_packs/R_sdk_frameworks.md) | Reusable libraries, SDKs, frameworks |
| [S Multi-tenant](domain_packs/S_multi_tenant.md) | SaaS tenant isolation |
| [T Agents](domain_packs/T_ai_agents_automation.md) | Agent orchestration, tools, automation |

For Flutter + Rust + Kotlin/C++ offline apps: A + D + K, plus P/Q/F/E if relevant. For a backend database platform: B + G + H + S where applicable.

## Templates

- [Project context](templates/01_project_context.md)
- [Coverage, features and checks](templates/02_ledgers.md)
- [Worker task and handoff](templates/03_agent_handoff.md)
- [Final report skeleton](templates/04_production_audit.md)
- [Checkpoint and approved fixes](templates/05_checkpoint_and_fixes.md)

The byte-for-byte original backups are retained for historical reference in `reference/`: [original_prompt.md](reference/original_prompt.md), [redteam_crash_audit_original.md](reference/redteam_crash_audit_original.md), [enterprise_structure_original.md](reference/enterprise_structure_original.md), [research_reasoning_original.md](reference/research_reasoning_original.md), and [fullstack_verify_original.md](reference/fullstack_verify_original.md). Do NOT execute them as second instruction sets; the modular packs supersede them.

## Master integration layer (`orchestration/`)

For multi-pack runs (or any combined audit/verification/architecture task), **start with `orchestration/01–05`** so every pack shares one router, one evidence schema, one precedence ladder, and one approval/release gate — no duplicate audits and no conflicting rules.

| Orchestration file | Purpose |
| --- | --- |
| [01 master router](orchestration/01_master_router.md) | Request/mode classifier, project-profile applicability matrix (incl. offline-only Flutter + Rust + Kotlin/C++ preset) |
| [02 cross-pack coordination](orchestration/02_cross_pack_coordination.md) | Execution order, single-owner zero-duplication map, shared workspace & resume |
| [03 unified evidence schema](orchestration/03_unified_evidence_schema.md) | Canonical finding record, severity (`P0–P3`/`INFO`) & evidence-status mapping, unified Evidence Gate |
| [04 conflict resolution](orchestration/04_conflict_resolution.md) | Precedence ladder and exact resolutions for known cross-pack tensions |
| [05 global quality gate](orchestration/05_global_quality_gate.md) | Central mandatory approval gate across ALL packs + strict release verdict criteria |

## Code quality engineering supplement

For explicitly authorized feature implementation, bug fixes, refactoring and performance improvements, route through [code_quality_engine/README.md](code_quality_engine/README.md). It adds ten focused engineering modules for code generation, algorithms, low-resource execution, language-specific quality, error handling, regression testing, self-review and change acceptance. Load only the needed modules. In audit-only mode, use them for diagnosis and recommendations without edits; all findings and the final release verdict remain under the existing canonical schema/gate. No paid model, extra hosted API or new dependency is required. The optional evaluation protocol measures the same model with and without the supplement; no LLM accuracy result is claimed.

## Optional add-on skill packs

Keep these separate from the default `core/01–05` reading list unless routed by [orchestration/01_master_router.md](orchestration/01_master_router.md), so universal audits stay lean and schemas never collide.

| Pack | When to activate | Mode / deliverable | Notes |
| --- | --- | --- | --- |
| [Red Team & Crash Audit](redteam_crash_audit/README.md) | Flutter/Dart red-team security, Mode B crash forensics, deterministic regex pre-scan, abuse-case modules M1–M11, 3B–7B JSON pipeline | Audit only (`AUDIT_REPORT.md`) | `Critical–Info`; hardened Evidence Gate; NextGen/Termux rule configurable |
| [Enterprise Project Structure](enterprise_structure/README.md) | Scaffolding, refactoring, repo/monorepo layout reviews, calibrated file-size & folder-grouping limits | Design / review (no auto-moves in `AUDIT_ONLY`) | Complements modules `01` & `02` (T012–T014); tier-calibrated defaults |
| [Universal Research & Reasoning](research_reasoning/README.md) | Deep research, architecture reconstruction, trade-off decision matrices, rapid conceptual security reviews | Adaptive analysis | Use `core/` or `redteam_crash_audit/` for formal repo audits instead of §10's brief report |
| [Full-Stack Production Verify](fullstack_verify/README.md) | 13-layer launch verification (web/app/both: hosting, cloud, CI/CD, RLS, rate limits, CDN, scaling, logs, backups/DR) | `LAUNCH_VERIFY` (`PRODUCTION_READINESS_REPORT.md`) | Obeys central approval gate (Steps 2 & 4 disabled unless approved); applicability matrix + strict gate |

Map cross-pack findings, severities, and verdicts through [orchestration/03_unified_evidence_schema.md](orchestration/03_unified_evidence_schema.md) and [orchestration/05_global_quality_gate.md](orchestration/05_global_quality_gate.md) — never mix unmapped totals across packs.

## What success means

A defensible audit, not a guarantee of zero defects. Every in-scope file and advertised capability is accounted for; real data and real effects are distinguished from mocks; all findings have evidence; every metric has a denominator; every unavailable verification is explicit; the report is saved; the agent stops before fixing. No production release verdict is earned by a high score alone.
