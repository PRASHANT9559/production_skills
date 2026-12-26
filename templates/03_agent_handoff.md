# Worker job contract and handoff

The coordinator copies this for each job to a unique task file. Do not invent evidence or work outside assigned scope; request cross-boundary review when necessary. Read core documents plus assigned modules and domain packs.

## Assignment — coordinator fills

- Task ID / worker role / baseline snapshot:
- Project root and audit workspace:
- Exact user constraints and critical rules:
- File coverage ownership (paths/ranges):
- Assigned topics, packs and check IDs:
- Cross-read permissions and dependent task IDs:
- Relevant feature IDs and expected acceptance:
- Approved verification environment and allowed commands:
- Forbidden actions: source edits, production/live mutations, secrets exposure, unauthorized network/test actions.
- Output file(s) uniquely owned by worker:
- Time/context budget and checkpoint interval:
- Completion condition: each assigned item accounted for; no unsupported PASS.

## Worker result

- Task ID, snapshot actually inspected, mode, completion status:
- Files/ranges reviewed, PARTIAL/SKIPPED and reasons (use coverage schema):
- Feature trace and state updates:
- Checks: IDs, acceptance, observed evidence, PASS/FAIL/UNVERIFIED/N/A:
- Commands/tests actually performed; environment and sanitized results:
- Findings: temporary IDs using task prefix, locations, severity, category, basis/confidence, impact, recommendations and acceptance tests:
- Real-data/fake occurrence observations and classification:
- Cross-module concerns: other worker request, needed evidence, dependency and due stage:
- Assumptions, limitations, disagreements:
- Pending paths/checks and next exact action:
- No-source-change confirmation (note any pre-existing changes or generated audit artifacts):
- Relevant evidence file paths:

## Coordinator merge checklist

Verify baseline, check IDs and ownership; compare evidence, ensure required evidence type and correct severity; deduplicate root causes; assign canonical IDs; update ledgers; reassign missing work; record conflicting results and verification plan. A worker assertion is not evidence by itself. Avoid file/feature/check double-counting.
