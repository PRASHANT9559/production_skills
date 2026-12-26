> **Enterprise Structure Navigation:** Covers **§6–§10** (Data/config/secrets, Docs, Testing, CI/CD & infra, Naming conventions). Prev: [02_stack_layouts.md](02_stack_layouts.md) · Next: [04_hard_limits_and_quality.md](04_hard_limits_and_quality.md)

## 6. Data, config, secrets, environments

- **Migrations:** numbered/timestamped, forward-only, reviewed like code, never edited after merge. Seeds separate from migrations.
- **Config:** one typed config object built at startup from env + defaults, validated, fail-fast if missing. No `process.env`/`std::env` scattered through code.
- **Environments:** `dev`, `staging`, `prod` differ only by config, never by code branches.
- **Secrets:** secret manager or CI secrets; `.env` is gitignored; `.env.example` lists every key.
- **Feature flags / remote config:** read through one abstraction in `core/`, not ad hoc.

---

## 7. Docs (`docs/`)

```
docs/
├── README.md              # index
├── architecture/
│   ├── overview.md        # system context + container diagram
│   └── diagrams/          # mermaid / plantuml sources
├── adr/                   # 0001-use-postgres.md, 0002-modular-monolith.md ...
├── api/                   # OpenAPI spec, endpoint notes
├── runbooks/              # deploy, rollback, incident, backup/restore
├── onboarding.md          # clone to running app
└── product/ (optional)    # requirements, user flows
```
- **ADR format:** Title, Status, Context, Decision, Consequences. Short. One decision per file.
- Every module with non-obvious behavior gets a short `README.md` in its folder.
- Docs that are not updated rot; keep them few and link them from root README.

---

## 8. Testing layout

- Unit tests mirror source structure (or are colocated, pick one and be consistent).
- Test pyramid: many unit, fewer integration (real DB via containers), few e2e.
- Shared fixtures/factories in `tests/support/` or `testing/` module, not copied around.
- Naming: `<unit>_<behavior>_<expected>` or `should_<behavior>_when_<condition>`.
- CI must run: format check, lint, type check, unit, integration, build, dependency audit.

---

## 9. CI/CD and infra

```
.github/workflows/
├── ci.yml                 # on PR: lint, test, build
├── release.yml            # on tag: build artifacts, publish
└── security.yml           # dependency + secret scan (scheduled)
infra/
├── terraform/ (modules/, envs/{dev,staging,prod})
├── docker/ (Dockerfile per app, docker-compose.dev.yml)
└── k8s/ or helm/
```
- Dockerfiles: multi-stage, non-root user, pinned base image versions.
- Branching: trunk-based or short-lived feature branches; protected `main`; required reviews via CODEOWNERS.
- Commits: Conventional Commits so changelog and versions can be automated.
- Versioning: SemVer for libs/APIs; build number for apps.

---

## 10. Naming and file design conventions

- **Folders:** lowercase, `kebab-case` or language idiom (`snake_case` Rust/Python/Dart, `camelCase` packages in Java/Kotlin). Be consistent per repo.
- **Files:** name by what it contains, not how it is used. `order_repository`, not `helpers2`.
- **No junk drawers:** avoid `utils/`, `misc/`, `common/` growing without limit. If `utils` passes ~10 files, group by purpose (`date/`, `string/`, `crypto/`) or move code to the owning feature.
- **No deep nesting:** aim for max 4-5 levels from `src/`. Flatten when a folder has one child.
- **Suffix by role** where the language idiom uses it: `*_service`, `*_repository`, `*_controller`, `*_dto`, `*Screen`, `*ViewModel`.
- **File header order:** imports (std, third-party, internal, relative), constants, types, main logic, private helpers.
- **One export concept per file;** index/barrel files only expose the intended public API.
- **Generated files:** isolate in `generated/` or mark with a header; exclude from lint and review.
- **Interfaces next to the consumer** (domain/application define; infrastructure implements).
