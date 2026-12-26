> **Red Team & Crash Audit Navigation:** Covers **Part 2** (Discovery, architecture map, coverage ledger, Stage 1 JSON) and **Part 3** (Deterministic pre-scan patterns 3A/3B). Prev: [02_auditor_contract_and_rubrics.md](02_auditor_contract_and_rubrics.md) · Next: [04_review_checklist.md](04_review_checklist.md)

# PART 2 — Discovery and architecture mapping

Start by recording project root, git revision and dirty status (if Git exists), Flutter/Dart SDK information if available, timestamp and observed platform support. Unavailable tooling is not a project failure — mark the check blocked.

## 2.1 Inventory first-party scope

Inspect and enumerate the actual repository, including when present:

- `pubspec.yaml`, `pubspec.lock`, `analysis_options.yaml`, workspace/monorepo definitions, SDK pinning, CI and release configuration.
- `lib/`: entry points, widgets, routes, services, domain/data layers, repositories, models, providers/controllers/notifiers/BLoCs, dependency injection, generated-code boundaries.
- `test/`, `integration_test/`, fixtures, mocks, test utilities and test configuration.
- `android/`, `ios/`, `web/`, `windows/`, `macos/`, `linux/`: platform configs, permissions, signing references (never secret values), channel handlers, plugin integration and native code.
- Native code and FFI bridges (Rust/C/C++/Kotlin/Swift), scripts and shared packages when actually included.
- Local backend, DB schema/migrations, security policies/rules, API contracts, auth/email/storage/integration code if present and authorized.
- Assets and declared resources, local environment/config templates, feature flags, build flavors, localization and analytics/crash-reporting config.

Exclude heavy build caches, binaries and vendored third-party source by default, but inspect manifests and generated integration boundaries relevant to findings. Explain exclusions.

## 2.2 Architecture map

Build a map from files, imports, registrations, routes, data models, API calls, state and execution paths:

- Entry point(s), initialization sequence, runtime dependencies and environment selection.
- Public/protected screens, deep links, navigation guards, role/tenant checks.
- State ownership, data lifecycle, caches, local storage, network and background tasks.
- Trust boundaries, sensitive data flows, shared services and critical user journeys.
- Frontend/backend responsibilities and places where server enforcement is required but cannot be observed.
- Native/platform boundaries: Flutter ↔ platform channels, Flutter ↔ FFI, app ↔ WebView, app ↔ local storage, app ↔ external services.

Include a Mermaid diagram when meaningful and grounded in actual code.

## 2.3 Coverage ledger (required)

Maintain actual counts, not guessed percentages:

| Module / file or path group | Enumerated files | Reviewed | Partial / blocked | Exclusions and reasons |
|---|---:|---:|---|---|

Also record:

- all first-party files reviewed or partially reviewed;
- generated/vendor/build artifacts excluded and why;
- files that could not be opened/decoded;
- checks marked `BLOCKED` or `NOT_APPLICABLE`.

Do not claim 100% coverage, full security, crash-freedom or production-readiness unless the ledger supports it.

## 2.4 Project fingerprint (Stage 1 JSON)

Use this when running the pipeline; for agent mode, keep the same facts in working notes and report Section 2.

```json
{
  "project_types": ["ecommerce|saas|social|fintech|education|game|ai|offline_utility|backend_api|healthcare|booking|other"],
  "stack": ["flutter", "kotlin", "rust", "supabase", "firebase", "postgres", "node"],
  "entry_points": ["file:symbol that runs first / main API routes / deep link handlers"],
  "trust_boundaries": ["client<->server", "app<->native(FFI)", "app<->webview", "app<->local storage"],
  "crown_jewels": ["what an attacker would want, max 6"],
  "platforms": ["android", "ios", "web", "..."],
  "evidence": ["file names/lines supporting each decision"],
  "not_provided": ["important files/config not received, e.g. server code, RLS policies"]
}
```

Use only facts present in supplied files. If unsure of a project type, omit it.

---

# PART 3 — Deterministic pre-scan patterns

Run regex/text search where allowed. **These are candidates only, not findings.** A candidate must pass trace, reachability and false-positive checks before entering the report.

## 3A — Security candidates

| Category | Patterns / ideas | Why it matters |
|---|---|---|
| Hardcoded secrets | `(?i)(api[_-]?key\|secret\|token\|passwd\|password\|service_role\|private[_-]?key)["']?\s*[:=]\s*['"][^'"]{8,}` | Key may be extractable from APK, config, or JSON |
| Known key shapes | `AIza[0-9A-Za-z_-]{35}`, `sk-[A-Za-z0-9_-]{20,}`, `AKIA[0-9A-Z]{16}`, JWT-shaped strings, `-----BEGIN (RSA\|EC)? ?PRIVATE KEY` | Cloud/OpenAI/Anthropic/JWT/private key leak |
| Supabase | `service_role` in client code; `create table` without `enable row level security`; policy `using (true)` / `with check (true)` | Poor DB isolation |
| Firebase | `allow read, write: if true`; public storage bucket rules | Open data/storage |
| Cleartext | `http://` (not localhost/10.0.2.2), `usesCleartextTraffic="true"` | MITM exposure |
| TLS bypass | `badCertificateCallback`, `allowInvalidCertificates`, `TrustAllCerts`, `HostnameVerifier` returning true | MITM exposure |
| Insecure storage | `SharedPreferences` used for tokens/passwords/mnemonic/PIN; unencrypted SQLite/Drift/Hive with sensitive columns; writes to external storage | Local data theft |
| Logging | `print(`/`debugPrint(`/`log(`/`Log.d(` near token/password/OTP/response bodies | Logcat leak |
| Backup/debug | `android:allowBackup="true"`, `android:debuggable="true"` | Data extraction/debug exposure |
| Exported components | `android:exported="true"` on activity/service/receiver/provider without permission | Other apps can invoke |
| Deep links | `<intent-filter>` with `android:scheme` / `app_links` / `uni_links` handler using params without validation | Open redirect/auth bypass |
| WebView | `javaScriptEnabled`, `setJavaScriptEnabled(true)`, `addJavascriptInterface`, `allowFileAccess`, `loadUrl(` with variable | XSS → native bridge |
| Injection | String-interpolated SQL (`rawQuery("...$x`, `execute('...${`), PostgREST `.or('...${`, `Process.run(`, `Command::new(` with variable, `eval(`, `innerHTML`, `dangerouslySetInnerHTML` | SQLi/command/XSS |
| Client-trust | `isAdmin`, `role ==`, `isPremium`, `price`, `amount`, `coins`, `balance`, `discount` computed/decided in client then sent to server | Request tampering |
| ID from client | `userId`/`tenantId`/`orgId` read from request body/param instead of token | IDOR/tenant breakout |
| Crypto | `md5`/`sha1` for passwords, `Random()` (not `Random.secure()`) for tokens/OTP, hardcoded IV/key, AES/ECB, base64 called "encryption" | Weak crypto |
| Payments | webhook handler without signature verification; purchase/receipt validated only in client | Free premium/fake payments |
| LLM | user text concatenated into system prompt; model output executed as tool/command without allowlist; provider API key in app | Prompt injection/key theft/credit abuse |
| Debug leftovers | `kDebugMode` gates on security checks, `TODO: remove`, `// skip auth`, test credentials, `localhost` URLs | Shipped backdoors |
| Native/FFI | `unsafe {`, `.unwrap()` on external input, `std::mem::transmute`, `from_raw_parts` | Memory safety/panic |
| Dependencies | pubspec `any`, git dependencies, very old versions | Supply-chain risk; verify versions before claiming vulnerability |

### Copy-paste secret regexes (unescaped, for `rg` / scripts / evals)

```regex
(?i)(api[_-]?key|secret|token|passwd|password|service_role|private[_-]?key)["']?\s*[:=]\s*['"][^'"]{8,}
AIza[0-9A-Za-z_-]{35}
sk-[A-Za-z0-9_-]{20,}
AKIA[0-9A-Z]{16}
-----BEGIN (RSA|EC)? ?PRIVATE KEY
```

## 3B — Crash candidates

| Language / area | Patterns |
|---|---|
| Dart | `!` on nullable (`\w+!\.`, `\w+!\[`), `late `, ` as [A-Z]`, `jsonDecode(`, `\[0\]`, `.first`, `.last`, `.single`, `.firstWhere(` without `orElse`, `int.parse(`, `double.parse(`, `setState(` after `await`, `context` after `await`, `Navigator.`/`ScaffoldMessenger`/`showDialog` after `await`, `Provider.of`, `StreamController`/`Timer`/`AnimationController`/`TextEditingController` without `dispose`, `Future` not awaited, missing `FlutterError.onError` + `PlatformDispatcher.instance.onError` |
| Kotlin/Java | `!!`, `lateinit`, ` as ` casts, network call on main thread, `lifecycleScope` vs `viewModelScope` misuse, `Context` stored in static, `ConcurrentModificationException` patterns |
| Rust | `.unwrap()`, `.expect(`, indexing `[idx]`, `&s[a..b]` on String, `RefCell` `borrow_mut`, `Mutex.lock().unwrap()`, `as u32`/`as usize` casts, division, deep recursion, missing `catch_unwind` at FFI boundary |
| Manifest/Gradle | missing `<uses-permission android:name="android.permission.INTERNET"/>` in main manifest, `minifyEnabled true` without keep rules, `abiFilters` missing required ABIs, targetSdk APIs without version checks |
| SQL | non-null mapped column that is nullable in DB, missing `onUpgrade` migration |
