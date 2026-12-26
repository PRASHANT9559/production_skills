# 03 — Execution, multi-agent coordination and resume

## Audit workspace

Choose a user-approved or project-relative audit-only output directory (default `.production-audit/`) and explicitly exclude this output and the prompt pack from application coverage. Do not change gitignore or project source in AUDIT_ONLY. Use an external scratch directory if the repo must remain untouched. Final report defaults to `production_audit.md`; do not overwrite prior reports without permission. Record all paths relative to the project root. The following are generated audit artifacts, not prefilled results:

- `project_profile.md`, `scope.md`, `snapshot.md`
- `files.md`, `features.md`, `checks.md`, `commands.md` and `claims.md` (or equivalent structured ledgers)
- `tasks.md`, `checkpoint.md`, `findings.md`, `evidence/` (sanitized), `workers/<task-id>.md`
- final consolidated report at OUTPUT_FILE

Use templates 01–05. Save only a concise index in shared control files; workers use their own unique files. Keep sensitive evidence out of artifacts.

## Phase protocol

| Phase | Coordinator deliverable | Gate |
|---|---|---|
| 0 Discover | Profile, baseline, scope, active packs, safety and tools | scope recorded; unresolved blockers listed |
| 1 Inventory | File ledger, feature/requirement inventory, check catalog, assignments | stable IDs and single owners; exclusions documented |
| 2 Inspect | File-by-file static inspection, business/data traces, module checks | every assignment accounted for; cross-boundary requests logged |
| 3 Verify | Safe build/test/runtime/benchmark execution, evidence and failures | commands logged; unavailable checks marked UNVERIFIED |
| 4 Reconcile | deduplicated findings, checked dependencies, coverage/scores | no unowned items; disagreements resolved or explicit |
| 5 Deliver | complete saved report, release verdict and roadmap | self-audit; stop and wait for fix approval |

Within Phase 2, trace data/storage → logic → integrations → interactions → cross-cutting checks; security and performance may inspect immutable files in parallel. Dynamic checks depend on usable builds/inputs. P0 discoveries are escalated immediately with redacted evidence, without modifying code. Continue safe audit unless the risk makes further execution unsafe.

## Five-worker model (coordinator can be one of these or separate)

| Worker | Primary universal modules | Typical relevant packs |
|---|---|---|
| W1 Code & architecture | 01, 02 | D, R |
| W2 Product & workflow | 03, 05, 06 | A, C, I, O, P, Q |
| W3 Performance & stability | 04, 08 | D, E, K, L, N |
| W4 Security & data | 07, 09 | B, G, M, S, N |
| W5 QA & release | 10 | H, J, F, T + platform verification |

These are starting assignments, not a fixed classification. Route each active pack to exactly one check owner, with cross-review by relevant specialists. For example a Flutter/Rust/PDF app assigns D to W1, A/P to W2, K/E to W3, database/security to W4, release and integration tests to W5. AI model inference performance may be co-reviewed by W3 but W5 or another named owner owns pack F. For each file path assign one coverage owner based on area even when several workers inspect it. Assign checks independently of file ownership; all cross-file chains must still be followed. No duplicate audit credit.

If only one agent is available, run W1–W5 sequentially in manageable batches using identical handoffs and checkpoints. If multiple tools/models cannot share filesystem, exchange Markdown handoffs and verified baseline metadata through the coordinator; no copying secrets. Do not assume another agent ran a test, has access or actually exists. If tools lack delegation, do not pretend to delegate.

## Job contract and synchronization

1. Coordinator reads all core files and prepares immutable snapshot + inventories. Allocate a unique task ID (e.g. W2-B03), topic/pack/check IDs, file ranges, verification scope, dependencies, output path, and time/token budget. Use template 03. Assignments carry the user's constraints and exact baselines.
2. Worker reads the core files and assigned modules/packs; request only relevant cross-module context. Inspect assigned files and traces beyond them as needed. Write exclusively to assigned result file(s). Never concurrently write the same ledger/report.
3. Worker reports reviewed file ranges, check status and evidence, feature trace updates, new findings (temporary ID W2-B03-001), commands, blockers, cross-agent requests and remaining work. If output is too large, use a continuation task and link it; never truncate silently.
4. Coordinator alone merges into canonical ledgers and maps temporary findings to final IDs. Verify baseline and evidence before accepting. Duplicate symptoms from one root cause merge into one finding with all locations, impact, and affected checks/features; unrelated causes stay distinct. Preserve a dedup map. Do not count a cross-read as a second inspected file. Unknown answers stay unknown.
5. For conflicting findings, request exact path/symbol, input, environment and observed result; reconcile with an independent re-read/test if feasible. If unresolved, mark check UNVERIFIED and document both positions. Evidence outranks model votes. Conflicts over ownership are resolved by coordinator, not by untracked parallel writes.
6. Run builds, profiling, DB migrations and other heavyweight or mutating verification only once per relevant baseline/environment under designated execution owner, with isolated test resources and scheduling to avoid resource contention. Workers consume the logged results. Parallel static analysis is fine; do not run competing performance benchmarks. No worker deploys or fixes source.

## Budget and resume

Break large trees into bounded directory/file/symbol batches, not arbitrary first-N files. Save checkpoint at each batch and before token/time exhaustion. Track completed and pending task IDs, ledger versions, last inspected file/range, commands executed, baseline, unresolved blockers and next exact action. On restart read README, core, checkpoint and assigned module only; validate snapshot and compare changes. Reuse valid evidence; invalidate/reopen affected tasks and record why. Continue from the first unfinished task. Coverage and completion remain provisional until all applicable checks are accounted for.

A status update should show PASS n of m (or known completed / planned batches), inspected/in-scope, checks complete/applicable, critical findings, blockers and next task. Never report a fabricated ETA or percentage for work not inventoried. When stopped early, save partial report and say exactly how to resume. Never label incomplete audit complete.
