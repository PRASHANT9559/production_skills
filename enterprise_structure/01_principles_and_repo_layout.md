---
name: enterprise-project-structure
description: How real-world professional and enterprise teams design project folder structure, module boundaries, file layout, naming, max lines per file, max files per folder, docs, config, tests, CI/CD and infra. Use this skill whenever the user asks to scaffold, create, review, refactor or reorganize a project, repo, monorepo, workspace, backend, mobile app, web app, CLI, library or microservice, or asks "folder structure kaisa hona chahiye", "project architecture", "production-ready structure", "clean architecture layout", "where should this file go", or "enterprise level setup", even if they never say the word "enterprise". Also use it before generating any multi-file project so the output looks like a real company codebase and not a tutorial demo.
---

> **Enterprise Structure Navigation:** Covers Metadata, Intro, **§1–§4** (Core principles, Repo strategy, Root layout, Universal internal layout). Start at [README.md](README.md) · Next: [02_stack_layouts.md](02_stack_layouts.md)

# Enterprise Project Structure

Goal: when you create or review a project, produce a structure that a new engineer
at a real company could navigate in 10 minutes, that 20+ people could work in
without constantly conflicting, and that can grow for years without a rewrite.

A real enterprise structure is not "more folders". It is **clear boundaries,
predictable locations, and enforced dependency direction**. If a folder or file
does not earn its place, do not create it.

---

## 1. Core principles (apply these before any layout)

1. **Predictability over cleverness.** Same kind of thing lives in the same kind
   of place, across every module. A new person should guess the path correctly.
2. **Separation of concerns.** Business logic, I/O (DB, network, UI), config and
   wiring are separate. Business rules never import framework or UI code.
3. **Dependency rule.** Dependencies point inward: `UI/transport -> application
   -> domain`. Domain depends on nothing. Infrastructure implements interfaces
   that domain/application define.
4. **Organize by feature (domain) first, by layer second.** `orders/`, `billing/`,
   `auth/` at the top, layers inside each. Pure `controllers/ models/ services/`
   at the top level becomes unmaintainable past ~30 files.
5. **Small, single-purpose files and small folders.** One main concept per file.
   Hard limits on file length and on related files per folder are in section 11;
   follow them every time.
6. **Explicit public surface.** Each module exposes a small API (index/mod/barrel
   file) and hides internals. Other modules import only from that surface.
7. **Everything reproducible.** One command to set up, run, test, lint, build.
   No tribal knowledge.
8. **Config and secrets live outside code.** Environment-driven, validated at
   startup, never committed.
9. **Docs live next to code and are versioned with it.** Decisions are written
   down (ADRs), not remembered.
10. **Automate the rules.** Lint, format, dependency checks, tests and security
    scans run in CI. Structure that is not enforced decays.

---

## 2. Decide the repo strategy first

| Situation | Choose |
|---|---|
| One product, several apps/services sharing code, one team or tightly coupled teams | **Monorepo** (workspace tooling: Cargo workspace, Gradle multi-module, pnpm/Nx/Turborepo, Melos) |
| Independent services, separate teams, separate release cycles | **Polyrepo** (one repo per service) plus a shared contracts/lib repo |
| Single small deployable | **Single repo, single package**, modular inside |

Default recommendation for a solo dev or small team with several related
products: **monorepo with clear `apps/` and `packages/` split**. State the choice
and the reason in one line when you scaffold.

Also decide: **modular monolith first, microservices only when forced** (separate
scaling, separate teams, separate failure domains). Do not suggest microservices
for a project that has not outgrown a modular monolith.

---

## 3. Root of the repository

Every serious repo has these at the root (include what applies, skip what does not):

```
project-root/
├── README.md              # what it is, quickstart (<5 min), links to docs
├── LICENSE                # or proprietary notice
├── CONTRIBUTING.md        # branching, commit style, PR rules, how to test
├── CHANGELOG.md           # human-readable, keep-a-changelog style
├── SECURITY.md            # how to report vulnerabilities
├── CODEOWNERS             # who must review which paths (in .github/ or root)
├── .gitignore
├── .editorconfig          # indentation, line endings, charset
├── .env.example           # every env var documented, no real secrets
├── Makefile / justfile / Taskfile.yml   # one-command entry points
├── docs/
├── scripts/
├── .github/ (or .gitlab/)
│   ├── workflows/         # CI: lint, test, build, release
│   ├── ISSUE_TEMPLATE/
│   └── pull_request_template.md
└── (source folders, see below)
```

Rules for the root:
- Keep it **short**. Root should be scannable on one screen.
- Tool configs (lint, format, tsconfig, rustfmt, detekt, etc.) sit at root or in a
  single `config/` folder, not scattered.
- Lockfiles are committed (`Cargo.lock` for apps, `pnpm-lock.yaml`, `pubspec.lock`
  for apps, `gradle.lockfile` if used).

---

## 4. Universal internal layout

### 4.1 Monorepo skeleton

```
repo/
├── apps/                  # deployable things (each has its own entrypoint)
│   ├── api/
│   ├── worker/
│   ├── web/
│   └── mobile/
├── packages/ (or crates/, libs/)   # shared, versioned internal libraries
│   ├── domain/            # pure business types and rules
│   ├── shared-utils/
│   ├── ui-kit/
│   └── api-contracts/     # OpenAPI / protobuf / JSON schema, source of truth
├── infra/                 # Terraform / Pulumi / Helm / k8s / docker
├── tools/ or scripts/     # dev tooling, codegen, release scripts
├── docs/
└── tests/ (e2e, integration at system level)
```

### 4.2 Inside one service/app: feature-first with layers

```
src/
├── main.* / app.*         # entrypoint, only wiring: load config, build deps, start
├── config/                # typed config loading + validation
├── core/ (or common/)     # cross-cutting: errors, logging, result types, utils
├── modules/ (or features/)
│   ├── orders/
│   │   ├── domain/        # entities, value objects, business rules, repo interfaces
│   │   ├── application/   # use cases / services / commands / queries
│   │   ├── infrastructure/# DB repos, external API clients, mappers
│   │   ├── presentation/  # HTTP handlers / controllers / UI screens / DTOs
│   │   └── index.*        # public API of the module
│   ├── billing/
│   └── auth/
├── shared/ or platform/   # db connection, http client, message bus, cache adapters
└── migrations/ (or db/)   # versioned, forward-only schema changes
tests/
├── unit/                  # mirrors src/ structure
├── integration/           # real DB / real HTTP, containers
└── e2e/                   # full user flows
```

What each layer may import:

| Layer | May depend on | Must not depend on |
|---|---|---|
| domain | nothing (std lib only) | frameworks, DB, HTTP, UI |
| application | domain | infrastructure, presentation |
| infrastructure | domain, application interfaces | presentation |
| presentation | application, domain DTOs | infrastructure directly |

Do not apply full 4-layer ceremony to tiny CRUD modules. **Scale the structure to
the module's complexity**: a simple module can be `handler + service + repo` in
three files. Mention this when you simplify.
