# Resume checkpoint and approved fix plan

## Checkpoint (update each batch)

- Run ID:
- Project root, snapshot, dirty state, scope revision:
- Current phase and pass number / total known batches:
- Active packs, tasks completed / in progress / blocked / pending:
- File count: inspected / partial / skipped / not started / in-scope; exclusions:
- Feature/check counts by status:
- Last file/range/check and evidence IDs:
- Canonical ledgers and worker handoff paths:
- Priority findings and unresolved conflicts:
- Executed commands, environments and remaining verification:
- Current report status/path (PROVISIONAL until gates):
- Next exact action (task ID, file/range, module/pack):
- Known blockers, assumptions and required user inputs:
- Source modification check:

Resume instruction:
> Read README, the five core files, the latest checkpoint, inventory revisions and pending task handoff. Validate the snapshot. Reopen invalidated checks if relevant code changed. Continue from the next exact action. Do not restart completed work or upgrade UNVERIFIED without evidence.

## Explicitly approved remediation (use ONLY after user approval)

- Approval text, approved finding IDs/severity, approved baseline:
- Unapproved work remains out of scope:
- Drift assessment and reconfirmation if needed:
- Minimal plan per finding (files, dependencies, regression risks):
- Backup/rollback plan and separately authorized destructive operations (if any):
- Acceptance and targeted regression tests:
- Before evidence:
- Actual changes (paths, commit/diff if available):
- After evidence and commands actually run:
- Fixed pending verification / verified fixed / reopened findings:
- Remaining findings and risks, updated exact coverage/score/verdict:
- Rollback notes and new snapshot:

If no explicit approval exists, this template remains unused. Never interpret it as approval or change production source in AUDIT_ONLY.
