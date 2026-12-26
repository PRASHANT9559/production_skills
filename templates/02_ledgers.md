# Inventory and evidence ledgers

Copy each table into its own audit artifact or use an equivalent structured format. Rows below define schemas, not real results. Do not treat example IDs as actual findings. Freeze identifiers and record ledger versions. Keep detailed evidence separate if needed.

## Scope and file ledger

Snapshot: [revision/hash] | Ledger revision: [version] | Exclusions: [patterns, counts, reasons]

| File ID | Relative path | Role / language | Owner task | Lines/ranges or asset review method | Inspection status | Findings / checks | Remaining/reason | Snapshot/hash |
|---|---|---|---|---|---|---|---|---|

File statuses: NOT_STARTED / PARTIAL / INSPECTED / SKIPPED. Each in-scope path exactly once. Count coverage separately from feature completion. For each reviewed file summarize code quality, real-data, functionality, logic, performance, security, required improvement or explicitly no issue observed under scoped checks. Cross-review references do not increment coverage.

## Symbol/entrypoint ledger

| File ID | Symbol/entrypoint/control ID | Kind | Caller / registration | Callee / effect | Variants | Reviewed ranges/evidence | Linked feature/checks | Status |
|---|---|---|---|---|---|---|---|---|

## Feature and requirements ledger

| Feature ID | Requirement / advertised source | Expected acceptance criteria | Triggers | Handler/logic | Actual effect/storage/response | Conditions/platform/permissions | Failure/recovery | Check IDs | Evidence | Status | Owner |
|---|---|---|---|---|---|---|---|---|---|---|---|

Feature statuses: FULLY_WORKING / PARTIAL / NON_WORKING / MISSING / UNVERIFIED. Do not count suggestions as requirements. Add acceptance subchecks for multiple triggers and variants.

## Check catalog

| Check ID | Primary topic/pack | Acceptance criterion | Primary M metric | Primary overall dimension | Evidence required STATIC/EXECUTED | Owner | Applicability / reason | PASS/FAIL/UNVERIFIED/N/A | Evidence IDs | Finding IDs | Snapshot |
|---|---|---|---|---|---|---|---|---|---|---|---|

Freeze checks and mapping before grading. A distinct check has one primary metric and one dimension. Cross-reference equivalent check IDs. Follow core 04 for aggregate calculations and T100.

## Data claims and fake/mock ledger

| Claim/value ID | Field/display/export | Actual source and extraction method | Identity/device/tenant/session | Detected/estimated/cached/user-entered/default/derived/unavailable | Freshness or restriction | UI label | Evidence/verification | Finding ID |
|---|---|---|---|---|---|---|---|---|

| Occurrence path/symbol | Category 1–5 (T041) | Production reachability | Effect | Evidence | Finding ID / keep reason |
|---|---|---|---|---|---|

## Verification command log

| Evidence ID | Snapshot | Environment/device/tool versions | Command or manual steps (redacted) | Test input/conditions | Expected | Observed/exit code | Warnings/errors (redacted) | Result | Artifact | Blocker/next step |
|---|---|---|---|---|---|---|---|---|---|---|

Record unrun commands with UNVERIFIED and reason, never fabricated output. For performance include budget, sample count, warmup, latency distribution, units, baseline, variance and workload correctness where relevant.

## Findings register

| Canonical finding ID | Severity | Topic/pack | Check/feature IDs | Location(s) | Evidence/basis/confidence | Impact | Recommendation | Acceptance test | Effort | Dependencies | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|

Use expanded finding format in core 04 for complex issues. Record dedup mapping:

| Temporary worker finding | Canonical ID | Merge/reject rationale | Evidence preserved |
|---|---|---|---|

## Task ledger

| Task ID | Worker/owner | Files/ranges | Topic/pack/check IDs | Dependencies | Output path | Snapshot | Status | Last update |
|---|---|---|---|---|---|---|---|---|
