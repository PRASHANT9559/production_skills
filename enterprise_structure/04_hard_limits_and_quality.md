> **Enterprise Structure Navigation:** Covers **§11–§15** (Hard limits: file size & max 4 related files, Quality gates, Anti-patterns, Workflow, Final checklist). Prev: [03_config_docs_tests_ci.md](03_config_docs_tests_ci.md) · Index: [README.md](README.md)

## 11. Hard limits: file size and folder grouping

These are **strong default limits calibrated by project tier** (see §11.4 and [`../orchestration/04_conflict_resolution.md`](../orchestration/04_conflict_resolution.md)). Follow them whenever you create or edit code unless project policy or complexity-tier calibration justifies different thresholds. Goal: any file can be understood in one read, and any change touches one small, obvious place.

### 11.1 Max code per file

| Thing | Target (soft) | Must split (hard) |
|---|---|---|
| Any source file (Dart, Kotlin, Rust, TS, Python, Go...) | up to 200 lines | **300 lines** |
| Flutter screen / widget file | up to 150 lines | **250 lines** |
| One class / struct / impl block | up to 150 lines | 200 lines |
| One function / method | up to 30 lines | 50 lines |
| Flutter `build()` method | up to 40 lines | 60 lines |
| Test file | up to 250 lines | 400 lines |

Other limits:
- Max 5 parameters per function; beyond that, pass a small config/params object.
- Max 3 levels of nesting (if/for/match inside each other); extract a function or use early returns.
- One main concept (one screen, one class, one use case) per file.
- Flutter: do not hide UI in many `_buildSomething()` helper methods inside a giant
  State class. Extract them as **separate widget classes in their own files**.

How to count: total lines of the file, excluding generated code.

**Exempt** from line limits: generated files (`*.g.dart`, `*.freezed.dart`,
flutter_rust_bridge/uniffi output, protobuf output), localization files, pure
constant/data tables, SQL migrations, test fixtures/snapshots. Mark generated
folders clearly.

What to do at each limit:
- **At the target:** do not stop, but plan the split. Do not pile new features into this file.
- **At the hard limit:** split **before** adding the next change. Never "just add
  20 more lines" to a file already over the limit.

How to split a big file (in this order):
1. Move UI pieces / sub-views into their own widget files.
2. Move state and business logic into a controller / ViewModel / bloc / service file.
3. Move models, constants, and helpers into their own small files.
4. What remains (the screen file) only composes the parts.

### 11.2 Folder grouping rule: max 4 related files together

Related files = files that share one feature/category (same prefix or same subject,
like `analytics_*`).

- **If 4 or more related files would sit in the same folder, create a folder named
  after the group and move them all inside.** So at most 3 loose files of one group
  ever stay in the parent folder, and a folder never holds more than 4 files of one group.
- Inside the new folder, **drop the repeated prefix**, keep the role suffix
  (`_screen`, `_service`, `_repository`, `_widget`...).
- **Number-based names are banned**: `analytics_1_screen.dart`, `part2.dart`,
  `screen_final2.dart`. Name files by what they contain: `overview_screen.dart`,
  `trends_screen.dart`.
- The rule is **recursive**: if `analytics/` itself collects 4 related files
  (e.g. all chart widgets), they get their own folder `analytics/charts/`.
- When files move, fix all imports and exports **in the same change**. Do not leave a
  half-moved structure.
- Barrel/index files (`index.ts`, `mod.rs`, `analytics.dart` exporting the folder)
  and generated files do **not** count toward the 4.
- Tests mirror the source folders and follow the same rule.
- If a folder ends up with more than ~8 direct children in total (files + folders),
  regroup them under higher-level concepts instead of growing the folder.
- Do not create a folder for a group that has fewer than 4 files. No empty or
  single-file folders "for later".

Example, Flutter:

```
BEFORE (breaks the rule)               AFTER
lib/screen/                            lib/screen/
├── analytics_1_screen.dart            ├── analytics/
├── analytics_2_screen.dart            │   ├── overview_screen.dart
├── analytics_3_screen.dart            │   ├── trends_screen.dart
├── analytics_4_screen.dart            │   ├── reports_screen.dart
├── profile_screen.dart                │   └── export_screen.dart
└── settings_screen.dart               ├── profile_screen.dart
                                       └── settings_screen.dart
```

Example, one oversized screen (800 lines) split with both rules applied:

```
lib/screen/analytics/
├── analytics_screen.dart          # composition only, under 150 lines
├── analytics_controller.dart      # state + logic
├── analytics_state.dart           # immutable state class
└── widgets/                       # 4+ widgets -> own folder
    ├── summary_card.dart
    ├── trend_chart.dart
    ├── filter_bar.dart
    └── report_list.dart           # a 5th widget -> group into widgets/charts/ etc.
```

Same rule in other stacks:
- **Rust:** 4+ related modules -> `feature/` directory with `mod.rs` (or `feature.rs`) re-exporting.
- **Kotlin/Android:** 4+ related classes -> sub-package; keep module-level `feature/<name>/` split.
- **TS/React:** 4+ related components -> `components/<group>/` with an `index.ts`.

### 11.3 Procedure to follow every time you create or edit files

1. **Before editing a file:** check its current length. If the planned change would push it
   past the hard limit, split first, then make the change.
2. **Before creating a file:** list siblings in that folder. If the new file would be the 4th
   related file, create the group folder, move the existing ones, rename them
   without prefixes or numbers, fix imports, then add the new file.
3. **Name by content**, never by sequence number.
4. **Tell the user** in the reply what was split or moved, in one or two lines.
5. **Existing messy repo:** fix the area you are touching (leave it cleaner than found).
   Do not silently reorganize unrelated files. Propose a separate refactor step for the rest,
   keeping the build green at each step.

### 11.4 Complexity-tier calibration & project-specific overrides

These numbers are **defaults**, not blind rigid blockers. Match thresholds to project complexity and team size, and always honor explicit repo overrides (`CONTRIBUTING.md`, `AGENTS.md`, lint config, or user instructions):

| Tier | Source file soft / hard | Folder grouping default | Notes |
| --- | --- | --- | --- |
| **Solo / Prototype** | 300 / 450 lines | Split at ~6+ related files | Optimize for velocity; still avoid true god files |
| **Standard Product** _(default)_ | 200 / 300 lines (UI: 150 / 250) | Max 4 related files loose | Balanced default used in §11.1–11.2 |
| **Enterprise / Multi-team** | 150 / 250 lines | Max 4 related files loose | Strict ownership, parallel PR hygiene |

- **Idiomatic exceptions:** cohesive state machines, exhaustive `match`/`switch` handlers, platform adapters, and single-module Rust/Go files that lose clarity if artificially sliced may exceed the soft target when documented.
- **Audit severity:** in `AUDIT_ONLY` reviews, exceeding default line/grouping limits alone is a **`P2`/`P3` maintainability finding** (only when concrete comprehension, churn, or coupling risk is shown) — never a `P0`/`P1` release blocker.

---

## 12. Quality gates and ownership

- Formatter + linter configured and enforced in CI (not optional locally).
- Architecture tests where possible (ArchUnit, `cargo-deny`/module visibility, dependency-cruiser, import-linter) to block forbidden imports.
- Static analysis and dependency/license audit on every PR.
- `CODEOWNERS` maps folders to teams so the right people review.
- Observability scaffold from day one: structured logging, request IDs, metrics, health endpoint.

---

## 13. Anti-patterns to avoid (call them out when you see them)

- Flat `src/` with 50+ files; or only-by-layer folders at huge scale.
- Business logic inside controllers, widgets, or DB models.
- UI/framework imports inside domain code.
- Circular dependencies between modules.
- God files (`utils`, `manager`, `helper`, `main`) and any file past the hard limit in section 11.
- Numbered file names (`screen_1`, `part2`) and 4+ related files loose in one folder.
- Config read from random places; secrets or keys committed.
- Copy-pasted code across apps instead of a shared package.
- Over-engineering: 6 layers and 40 interfaces for a 3-screen app.
- Folders created "for later" that stay empty.
- Structure that exists only in the author's head (no README, no ADR).

---

## 14. How to apply this skill (workflow)

1. **Clarify minimal context** (only what you cannot infer): product type, stack, team size, deployables (mobile/web/api/worker), data store, scale expectations. If missing, state your assumptions in one or two lines and proceed rather than interrogating.
2. **Pick strategy:** monorepo vs polyrepo, monolith vs services, feature list for top-level modules.
3. **Scale the structure to the project.** Small/solo: lean version of sections 3-4. Team/product: add docs, CI, infra, CODEOWNERS, ADRs. Say which tier you chose.
4. **Output the tree first** (annotated with one-line comments), then explain the **why** for non-obvious choices and the **dependency rules**.
5. **Respect section 11 limits while writing code:** check file length and sibling count before every create/edit.
   **Create real files when asked to scaffold:** entrypoint, config loader, one example module end to end, one test, README, `.gitignore`, `.env.example`, CI workflow, task runner. Placeholders only where truly unknown, clearly marked `TODO`.
6. **When reviewing an existing repo:** list what is good, what violates the principles above (with paths), and a **step-by-step migration plan** that keeps the build green at every step. Never propose a big-bang rewrite.
7. **Finish with a short checklist** the user can verify (section 15).

Output style for answers: tree in a code block, short bullets for rules, tables only for comparisons. Keep explanations concise and concrete; no generic theory.

---

## 15. Final checklist

- [ ] A new developer can clone, run, and test using README alone
- [ ] Top-level folders map to apps/features, not to technical clutter
- [ ] Dependency direction is documented and enforced
- [ ] No business logic in UI/transport layers
- [ ] Config typed and validated; secrets outside repo; `.env.example` present
- [ ] Migrations versioned; schema changes reviewed
- [ ] Tests mirror structure; CI runs lint, test, build, audit
- [ ] Docs: README, architecture overview, ADRs for key decisions
- [ ] `CODEOWNERS`, PR template, contribution guide exist (team projects)
- [ ] No god files, no junk-drawer folders, no empty placeholder folders
- [ ] No file over its hard line limit (generated files excepted)
- [ ] No folder holds 4+ related files of one group; no numbered file names
- [ ] Structure is as simple as the project allows, not simpler
