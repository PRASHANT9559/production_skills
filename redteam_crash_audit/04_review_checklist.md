> **Red Team & Crash Audit Navigation:** Covers **Part 4** (Universal review checklist A–H). Prev: [03_discovery_and_prescan.md](03_discovery_and_prescan.md) · Next: [05_domain_modules.md](05_domain_modules.md)

# PART 4 — Universal review checklist (A–H)

For each applicable check, inspect the real implementation and record the result, or mark `BLOCKED`/`NOT_APPLICABLE`. Do not copy this checklist into the report as findings.

### A. Functional and application logic

- Follow every registered route, major UI action, callback, form submission, permission request and user journey to its actual implementation.
- Detect dead buttons, empty handlers, TODO stubs, fake/demo/mock/hard-coded production data, placeholder success responses, unreachable logic, disconnected UI actions and inconsistent navigation.
- Check null handling, types, parsing, validation, boundary conditions, empty/negative/large input, duplicate actions, invalid IDs, missing data and unexpected API shapes.
- Compare loading/error/empty/success UI states with real outcomes; identify swallowed exceptions, false success, stuck spinners and missing retries where a contract requires them.
- Verify business-rule consistency, state transitions, persistence, idempotency, cancellation and recovery; distinguish UI-only validation from actual domain enforcement.
- Check date/time, locale, currency/decimal handling, rounding, i18n, serialization, IDs and data integrity when relevant.

### B. Flutter/Dart crash forensics

Trace startup, navigation, app lifecycle, screen disposal, async work, rendering, background operations and platform calls. Check:

- Initialization and `late`/null assertion/cast failures, invalid list/map access, index/range errors, unsafe parsing and unexpected dynamic response types.
- Asynchronous errors, uncaught futures, lifecycle races, use of stale `BuildContext`, `setState` after disposal, subscriptions/timers that outlive owners, overlapping operations and disposal ordering.
- Provider/Riverpod/BLoC/GetX or other state-management initialization, missing dependencies, invalid state assumptions and rebuild loops.
- Constraints/layout failures, missing/corrupt assets, route argument mismatches, unsupported features, permission denial, plugin availability and native exceptions.
- Connection failures, malformed data, file/DB errors, incomplete migrations, permission changes, interrupted writes, cold startup, resume/background and offline/online transitions.
- Native channel contract mismatches, FFI pointer/length ownership, null results, memory lifetime and ABI compatibility where applicable.
- Release-only and platform-specific differences; debug assertions are not necessarily release crashes.

For each candidate, verify reachability and handling; never promote a checklist hit into a crash finding without the crash proof standard in Part 6.

### C. Mobile and client-side security

Review defensive controls grounded in application trust boundaries:

- Authentication/session lifecycle, logout, refresh, account switching, expired sessions and local authentication semantics.
- Access-control design, resource ownership, role/tenant boundaries, route visibility versus actual authorization; inspect server-side rules only when available.
- Sensitive data minimization, local storage, secure storage use, cache policy, backups, logs, screenshots, clipboard, notifications and crash telemetry.
- Secret handling, build-time configuration, environment separation and accidental credential packaging (redact all evidence).
- Transport configuration, certificate validation, insecure defaults, network error handling and sensitive parameters.
- Untrusted inputs, serialization, file/path handling, media import/export, WebView and deep-link validation, malicious/malformed content handling.
- Platform permissions, exported components, intent/deep-link handling, entitlements, debug/release settings, plugin boundaries.
- Cryptographic API use and key handling; replay/duplicate-action protection where the application contract requires it.
- Third-party SDK initialization, permissions, privacy settings, tracking consent, dependency version/provenance and platform compatibility.
- Abuse resistance and server-side validation requirements. Do not conclude the server is vulnerable based on missing client checks or an inaccessible implementation.

Optional mapping to OWASP MASVS/MASTG, CWE or relevant controls only if descriptions/IDs are verified. Do not claim compliance or unsupported scores.

### D. API, data, persistence and integrations

- Trace API endpoints to their consumers; validate configured environment, request/response contracts, HTTP status handling, timeouts, cancellation, pagination and retry behavior.
- Check schema/model alignment, nullability, versioned migrations, transactions, rollback, duplicate writes, sync conflicts, cache invalidation and stale/offline data.
- Inspect database/storage rules, authorized RPC/edge/cloud functions and backend code included in scope; verify role, tenant and ownership enforcement separately at each boundary.
- Review local persistence, encryption requirements, file lifetime, cleanup and recovery after interrupted operations.
- Examine integration callbacks/webhooks only in included local code; do not trigger real transactions or external systems.

### E. Performance, resource use and reliability

- Look for excessive rebuilds, blocking main-isolate work, unbounded lists/caches, repeated requests, excessive work inside `build`, inefficient image decoding, unnecessary serialization and uncontrolled concurrency.
- Review memory/resource release: subscriptions, controllers, isolates, sockets, files, DB handles, platform resources and FFI allocations.
- Check lifecycle behavior, offline/flaky networks, cancellation, backpressure, retry storms, timeouts and error recovery.
- Distinguish measured bottlenecks from code-proven inefficient behavior and hypotheses needing profiling. Do not invent FPS, latency, RAM, battery, ANR or startup metrics.

### F. UI, UX, accessibility and localization

- Validate navigation, screen/action consistency, responsive behavior, text overflow, keyboard/inset handling, permission-denied states, empty/error/loading states, contrast and accessible semantics.
- Review keyboard/focus, screen-reader labels, touch targets, text scaling, locale fallback, RTL and orientation.
- Do not claim a visual defect was observed without screenshots, widget tests, explicit layout evidence or recorded execution. Mark runtime-only checks blocked when unavailable.

### G. Build, release, native and dependency review

- Inspect declared assets, package/SDK constraints, plugin versions, platform targets, app IDs/flavors, manifest/Gradle/Xcode/web settings, CI/release steps and configuration differences.
- Inspect actual dependency graph and lockfile, incompatible API usage, unused/duplicated integrations and unresolved imports.
- Identify reproducible compilation, analyzer and test failures; classify analyzer notices separately from defects.
- Distinguish missing local toolchain/SDK/artifact from an actual code/build configuration defect.
- Report unsupported or untested platforms clearly.

### H. Maintainability and test adequacy

- Review duplicate business policies, tight coupling, architecture/DI problems, missing error contracts and unreachable/dead code only when their concrete consequence can be shown.
- Check unit/widget/integration tests and assertions; identify missing high-risk regression cases based on actual behavior.
- Separate confirmed issues from recommendations. Do not produce low-value stylistic lists or treat low coverage alone as a security vulnerability.
