# 07 — Language and framework specific engineering rules

Select only the detected or explicitly requested stack subsections and actual runtime versions. Do not mix incompatible idioms, impose a new framework or invent APIs. Match existing manifests, lint/build settings and architectural conventions. Examples of commands below are illustrative **only if installed, permitted, and appropriate for the audited checkout**; inspect project scripts and select isolated test paths before execution. No dependency installation, network calls or forbidden device commands.

## A — Flutter / Dart

- Use the existing state architecture (Bloc, Riverpod, Provider or other); separate rendering from domain operations, avoid unrelated state duplication and unbounded global providers. Every button/gesture must call the intended action and reflect actual output.
- Use explicit result/state transitions for loading/empty/error/success/cancel/offline as applicable; handle stale async responses and duplicate submission. Verify mounted/lifecycle before updating widgets or accessing context after await.
- Split cohesive widgets, not arbitrary lines; avoid expensive work within build, unnecessary rebuilds and unbounded lists. Prefer lazy list rendering and appropriate isolate/native worker for expensive CPU/IO; verify serialization and lifecycle cost.
- Dispose animation/controllers, stream subscriptions, timers and isolates; verify navigation/return, process death, orientation, text scaling, accessibility and permission denial.
- Validate real files/outputs through Dart/native bridges rather than toast success. Flutter release/ABI/device compatibility must be verified when promised; debug-only behavior cannot prove release.
- Evidence: existing analyzer, check-only formatter, unit/widget/integration tests, actual supported device/emulator and release profile as authorized (e.g., `flutter analyze`, `flutter test`, `dart format --output=none --set-exit-if-changed` in appropriate scope). Missing SDK/device is UNVERIFIED.

## B — Rust / native systems

- Prefer ownership/borrowing and clear lifetimes; avoid unnecessary clone, allocations and repeated UTF-8/JSON copies after measuring critical paths. Use bounded buffers/streams; choose collection types from input constraints.
- Return meaningful Result/Option or project's error type, not panic/unwrap on untrusted input; document invariants for intentional assertions. Avoid silent error conversion or integer overflow; verify platform-dependent sizes.
- Review every unsafe operation in affected code for explicit invariants, aliasing, initialization, alignment, bounds, lifetime, ownership and thread safety. Encapsulate unsafe only as needed; prefer safe abstractions with proven contracts.
- At FFI/JNI boundaries, define ABI/layout/version, nullability, lengths, calling convention, allocation/free ownership and panic/exception policy. Do not let unwinding cross an incompatible boundary; choose mitigation matching panic strategy and target. Verify actual native integration, not just signatures.
- Use RAII/disposal and explicit cancellation; avoid blocking async executors/UI. Inspect lock order, shared state, Send/Sync and task/pool bounds. Tune only from evidence, not speculative unsafe optimizations.
- Evidence: existing workspace features and locked toolchain, check-only format/lint, focused unit/integration tests (e.g., `cargo fmt --check`, `cargo clippy --locked --offline`, `cargo test --locked --offline` if permitted/cached). Test ABI/linking and actual supported app variants separately. Do not weaken lint or mutate lockfiles to pass.

## C — Kotlin / Android / JVM

- Respect lifecycle-aware coroutine scopes, structured concurrency, cancellation and main-thread UI rules. Move blocking work off main thread when appropriate and propagate errors through actual state.
- Use explicit nullable handling, sealed state/result types when consistent with conventions, and avoid unchecked casts or non-null assertions on external data. Keep business rules out of UI/Activity glue.
- Validate permissions and denied/revoked behavior, scoped storage, background service limits, intent exposure, app process death and Android version/vendor differences.
- For JNI, manage references/thread attachment, ownership/lifetime, exception mapping and native ABI packaging. Verify shrinker/keep rules and release builds; do not assume debug covers release.
- Evidence: existing Gradle test/lint tasks, unit/instrumentation tests, device lifecycle and release variant checks. Use offline/cached builds only if allowed; no device command in restricted Termux.

## D — C / C++ and native codecs

- Initialize data, validate lengths/alignment/bounds, use explicit ownership and RAII/smart pointers where language/project supports them; pair allocations with the correct allocator/deallocator.
- Avoid out-of-bounds, use-after-free, double-free, signed overflow, unsafe casts and data races. Document critical numeric and buffer invariants; prefer vetted standard types/algorithms over ad hoc low-level replacements.
- Preserve ABI, symbol visibility, layout/packing, calling conventions, exception and thread contracts. Confirm codecs/parsers handle malformed/truncated/large input, resource limits and actual output correctness.
- Evidence: existing compiler flags, CMake/Make tests, suitable sanitizer/static checks in an isolated environment if available, actual cross-platform linking. An unavailable sanitizer is UNVERIFIED, not proof of memory safety.

## E — Web / TypeScript / JavaScript / Next.js

- Enforce typed contracts with runtime validation for network/user input. Use consistent error responses and server-side authorization; client validation/guards are not trust boundaries.
- Keep server secrets and privileged logic out of client bundles. Respect rendering/data-fetch boundaries, cache scope/identity and invalidation. Observe explicit loading/empty/error states, accessible inputs and supported browser variants.
- Avoid redundant fetching/re-rendering, large bundles and blocking interaction; measure production build and representative network/device. Do not fake network results or claim frontend session means server accepted changes.
- Evidence: existing package scripts, typecheck/lint/test/build in permitted local environment; browser tests verify actual UI→API→result. No package upgrade or automatic install solely to run checks.

## F — Backend / Python / Go / JVM / Rust API

- Maintain authoritative request/response contract, authentication/authorization per object/tenant, validation, idempotency, transaction boundaries, structured error/status and version compatibility.
- Bound worker/connections/queues/timeouts/retries; no blocking on async hot paths. Use pagination and appropriate query/index strategies, graceful shutdown and minimal sensitive logs.
- Respect existing service and deployment budget; no new queue/cache/service or external API without need and approval. Validate actual persistence and side effects with disposable test dependencies.
- Evidence: project-specific static/type/lint and unit/contract/integration tests, safe local requests, representative load only when authorized. No real payments/emails/production scanning.

## G — PostgreSQL / SQLite / local storage / data engineering

- Verify schema/code agreement, keys, nullability, constraints, tenant/owner scope, parameterized queries, transactional effects and migration versioning.
- Measure with representative isolated data, query plans and bounded workloads; avoid N+1 and full scans where problematic. Justify index/partition overhead instead of adding indiscriminately.
- Use proper numeric precision/units; protect against duplicate records, partial writes, stale caches and concurrent conflicts. Backup/restore and migrations require test copies and explicit authorization for actual data changes.
- For local-first apps, verify unsupported/offline behavior, file/DB integrity, local identity and no unintended cloud requests.
- Evidence: disposable DB or file fixture, real schema constraints, plan/output, migration/restore and consistency checks. Never test destructive commands on production.

## H — On-device AI, documents and media

- Trace actual model/codec/algorithm, input preprocessing, output postprocessing and source/version identity. Never return canned inference, dummy measurements or placeholder processing as real.
- Verify output using representative labeled data or independent parser/reader, per-format constraints, accuracy/tolerance, large inputs and error cases. Label uncertain inference, estimates and unsupported inputs honestly.
- Measure model/package size, peak RAM, latency, thermal behavior and actual supported runtime/operator/backend; use streaming/tiling or quantization only after output quality checks. No cloud/API fallback unless authorized.
- See relevant domain packs F, K, P and Q for additional tests; record distinct checks, not duplicate scores.

## Cross-language rule

If a feature crosses multiple stacks, read the matching sections together and test its actual user trigger, bridge/transport, computation, data effect and final response. A pass on each separate unit does not prove integration. Record where testing was unavailable and explicitly limit claims.
