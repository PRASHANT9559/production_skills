---
name: production-skills
description: Modular, evidence-first engineering toolkit for production-readiness audits, red-team security reviews, crash forensics, 13-layer web/app launch verification, enterprise folder-structure design, deep technical research, and verified code quality engineering. Use whenever the user asks to audit a codebase, check if an app is production-ready, find security weaknesses or crashes, verify launch/deployment layers, design/review repo structure, improve code quality, implement a nontrivial feature, safely refactor or optimize code, or do deep architecture/trade-off analysis — even in Hinglish (e.g. "audit karo", "production ready hai?", "kaha compromise ho sakta hai", "crash kyun ho raha", "folder structure kaisa hona chahiye", "verify karo").
---

# Production Skills — Lean Router

Do **not** load the entire repository. Never read `reference/` (historical backups, ~31% of repo size). Load **only** the minimal files for the detected mode below.

## 1. Classify mode (pick one)

| User intent | Mode | Load first (lean fast-path) | Edits allowed? |
| --- | --- | --- | --- |
| Trivial lookup / tiny snippet | Direct answer | **None** — answer directly | Only if asked |
| Deep research, comparison, architecture reconstruction | `RESEARCH` | `research_reasoning/01`, `02` (needed § only), `03` | No |
| Folder layout, scaffold, refactor structure | `DESIGN` | `enterprise_structure/01`, `02` (stack only), `04` | Only if explicitly asked |
| Quick security / crash hunt (Flutter, Dart, Rust, Kotlin, API) | `AUDIT_ONLY` (targeted) | `orchestration/03`, `05` + `redteam_crash_audit/03` (+ `06` for crashes) | **No — STOP** |
| Targeted code quality / refactoring review | `AUDIT_ONLY` (targeted) | `orchestration/03`, `05` + [code_quality_engine/README.md](code_quality_engine/README.md) + relevant modules | **No — STOP** |
| Full codebase audit & scored coverage ledger | `AUDIT_ONLY` (full) | `orchestration/01–05` + `core/01–05` + matching `modules/` & `domain_packs/` | **No — STOP** |
| Pre-launch 13-layer check (web / app / both) | `LAUNCH_VERIFY` | `orchestration/01`, `05` + `fullstack_verify/01`, `02` (web) or `03` (app), `04` | **No — STOP** |
| Explicit nontrivial implementation, refactoring, optimization or fixing approved findings | `BUILD_WITH_APPROVAL` | `orchestration/04`, `05` + [code_quality_engine/README.md](code_quality_engine/README.md) + only affected modules | **Only authorized scope / approved IDs** |

## 2. Five non-negotiable rules

1. **Central approval gate:** Never edit source, config, dependencies, tests, migrations, or layout during `AUDIT_ONLY` / `LAUNCH_VERIFY`. Deliver the report, then STOP until explicit approval (`APPROVED: <IDs/severity>`). See [`orchestration/05_global_quality_gate.md`](orchestration/05_global_quality_gate.md).
2. **Evidence or it didn't happen:** Every confirmed finding needs a real path, valid line range, **non-empty** verbatim redacted snippet, and counterevidence check ([`orchestration/03_unified_evidence_schema.md`](orchestration/03_unified_evidence_schema.md)). Never invent logs, metrics, versions, or CVEs.
3. **Single release gate (first-match-wins):** Never decide readiness by percentage alone. Use the single canonical table in [`orchestration/05_global_quality_gate.md`](orchestration/05_global_quality_gate.md).
4. **Applicability & environment policy:** Offline-only apps mark cloud/CDN/server-scaling layers `N/A` ([`orchestration/01_master_router.md`](orchestration/01_master_router.md)). On restricted phone/Termux sandboxes where builds/tests are forbidden, mark them `UNVERIFIED`/`BLOCKED` honestly.
5. **Context hygiene:** Read project code in batches, load only matching domain packs (`domain_packs/A–T` or `redteam_crash_audit/05` M1–M11), and skip `reference/`. For quick audits, skip 20-metric manual arithmetic unless a full scored audit is requested.

## 3. Specialized entry points

- Orchestration & schemas: [`orchestration/01_master_router.md`](orchestration/01_master_router.md) · [`02`](orchestration/02_cross_pack_coordination.md) · [`03`](orchestration/03_unified_evidence_schema.md) · [`04`](orchestration/04_conflict_resolution.md) · [`05`](orchestration/05_global_quality_gate.md)
- Universal full audit: [`README.md`](README.md) · `core/01–05` · `modules/01–10` · `domain_packs/A–T`
- Red team & crash forensics: [`redteam_crash_audit/README.md`](redteam_crash_audit/README.md)
- 13-layer web/app launch verify: [`fullstack_verify/README.md`](fullstack_verify/README.md)
- Enterprise folder structure: [`enterprise_structure/README.md`](enterprise_structure/README.md)
- Deep research & reasoning: [`research_reasoning/README.md`](research_reasoning/README.md)
- Code quality engineering / implementation supplement: [`code_quality_engine/README.md`](code_quality_engine/README.md) (progressive loading; no new release or approval rules)
- Verification harness & buggy demo fixture: [`evals/README.md`](evals/README.md)
