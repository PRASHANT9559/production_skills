> **Red Team & Crash Audit Navigation:** Covers **Part 8** (Execution workflow Phases 1–6). Prev: [07_pipeline_prompts.md](07_pipeline_prompts.md) · Next: [09_report_template.md](09_report_template.md)

# PART 8 — Execution workflow

## Phase 1 — Baseline and scope

1. Inspect available commands and repository scripts/configs. Do not assume Flutter, Dart, Git, ADB, Xcode, emulator or network access.
2. Identify repository root, packages, classification, platforms, key dependencies and first-party scope.
3. Capture baseline source status if Git is available. Respect existing dirty files.
4. Create working ledger and ordered plan by feature and risk.
5. Record explicit constraints from `AGENTS.md` / user (especially build/run prohibitions).

## Phase 2 — Static discovery, prescan and architecture mapping

1. Inventory files per Part 2.1 and build coverage ledger.
2. Build architecture map and classify project types per Parts 2 and 5.
3. Run allowed deterministic prescan patterns from Part 3 (or manual grep/read).
4. Produce candidate list, clearly marked unverified.

## Phase 3 — Static review and tracing

1. Read code file-by-file; prioritize initialization, auth, data handling, payments/business rules, native/FFI and high-value flows, then complete remaining accessible first-party scope.
2. Follow imports, definitions, callers, asynchronous flows, UI callbacks, guards, repositories and actual implementation.
3. Produce candidate findings and actively search for counterevidence (validation, guards, catches, server rules, platform restrictions, existing tests). Remove false positives.
4. Use line-accurate references and minimal excerpts from the audited revision. Deduplicate root causes across screens and record all affected call sites.
5. Record coverage, `NOT_APPLICABLE` and `BLOCKED` checks. Resume in batches for large projects without losing the ledger.

## Phase 4 — Local diagnostics, runtime verification and crash forensics

**Authorization gate:** run only if installed, safe, authorized and allowed by repository policy. Inspect project scripts/config first. Never run commands that contact external services, mutate persistent data, download dependencies or modify lockfiles/source unless explicitly authorized in an isolated environment.

Example baseline commands (use only where policy allows; under a restricted phone/Termux/NextGen policy these are **BLOCKED**):

```sh
git status --short
git rev-parse HEAD
flutter --version
dart --version
flutter analyze --no-pub
flutter test --no-pub
```

Rules:

- On a restricted NextGen/Termux phone environment (when this policy applies): do **not** run any Flutter/Dart/Gradle/npm/pub/SQL command. Mark runtime/build/test checks `BLOCKED` and explain that they require an authorized PC/isolated environment.
- Do not run a blanket test suite that contacts external systems or mutates persistent data.
- If dependency resolution is required, record the blocker rather than silently downloading or editing dependencies.
- Tool-generated caches/build files must be contained and disclosed; preserve source and lockfiles.
- For supported platforms with correct tools, existing dependencies and permission to create build artifacts, a local debug build or isolated widget/integration test may be attempted only in an authorized environment.
- Never change source files, credentials or platform settings just to obtain a passing build.
- Use existing tests or an authorized disposable harness outside first-party source. For crash forensics, favor the smallest local synthetic input/sequence.
- Redact sensitive fields from logs/stack traces.
- Record every relevant command: package/path, tool/version if known, test environment, exit code, result, failure excerpt/artifact reference (redacted), and why skipped if applicable.
- Classify unrelated environment failures separately from project defects.
- If runtime testing cannot be safely or actually executed, continue static review and label the limitation accurately.

## Phase 5 — Confirm findings, chains and prioritize

1. Run Stage 4 verification manually or programmatically on every candidate. Drop rejected candidates; downgrade uncertain ones to `NEEDS_VERIFICATION`.
2. Verify exact file:line and verbatim snippet against current files.
3. Deduplicate root causes; map affected call sites.
4. Build attack chains only from verified IDs.
5. Assign one ID per distinct root cause:
   - Security: `SEC-001`
   - Crash/runtime: `CRASH-001`
   - Functional/business logic: `BUG-001`
   - Build/release: `BUILD-001`
   - Data/persistence: `DATA-001`
   - Performance/reliability: `PERF-001`
   - UI/UX/accessibility/localization: `UX-001`
   - Maintainability/test adequacy: `MAINT-001`
6. Assign evidence status and qualitative severity with rationale. Confirmed totals use only `REPRODUCED`, `PROVEN_BY_CODE` and `VERIFIED_CONFIGURATION`.
7. Separate improvement recommendations and `NEEDS_VERIFICATION` candidates from actual failures.
8. Order remediation by evidence, user impact, dependencies and urgency.

## Phase 6 — Write and validate report

1. Write the full report to `AUDIT_REPORT.md` at project root. If an existing report is user-authored or overwrite permission is unclear, preserve it and ask the user before replacing.
2. If file writing is unavailable, explain and return the report in conversation.
3. Validate: file exists and nonempty; paths/line references correspond to reviewed code; counts match records; no duplicates; no sensitive values; no fabricated findings; all blockers explicit.
4. Check baseline/final Git status where possible; do not claim no source modifications without checking.
5. Deliver concise final response per Part 10.
