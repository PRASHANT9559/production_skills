# 01 — Master Router & Applicability Matrix

> **Orchestration Layer:** Entry point for coordinating all five packs in this repository without duplicate work or conflicting rules. Next: [02_cross_pack_coordination.md](02_cross_pack_coordination.md) · Index: [../README.md](../README.md)

## Master coordinator prompt (copy-paste starter)

> Read `README.md` and all five files in `orchestration/`. Classify the user's request, execution mode, target project profile, and restricted-environment policy before loading any other pack. Activate only the required packs and applicable modules/layers from the matrix below. Maintain one unified finding ledger (`03_unified_evidence_schema.md`), enforce precedence (`04_conflict_resolution.md`), obey the central approval gate (`05_global_quality_gate.md`), and stop before editing any application source, configuration, dependencies, or data unless explicitly approved.

## 1. Request & mode classifier

Determine **exactly one** primary mode before loading worker packs:

| Mode | Trigger examples | Source edits allowed? | Primary packs | Default deliverable |
| --- | --- | --- | --- | --- |
| `RESEARCH` | "how does X work", "compare A vs B", "deep technical report" | No | `research_reasoning/` | Structured answer or report |
| `DESIGN` | "scaffold plan", "ideal folder structure", "architecture blueprint" | No (unless user explicitly asked to create files) | `research_reasoning/` + `enterprise_structure/` | Tree, ADRs, dependency rules |
| `AUDIT_ONLY` **(default)** | "audit repo", "production ready?", "security check", "crash analysis" | **No — STOP at report** | `core/` + applicable `modules/`, `domain_packs/`, + selective add-ons | `production_audit.md` |
| `LAUNCH_VERIFY` | "pre-launch check", "verify 13 layers", "deployment readiness" | **No — STOP at report** unless approved | `fullstack_verify/` (+ `core/` / `redteam_crash_audit/` as needed) | `PRODUCTION_READINESS_REPORT.md` (or unified `production_audit.md`) |
| `BUILD_WITH_APPROVAL` | Explicit `APPROVED: <IDs/scope>` or direct build/refactor/optimization request with authorized scope | **Yes — strictly scoped to approval** | `enterprise_structure/` + [code_quality_engine/README.md](../code_quality_engine/README.md) + target pack (`fullstack_verify/` Steps 2 & 4 after approval) | Changes + re-verification summary |

## 2. Environment & execution-policy detection

Check policy **before** running any command:

1. **Restricted environment (e.g., Termux / NextGen phone, air-gapped or policy-locked sandbox):** read-only inspection and report writing only. Mark unavailable toolchain, build, device, emulator, DB, or network checks as `UNVERIFIED` / `BLOCKED` (mapped per [03_unified_evidence_schema.md](03_unified_evidence_schema.md)). Never attempt to install packages, run builds, or hit external networks.
2. **Authorized PC / CI environment:** inspect scripts, lockfiles, and `AGENTS.md` / `SECURITY.md` first. Run only non-destructive, isolated local checks; prefer disposable worktrees/temp dirs and synthetic test data.
3. **Never** run production mutations, live security scans against unauthorized targets, or source edits during `AUDIT_ONLY` / `LAUNCH_VERIFY`.

## 3. Project-profile applicability matrix

Use this matrix to avoid running irrelevant cloud/CDN/scaling checks on offline apps or skipping critical native/security checks on mobile/hybrid apps. Mark excluded items `N/A` with a one-line reason — never drop them silently.

| Project profile | Universal `domain_packs/` | `redteam_crash_audit/` | `enterprise_structure/` | `fullstack_verify/` (13 layers) |
| --- | --- | --- | --- | --- |
| **Offline-only Mobile / Desktop + Native** _(e.g., Flutter + Rust + Kotlin/C++)_ | `A` + `D` + `K` (+ `P`/`Q`/`F`/`E`/`I` if present) | **Recommended** (Mode A+B, Part 3B, M8, Rust/FFI & release crash tables) | `02` (§5.1–5.3) + `04` (§11 calibrated) | **Partial:** `L1`, `L3` (local DB/storage), `L5` (signing/release/packaging), `L7` (CI/builds), `L8` (binary secrets/manifest/intents/FFI), `L12` (crash logs/local diagnostics), `L13` (backup/export/recovery). **Typically `N/A`:** `L2` (if no server), `L4` (if no accounts/auth), `L6`, `L9` (server), `L10` (CDN), `L11` (server scaling) |
| **Mobile App + Backend / SaaS** | `A` + `B` + `G` + `H` (+ `S`, `K` if offline cache) | **Recommended** (Mode A+B, M1–M7/M9 as matched) | `02` (§5.2–5.4) + `04` | **Full (Part B + Part A server):** `L1–L13` applicable |
| **Full-Stack Web / SaaS** | `B` + `C` + `G` + `H` (+ `S`, `T`) | Selective (`03` Sec. 3A, `05` M1–M3/M9) | `02` (§5.4–5.5) + `04` | **Full (Part A):** `L1–L13` applicable |
| **Backend API / Data Platform** | `B` + `G` + `H` (+ `S`, `N`) | Selective (`03` Sec. 3A, `05` M2/M9) | `02` (§5.4) + `04` | `L2–L13` applicable; `L1` `N/A` (no UI) |
| **CLI / Library / SDK** | `J` or `R` (+ `D` if native) | Selective (`03` Sec. 3A/3B, M8) | `01` + `02` (matching lang) + `04` | `L5` (packaging/release), `L7` (CI), `L8` (deps/secrets/input safety); `L1`/`L4`/`L6`/`L9–L11`/`L13` usually `N/A` unless networked |
| **AI / ML / Agent System** | `F` (+ `T` for agents, `B`/`K`/`D` as used) | Selective (`05` M7 prompt injection/keys) | `01` + matching stack + `04` | Apply matching web/app/API row + cost/quota caps (`L6`, `L9`) |

## 4. Recommended preset: Flutter + Rust + Kotlin/C++ offline-first app

1. Load `orchestration/01–05` + `core/01–05` (if running full audit).
2. Activate `domain_packs/`: `A_mobile.md`, `D_native_systems.md`, `K_offline_first.md` (+ `P`/`Q`/`F`/`E` only if those features exist in code).
3. Supplement with `redteam_crash_audit/`:
   - `01_operating_config_and_pipeline.md` (Evidence Gate)
   - `03_discovery_and_prescan.md` (3A/3B regex candidates for Dart/Kotlin/Rust/Manifest)
   - `05_domain_modules.md` (`M8` offline/local-first, plus others if code supports them)
   - `06_crash_forensics.md` (Dart, FFI/Rust, Android/Kotlin, Release-only tables)
4. Supplement with `enterprise_structure/02_stack_layouts.md` (§5.1–5.3) and `04_hard_limits_and_quality.md` (project-calibrated tier).
5. Supplement with `fullstack_verify/03_app_verify_prompts.md` **only** for applicable layers (`L1`, `L3` local, `L5` signing/AAB/ABI, `L7`, `L8` APK/FFI/permissions, `L12`, `L13` local backup/kill-switch if remote config exists). Mark cloud/CDN/server-scaling layers `N/A` with a one-line offline-only justification.
6. Emit **one** consolidated report (`production_audit.md`) using the unified schema in [03_unified_evidence_schema.md](03_unified_evidence_schema.md) and gate in [05_global_quality_gate.md](05_global_quality_gate.md).

## 5. Code quality engineering supplement

For code-quality improvement, bug fixing, refactoring or optimization, load [code_quality_engine/README.md](../code_quality_engine/README.md) and its applicable modules after classifying the existing mode. A request for a review or plan is not authorization to edit. In AUDIT_ONLY or LAUNCH_VERIFY use only analysis and recommendations, then STOP. For BUILD_WITH_APPROVAL use the change-level acceptance gate and actual tests; never override the central approval or release gate. For offline-first/native projects load only matching language sections and resource checks. Preserve canonical check ownership and avoid duplicate findings.

## 6. Escalation rule

If a user's request is trivial (single-line lookup, small syntax fix), do **not** load this orchestration stack or the audit packs — answer directly (matching `research_reasoning/03_quality_loops_and_examples.md` §21).
