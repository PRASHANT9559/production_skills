> **Red Team & Crash Audit Navigation:** Covers **Part 6** (Mode B crash forensics playbook, C1–C4 rules, crash-site tables). Prev: [05_domain_modules.md](05_domain_modules.md) · Next: [07_pipeline_prompts.md](07_pipeline_prompts.md)

# PART 6 — Crash forensics playbook (Mode B)

## 6.1 Input priority

1. **Stack trace / logcat / Crashlytics / `flutter run` log** — best; map frames instead of guessing.
2. **Reproduction steps** — e.g., "screen X crashes on open".
3. **Static code hunt only** — when no runtime evidence exists.

A crash means an observed fatal exception, process termination, or a code-proven uncaught failure under a specific reachable condition. Distinguish framework-caught rendering exceptions, failed futures, assertions, blank screens, build failures, ANRs, freezes and OS kills — they are not interchangeable.

## 6.2 Crash proof standard

For a `REPRODUCED` failure preserve:

- Device/platform, OS, Flutter/Dart version and build mode when known.
- Exact command or controlled UI/test sequence.
- Synthetic input, relevant initial state and expected behavior.
- Observed exception type, redacted message, actual stack trace and failing frame.
- First relevant project-owned frame and traced underlying cause.
- Whether the process terminated, the framework caught the error, or the UI operation failed.
- Repeatability and result after a safe repeat when feasible.

For a `PROVEN_BY_CODE` uncaught failure show:

- Exact values/conditions reaching the failing expression.
- Why all preceding guards permit it.
- The real call chain and whether any exception handler catches it.
- Explicitly label: **runtime reproduction not performed**.

If a suspected failure depends on unknown data, inaccessible service, missing hardware, timing that was not proven, or unavailable logs, move it to `NEEDS_VERIFICATION` with exact missing evidence. Do not pad the crash section with possibilities.

## 6.3 Crash rules (C1–C4)

- **C1:** Every crash claim includes a one-sentence trigger condition ("when API response `data` is null", "when user list is empty and `.first` runs"). If you cannot state one, do not report it.
- **C2:** If a stack trace/logcat is provided, map every frame to supplied code, quote the failing line and explain the root cause. Prefer the trace over static guessing.
- **C3:** Label likelihood: `ALWAYS` (every run), `COMMON` (normal user flows), `EDGE` (rare input/state), `RELEASE_ONLY` (only release/R8/ProGuard builds), `DEVICE_SPECIFIC` (ABI, API level, OEM).
- **C4:** Every crash finding includes a minimal suggested fix and a one-line verification test. Suggested only; do not apply to source in audit-only mode.

## 6.4 Trace-driven steps

1. Parse frames: Dart `package:<app>/path.dart:LINE:COL`, Kotlin `File.kt:LINE`, Rust `src/x.rs:LINE:COL`, native `libapp.so`/`libflutter.so` (symbolization needed if stripped).
2. Map each frame to supplied code; quote the failing line.
3. Root cause = where the bad value was **created**, not only where the crash surfaced. Trace upstream.
4. Provide fix + regression test.

## 6.5 Static crash hunt

1. Walk entry-point: `main()` → init sequence (`WidgetsFlutterBinding`, Firebase/Supabase init, DB open, FFI load, permission requests) → first screen → navigation graph. Startup crashes are highest cost; check first.
2. Apply the crash-site table below. Report a site only if you can state its trigger condition.
3. For each site ask: "Which value can be null/empty/malformed/late, and what produces it?" If producer is visible and does not guarantee safety → `PROVEN_BY_CODE`. If producer is unseen → `NEEDS_VERIFICATION` + exact `needs_context`.

### Dart / Flutter crash sites

- `x!` on API/Map/nullable field → `Null check operator used on a null value`.
- `late` read before assignment (especially async `initState`) → `LateInitializationError`.
- `as T` on JSON / chained `json['a']['b']` → type cast error.
- `jsonDecode` / `fromJson` without try/catch; non-null field for optional key.
- `list[0]`, `.first`, `.last`, `.single`, `.firstWhere` without `orElse` → `RangeError` / `Bad state: No element`.
- `int.parse`/`double.parse` on user/API text → `FormatException` (use `tryParse`).
- `setState()` after `await` without `if (!mounted) return;` → `setState() called after dispose()`.
- `BuildContext` used across async gap (`Navigator`, dialogs, `SnackBar`) without `mounted`.
- Unawaited futures / async `initState` without error handling; missing global handlers (`FlutterError.onError`, `PlatformDispatcher.instance.onError`, `runZonedGuarded`).
- Undisposed controllers/timers/subscriptions/animation controllers → use-after-dispose/leaks.
- `StreamController.add` after `close`; `Completer` completed twice.
- Layout: `ListView`/`GridView` inside `Column` without `Expanded`/`shrinkWrap`; `Row`/`Column` overflow; `TextField` in unbounded width.
- Provider/state lookup above provider in tree → `ProviderNotFoundException`/missing dependency.
- `Navigator.pop` on root / wrong context.
- Isolates: sending closures/non-sendable objects → `Illegal argument in isolate message`.
- Platform channels: `MissingPluginException`, unhandled `PlatformException`; runtime permissions not requested (camera, storage, `POST_NOTIFICATIONS` on Android 13+).
- Memory: huge images / big `Uint8List`/base64 on UI isolate → OOM/ANR; heavy sync work on UI isolate.
- Unicode/Hindi text: `substring`/index slicing on UTF-16 can split emoji/combining marks; use `characters` where needed.

### FFI / Rust crash sites

- Rust panic across FFI boundary = process abort (`SIGABRT`); needs `catch_unwind` at every `extern "C"` / bridge entry.
- `.unwrap()/.expect()` on external input; slice/index out of bounds; `&s[a..b]` on non-char boundary (panics on Hindi/emoji); integer overflow via casts/arithmetic; `RefCell` double borrow; poisoned `Mutex`; stack overflow via recursion.
- Pointer issues: null pointer, double free, wrong allocator, use-after-free, struct layout/alignment mismatch.
- `DynamicLibrary.open` failure: missing `.so` for device ABI (arm64-v8a / armeabi-v7a / x86_64) → `Invalid argument(s): Failed to load dynamic library`.
- Blocking FFI call on UI isolate → ANR (move to isolate/`compute`).
- JNI: local reference table overflow, thread not attached, exceptions not cleared.

### Android / Kotlin crash sites

- `!!`, uninitialized `lateinit`, unsafe casts, `NetworkOnMainThreadException`, `ConcurrentModificationException`, Context/Activity leaks, wrong lifecycle scope, Compose state mutated off main thread.

### Release-only crash sites

- Main `AndroidManifest.xml` missing `INTERNET` permission (only in debug/profile manifest) → release network failure.
- R8/ProGuard stripping reflection/JNI/serialization classes without keep rules → `ClassNotFoundException`/`NoSuchMethodError`.
- Signing/flavor config differences; `kDebugMode`-only code paths; debug asserts that hid bugs.

### Storage / DB crash sites

- `database is locked` (parallel writes), missing `onUpgrade`/migration (crash after update), schema mismatch (non-null mapped to nullable), huge query on UI isolate.

### Network crash sites

- No timeout, no 401/refresh-token handling, `response.body` assumed JSON, assuming 200 OK.
