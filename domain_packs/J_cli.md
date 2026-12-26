# Domain pack J — CLI and terminal tools

**Activation:** Activate for scripts, terminal utilities, batch processors or command-line apps. Related T021,T027,T048,T077,T085,T095,T096,T098.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs J-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## J-01 — Command contracts

- **Inspect:** Inventory subcommands, flags, help text, stdin/stdout/stderr, exit codes and config/env precedence.
- **Verify:** Run valid/invalid/help/unsupported scenarios on disposable data; verify machine-readable output and exit status.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## J-02 — Safe filesystem

- **Inspect:** Review path handling, glob, symlinks, overwrite behavior, dry-run, atomic output and cancellation.
- **Verify:** Use temporary inputs including spaces/Unicode, permissions and conflicts; verify no unexpected writes or deletion.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## J-03 — Batch reliability

- **Inspect:** Inspect streaming, large-input memory, progress, resume, signal handling, retries and idempotence.
- **Verify:** Run bounded workload, interrupt/restart and verify output consistency, correct errors and no secrets in logs.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## J-04 — Compatibility

- **Inspect:** Review shell/OS portability, packaged binary/dependency installation and docs.
- **Verify:** Test supported shells/OS when available and exact documented usage; report untested variants.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
