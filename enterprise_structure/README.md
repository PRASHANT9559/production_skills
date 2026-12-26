# Enterprise Project Structure Pack (Modular)

Modular split of [`SKILL.md`](../reference/enterprise_structure_original.md) (`enterprise-project-structure`), packaged inside `Production_Audit/` as an optional design & structure-review add-on without modifying Universal Production Audit v2.0 core files.

Use this pack whenever scaffolding, reviewing, refactoring, or reorganizing a repository, monorepo, workspace, backend, mobile app, web app, CLI, library, or microservice — including checking hard limits on file length and folder grouping.

## Quick start

- **New project / scaffold:** read `01` → `02` (relevant stack only) → `03` → `04`.
- **Structure review / refactor (audit-only):** read `01` + `04` (and `02` for the matching stack), then produce the findings and green-build migration plan without moving unrelated files.
- **Before creating or editing files:** load [04_hard_limits_and_quality.md](04_hard_limits_and_quality.md) (§11 line limits & max-4-related-files rule).

## File routing table

| File | Sections | Purpose | When to load |
| --- | --- | --- | --- |
| [01_principles_and_repo_layout.md](01_principles_and_repo_layout.md) | Metadata, §1–§4 | Core principles, monorepo/polyrepo strategy, root layout, universal feature-first layout | Always |
| [02_stack_layouts.md](02_stack_layouts.md) | §5 (5.1–5.5) | Stack layouts: Rust, Android/Kotlin, Flutter, Backend (Node/Python/Go/Java), Web (Next.js/React) | Stack matches |
| [03_config_docs_tests_ci.md](03_config_docs_tests_ci.md) | §6–§10 | Data/config/secrets/envs, docs/ADRs, testing layout, CI/CD & infra, naming conventions | Scaffolding / reviews |
| [04_hard_limits_and_quality.md](04_hard_limits_and_quality.md) | §11–§15 | Hard file-size & max-4-related-files limits, quality gates, anti-patterns, workflow, final checklist | Creating, editing, or auditing code |

Original file (byte-for-byte backup): [../reference/enterprise_structure_original.md](../reference/enterprise_structure_original.md).

## Coexistence with Production Audit v2.0

- Complements [`../modules/01_code_quality.md`](../modules/01_code_quality.md) (T001–T010) and [`../modules/02_architecture.md`](../modules/02_architecture.md) (T011–T020, especially T012 folder/file structure and T013–T014 separation/coupling).
- In `AUDIT_ONLY` mode, use §11–§15 to **report** violations and propose a migration plan — do **not** split, rename, or move source files without explicit approval.
- Project-specific limits (`CONTRIBUTING.md`, `AGENTS.md`, lint config, or user instructions) override §11 defaults.
