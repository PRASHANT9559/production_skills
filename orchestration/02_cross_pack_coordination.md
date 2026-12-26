# 02 — Cross-Pack Coordination & Zero-Duplication Map

> **Orchestration Layer:** Defines execution order, canonical ownership across all five packs, and shared handoff/resume rules so nothing is audited twice or left unowned. Prev: [01_master_router.md](01_master_router.md) · Next: [03_unified_evidence_schema.md](03_unified_evidence_schema.md)

## 1. Canonical pipeline order

When multiple packs are active in one run, execute stages in this order (skip any stage marked `N/A` by [01_master_router.md](01_master_router.md)):

```mermaid
flowchart LR
  S0["0. Router & Scope<br/>(orchestration/01)"] --> S1["1. Research & Decisions<br/>(research_reasoning/)"]
  S1 --> S2["2. Structure Check<br/>(enterprise_structure/)"]
  S2 --> S3["3. Universal Audit<br/>(core/ + modules/ + domain_packs/)"]
  S3 --> S4["4. Red Team & Crash Forensics<br/>(redteam_crash_audit/)"]
  S4 --> S5["5. Launch Layer Verify<br/>(fullstack_verify/)"]
  S5 --> S6["6. Reconcile & Gate<br/>(orchestration/03-05)"]
```

Each downstream stage **consumes** prior inventories, snapshots, and evidence IDs instead of rediscovering the repository.

## 2. Single-owner responsibility map (prevents duplicate audits)

Assign **exactly one** primary pack per concern; other packs may cross-reference its finding/check IDs without re-scoring the same defect.

| Concern / topic area | Primary owner | Supporting pack (cross-reference only) |
| --- | --- | --- |
| Intent, research, architecture reconstruction, trade-off matrices | `research_reasoning/` | `core/02` (project profile) |
| Folder layout, module boundaries, dependency direction, file-size/grouping rules | `enterprise_structure/` | `modules/01–02` (T001–T020) |
| Full file-ledger coverage, feature traceability, real-data/mock authenticity (T041–T045), business formulas (T046–T050) | `core/` + `modules/01–10` | `domain_packs/A–T` |
| Regex candidate pre-scan, attacker mindset, abuse cases (M1–M11), attack chains, Evidence Gate | `redteam_crash_audit/` | `modules/07` (T061–T070) |
| Trace-driven & static crash forensics (Mode B, C1–C4, Dart/Rust/FFI/Kotlin/release crash sites) | `redteam_crash_audit/` (`06`) | `modules/08` (T071–T080) |
| Multi-layer ops & launch readiness (hosting, cloud, CI/CD, RLS live tests, rate limits, CDN, scaling, DR/restore drill) | `fullstack_verify/` (`L5–L13` ops) | `domain_packs/B, C, G, H, S` |
| Final unified severity, dedup, conflict resolution, approval gate & release verdict | `orchestration/03–05` | `core/04–05` |

### Overlap rules (strict)

- **Security:** `modules/07_security_and_privacy.md` owns universal coverage tracking (T061–T070). `redteam_crash_audit/` owns deep exploit-path traces, pre-scan 3A, abuse cases M1–M11, and attack chains. `fullstack_verify/` `L8` owns live deployment headers, RLS execution tests, and decompiled-APK checks. Record **one canonical finding ID** per root cause with cross-tags (`topics: [T062]`, `layers: [L4, L8]`, `modules: [M2]`).
- **Crashes:** `redteam_crash_audit/06_crash_forensics.md` owns Mode B frame mapping and static crash proof. `modules/08_reliability.md` references those IDs under T071 instead of re-writing duplicate crash entries.
- **Architecture & structure:** `enterprise_structure/` evaluates layout/modularity/hard-limits once and links findings to T012–T014. Never emit separate P1 findings for both "file >300 lines" and "poor modularity" for the same root cause.
- **Code/report formats:** When `redteam_crash_audit/` or `fullstack_verify/` runs as a **supplement** to `core/`, it writes findings into the **single shared ledger** ([03_unified_evidence_schema.md](03_unified_evidence_schema.md)) — do **not** generate three contradictory reports unless the user explicitly asks for separate files.

## 3. Shared workspace & handoff rules

Reuse the `core/03` workspace layout (default `.production-audit/`, excluded from app coverage):

- `snapshot.md` — single immutable baseline (root, git commit, dirty state, tool versions, environment policy).
- `files.md` — one row per in-scope file; single coverage owner; cross-reads do not increment coverage.
- `findings.md` — canonical deduplicated register using [03_unified_evidence_schema.md](03_unified_evidence_schema.md).
- `checks.md` — all atomic checks across active `T001–T100`, `A–T`, `M1–M11`, and `L1–L13` with explicit `owner_pack`.
- `checkpoint.md` — updated after each batch; records completed stages, active pack, last file/range, blockers, and exact next action.

## 4. Resume & drift rule

On session restart, read `README.md`, `orchestration/01–05`, `checkpoint.md`, and the active stage file only. Compare current git revision/dirty state against `snapshot.md`:
- **No drift:** resume from the first unfinished task without re-running passed checks.
- **Code changed:** invalidate only affected files, checks, and findings; record why they were reopened.

## 5. Multi-agent vs single-agent execution

- **Parallel agents available:** run `core/03` worker assignments (W1–W5), each writing only to its own `workers/<task-id>.md`. Only the coordinator merges into canonical ledgers, deduplicates root causes, and applies [04_conflict_resolution.md](04_conflict_resolution.md).
- **Single agent:** run the exact same stage sequence sequentially in bounded batches; never pretend parallel delegation occurred.
