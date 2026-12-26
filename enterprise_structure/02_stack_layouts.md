> **Enterprise Structure Navigation:** Covers **§5** (Stack-specific layouts: Rust, Android/Kotlin, Flutter, Backend, Web frontend). Prev: [01_principles_and_repo_layout.md](01_principles_and_repo_layout.md) · Next: [03_config_docs_tests_ci.md](03_config_docs_tests_ci.md)

## 5. Stack-specific layouts

Use these when the stack is known. Adapt names, keep the ideas.

### 5.1 Rust (workspace)

```
repo/
├── Cargo.toml             # [workspace] members, shared [workspace.dependencies]
├── rust-toolchain.toml
├── rustfmt.toml
├── clippy.toml / deny.toml  # cargo-deny for licenses + advisories
├── crates/
│   ├── domain/            # pure types, no I/O
│   ├── core/              # use cases
│   ├── storage/           # sqlx / diesel repos, migrations
│   ├── api/               # axum handlers, routing, middleware
│   ├── ffi/ (or bindings/)# JNI / flutter_rust_bridge / uniffi surface, thin
│   └── cli/
├── apps/ or bins/         # thin binaries that only wire crates together
├── migrations/
└── tests/
```
- Each crate: `src/lib.rs` re-exports the public API; internals are `mod` private.
- Errors: one `error.rs` per crate using `thiserror`; binaries use `anyhow`.
- Keep FFI crate thin: convert types, call core, nothing else.

### 5.2 Android (Kotlin, multi-module)

```
repo/
├── app/                   # application module: Application class, DI graph, nav host
├── core/
│   ├── common/            # utils, result wrappers, dispatchers
│   ├── designsystem/      # theme, reusable Compose components
│   ├── network/           # Retrofit/Ktor setup
│   ├── database/          # Room
│   └── model/             # shared data classes
├── feature/
│   ├── player/
│   │   ├── api/ (optional public contracts)
│   │   └── impl/ -> ui/ (screens, viewmodels), domain/ (use cases), data/ (repos)
│   └── settings/
├── build-logic/ (convention plugins)
├── gradle/libs.versions.toml   # version catalog, single source of dependency versions
└── config/ (detekt, ktlint)
```
- One ViewModel per screen, UI state as a single immutable class, events one-way.
- Feature modules never depend on each other directly; go through `core` or `api` modules.
- Native/Rust code: `native/` or `rust/` folder with its own build script, loaded via a thin Kotlin wrapper.

### 5.3 Flutter (feature-first)

```
repo/
├── apps/ or (single app root)
├── lib/
│   ├── main.dart / bootstrap.dart
│   ├── app/               # MaterialApp, router, theme, DI setup
│   ├── core/              # errors, constants, network, storage, utils, widgets shared
│   ├── features/
│   │   ├── auth/
│   │   │   ├── data/ (datasources, models, repo impl)
│   │   │   ├── domain/ (entities, repo interfaces, usecases)
│   │   │   └── presentation/ (pages, widgets, state: bloc/riverpod)
│   │   └── profile/
│   └── l10n/
├── test/ (mirrors lib/), integration_test/
├── packages/ (Melos-managed local packages when app grows)
├── rust/ (if FFI) + flutter_rust_bridge config
└── analysis_options.yaml
```
- Generated code (freezed, json_serializable, FRB) is isolated or clearly marked; never hand-edit it.
- Secrets and API keys never in `lib/`; use build-time defines or a backend.

### 5.4 Backend (Node/TypeScript, Python, Go, Java)

Same feature-first pattern from section 4.2. Language flavours:
- **Node/TS:** `src/modules/<feature>/{controller,service,repository,dto,schema}.ts`, `src/common/`, `src/config/`.
- **Python:** `src/<package>/` layout (not flat), `pyproject.toml`, `tests/` outside src, `alembic/` for migrations.
- **Go:** `cmd/<binary>/main.go`, `internal/<feature>/...` (compiler-enforced privacy), `pkg/` only for truly public libs.
- **Java/Spring:** `com.company.product.<feature>.{api,application,domain,infrastructure}`.

### 5.5 Web frontend (Next.js / React)

```
src/
├── app/ (routes only, thin pages)
├── features/<feature>/{components,hooks,api,store,types}
├── components/ (shared, presentational UI)
├── lib/ (api client, utils, constants)
├── styles/
└── tests/ or colocated *.test.tsx
```
Pages compose features; features do not import each other's internals.
