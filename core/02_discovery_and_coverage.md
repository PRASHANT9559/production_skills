# 02 — Discovery, scope and coverage

## Phase 0: establish project truth

1. Identify actual project root(s), manifest(s), languages, framework/toolchain/SDK versions, target environments, build commands and repository revision. Inspect docs, lockfiles and config without executing them.
2. Read user requirements, product docs, screens/routes, supported formats, permissions and release claims. Map discrepancies instead of silently preferring docs or code. Record AUTO fields and classify assumptions. Treat user completion estimate as context only.
3. Record deployment model, runtime dependencies, data sources/stores, state managers, auth/roles/tenants, integrations, feature flags and release variants.
4. Map boundaries: UI, CLI, API, scheduled jobs, callbacks, plugins, background workers, native bridges, migrations, generated resources, and external systems. Include cross-module data flow and trust boundaries.
5. Activate applicable domain packs A–T with reasons. Decide realistic verification environments, performance budgets, security scope and safety restrictions. Record unavailable toolchain/device/credentials and test only when safe.
6. Produce project profile and feature inventory before grading. No score before denominators exist.

## Phase 1: file ledger

Use repository inventory tools (e.g. tracked files plus relevant untracked project files) and explicitly enumerate hidden configs, tests, scripts, resources, platform-specific folders, manifests and migrations. Avoid traversal outside authorized root; do not follow symlink loops or inspect unrelated personal files. Classify vendor/generated/build/cache artifacts and record exclusions with path/pattern, count and reason. Include first-party generator/source/config; inspect relevant generated integration surfaces where they affect behavior. Binary/asset review is appropriate to its type (metadata, provenance, usage, integrity); do not claim line review of a binary. Report inaccessible/encrypted files separately.

Assign exactly one file-ledger owner per in-scope path; other agents may cross-read. Track `NOT_STARTED | PARTIAL | INSPECTED | SKIPPED` with path, role, ranges inspected or coverage method, reason, evidence IDs, commit/hash and follow-up. INSPECTED means reviewed to the depth appropriate for that file, not merely listed, searched or loaded. For large source files inspect all meaningful lines in chunks, record ranges and follow definitions/references. For configs/tests, verify production relevance; for assets, verify declared use and constraints. Maintain symbol/entrypoint checklist for all public/private functions, classes/types, callbacks, handlers, workers, error paths and migrations. A text search is candidate discovery, not proof of reachability or absence.

Report repository coverage = INSPECTED / all in-scope files × 100. PARTIAL/SKIPPED are not inspected. Exclusions are shown separately and not silently removed to improve the score. Every in-scope path has a ledger row even if skipped; report why. Denominator changes require versioned scope record and justification.

## Feature inventory and requirements traceability

Use independent sources: user requirements, product docs, route/menu registries, UI tree, handlers, APIs, CLI help/commands, jobs, plugins, integrations and release manifests. Assign stable FEATURE IDs. Include externally callable actions, advertised but absent features, minor controls that alter state, supported variants, privileged/denied paths and background capabilities. Group multiple triggers that genuinely perform the same behavior into one feature with explicit trigger subchecks. Avoid double counting; do not inflate completion by counting decorative widgets.

For each feature record requirement/source, expected behavior and acceptance criteria, trigger(s), call chain, real effects, source of truth, conditions and platform variants, dependencies, errors/recovery, permissions, tests and evidence, status FULLY_WORKING/PARTIAL/NON_WORKING/MISSING/UNVERIFIED. Only FULLY_WORKING with all essential acceptance evidence counts fully. Missing advertised requirements enter the denominator. Optional improvement suggestions are findings/recommendations, not new requirements. Establish stable feature IDs and candidate missing capabilities before scoring.

## Check catalog

For each topic T001–T100 and applicable pack, instantiate project-specific atomic checks with stable IDs, owner, acceptance criteria, required evidence (static/runtime), applicability, metric mapping and dependencies. Define checks before evaluation; split failures by independent acceptance criteria, not by duplicate symptoms. Domain packs specialize universal checks; reference an existing check when identical rather than double-counting. A pack-specific distinct check gets its own ID. Document N/A only where irrelevant, never when tools/time are lacking.

Save project profile, scope and ledgers using template 02. Coordinator freezes inventory revisions at the start of each phase and logs legitimate additions/deletions. No later file, feature or check may disappear without traceable reason.
