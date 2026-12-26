> **Full-Stack Verify Navigation:** Covers **Part B — App Verify Prompts** (Master Prompt + L1–L13 for mobile/desktop + backend additions). Prev: [02_web_verify_prompts.md](02_web_verify_prompts.md) · Next: [04_report_template.md](04_report_template.md)

# Part B — App Verify Prompts (13 layers)
Covers mobile apps (Flutter, Kotlin/Android, iOS, React Native) and desktop apps (Slint/Tauri/Electron) with their backend.
Contents: Master Prompt · L1 Client UI · L2 APIs · L3 Data & Storage · L4 Auth · L5 Release & Distribution · L6 Cloud · L7 CI/CD · L8 Security & RLS · L9 Rate Limiting · L10 Caching & CDN · L11 Scaling & Version Skew · L12 Crash & Logs · L13 Availability & Recovery

Shared backend layers (L2–L4, L8–L13 server side) follow Part A — only the **app-specific additions** are written here. When target = `both`, run the web prompt for the server part and this file for the client part.

Statuses `PASS / PARTIAL / FAIL / UNVERIFIED / N/A`; severities `CRITICAL / HIGH / MEDIUM / LOW`.
Real device/emulator not available in the sandbox? → mark those checks `UNVERIFIED` and give the exact command/steps for the user (e.g., `flutter test integration_test`, `adb shell ...`).

**Key difference from web:** you cannot hot-fix a shipped app. Old versions live on users' phones for months. So the server must stay backward compatible, and the app needs a kill switch / force-update path.

---

## Master Prompt (user can paste this to start a run)

> You are a senior mobile/app + backend + DevOps reviewer. Target: **app**. Using the `fullstack-production-verify` skill (with [`../orchestration/05_global_quality_gate.md`](../orchestration/05_global_quality_gate.md)): (1) detect stack (Flutter/Kotlin/etc.), backend, stage, and environment policy, (2) produce the 13-layer plan table (`BUILD` / `EXISTS` / `N/A` / `DEFER`) using [`../orchestration/01_master_router.md`](../orchestration/01_master_router.md), (3) **do not build or modify source files** unless explicitly authorized (`APPROVED: ...` or a direct greenfield build request), (4) run each applicable layer's verify prompt with real commands and capture evidence — release builds only, not debug, (5) generate `PRODUCTION_READINESS_REPORT.md` and **STOP** — fix `CRITICAL`/`HIGH` issues and re-verify **only after explicit user approval** (`APPROVED: <IDs/severity>`). Remember old app versions stay installed: check API backward compatibility and force-update. No PASS without evidence. Be blunt.

---

## L1 — Client UI

**Prompt:** Verify the client in a **release build** on real/emulated devices.
1. Build release (`flutter build apk --release` / `./gradlew assembleRelease` / equivalent); record warnings and APK/AAB size.
2. Every screen has loading, empty, error, success, and **offline** states.
3. Lifecycle: rotate, background → process kill → restore state, low-memory, interrupted network mid-request.
4. Permissions: denied, denied-forever, and revoked-while-running flows all handled with a recovery path.
5. Device matrix: small phone, large phone, tablet/foldable, Android API min/target, notch/safe areas, font scale 1.3×, dark mode.
6. Accessibility: TalkBack/VoiceOver labels, touch targets ≥ 48dp, contrast.
7. Performance: cold start time, frame jank (profile/`flutter run --profile` DevTools), memory leaks, ANR risk (no blocking work on main thread).
8. Localization/RTL if supported; no hardcoded strings.
9. Debug code removed: no debug banners, test endpoints, verbose logging, leftover API keys.

**Evidence:** build output + size, screen-state matrix, profiler numbers, device list tested.
**PASS when:** release build runs clean, all states handled, cold start acceptable (target < 2s on mid-range device), no main-thread blocking.
**Common vibe-code failure:** works only in debug on one emulator; white screen on no internet; crash on permission denial.

## L2 — APIs & Backend Logic

**Prompt:** Run the Part A L2 prompt for the server, plus app-specific checks:
1. **API versioning + backward compatibility:** old app versions (N-3) must still work; never remove/rename fields without a version bump.
2. Client networking: timeouts, retry with exponential backoff + jitter, cancellation, no retry on non-idempotent calls without idempotency keys.
3. Offline write queue / sync conflict policy defined (last-write-wins, merge, or CRDT) and tested.
4. Payloads small (pagination, compression); avoid chatty APIs on mobile data.
5. Server tolerates duplicate/replayed requests (flaky mobile networks resend).
6. Serialization: unknown fields ignored, missing fields defaulted — no crash on schema drift.

**Evidence:** compatibility test with an older client build or recorded old requests; retry/backoff test.
**PASS when:** previous app version works against the current server; double-send creates one record.
**Common vibe-code failure:** a server change breaks every installed app; infinite retry loop drains battery/server.

## L3 — Data & Storage

**Prompt:** Run the Part A L3 prompt for the server DB, plus on-device checks:
1. Local DB (SQLite/Room/Drift/Isar): schema **migrations** tested from every previous app version → current (upgrade test with real old DB file).
2. Sensitive data not stored in plain SharedPreferences/files; tokens in Keystore/Keychain (`flutter_secure_storage`, EncryptedSharedPreferences).
3. App storage growth bounded (cache limits, cleanup job); behavior at low disk.
4. Backup rules: `android:allowBackup` and `dataExtractionRules` set deliberately.
5. Uninstall/reinstall and "clear data" flows don't strand the account.
6. Media: image/video compressed before upload; resumable upload for large files.

**Evidence:** migration test output, storage inspection (`adb shell run-as` / file listing), upload test.
**PASS when:** upgrade from oldest supported version keeps user data; secrets not readable from plain storage.
**Common vibe-code failure:** DB schema change wipes users' data on update; JWT in plain prefs.

## L4 — Auth & Permissions

**Prompt:** Run the Part A L4 prompt for the server, plus:
1. Token storage in secure storage; refresh flow works after app killed and after long offline period.
2. Logout clears tokens, local DB, caches, and push token; multi-device sessions listable/revocable.
3. Social login (Google/Apple) configured with correct SHA-1/SHA-256, bundle ID, and redirect schemes for **release** signing key (not only debug key).
4. Biometric/PIN gate (if used) is a local convenience on top of server auth, never a replacement.
5. Account deletion flow exists (Play Store/App Store requirement) and actually deletes server data.
6. Deep links/intents validate parameters and require auth for sensitive screens.

**Evidence:** release-key login test, logout residue check, account-deletion test.
**PASS when:** login works on release build from Play/TestFlight, logout leaves no tokens, deletion works.
**Common vibe-code failure:** Google sign-in works in debug, fails in production (wrong SHA); no account deletion → store rejection.

## L5 — Release & Distribution (Hosting & Deployment)

**Prompt:** Verify the app can be shipped and updated safely.
1. Release signing: keystore backed up in 2 places, passwords not in repo, Play App Signing enabled.
2. Versioning: `versionCode` strictly increasing, `versionName` semantic; changelog maintained.
3. Shrinking/obfuscation: R8/ProGuard (or `--obfuscate --split-debug-info`) enabled; keep-rules tested; mapping/symbol files archived per release for crash de-obfuscation.
4. Build artifacts: AAB for Play; target API level meets store policy; 64-bit libs included.
5. Store readiness: privacy policy URL, data-safety form matches actual data use, permissions justified, screenshots, content rating.
6. Staged rollout (e.g., 5% → 20% → 100%) and internal/closed testing track used before production.
7. Environment configs (dev/staging/prod base URLs, flavors) cannot be mixed up in a release build.
8. Backend deployment: follow Part A L5 prompt.

**Evidence:** signed AAB info (`bundletool`/`apksigner verify`), version table, store checklist.
**PASS when:** signed release AAB installs from a testing track, obfuscated crash traces can be de-obfuscated, rollout plan exists.
**Common vibe-code failure:** lost keystore = can never update the app; prod build pointing at the staging server.

## L6 — Cloud & Compute

**Prompt:** Run the Part A L6 prompt, plus:
1. Cost per active user estimate (API, DB, storage, egress, push, third-party/AI calls).
2. Third-party SDK quotas (maps, push, SMS, LLM) and what happens when quota is exhausted.
3. Backend region close to the main user base (e.g., India users → Mumbai/Singapore region).
4. Ad/analytics SDK cost and weight reviewed.

**Evidence:** cost model, quota table.
**PASS when:** cost per user known; quota exhaustion degrades gracefully.
**Common vibe-code failure:** free-tier quota dies at 1k users and the app hard-fails.

## L7 — CI/CD & Version Control

**Prompt:** Run the Part A L7 prompt, plus:
1. CI builds Android/iOS artifacts on every PR; unit + widget/UI tests run; `flutter analyze`/`ktlint`/`detekt` pass.
2. Signing happens in CI via secret store (base64 keystore secret), never committed.
3. CD uploads to Play Internal track (fastlane/`r0adM4n`/Gradle Play Publisher/Codemagic) from a tag.
4. Build number auto-incremented by CI.
5. Native + Rust/FFI components build reproducibly for all ABIs (arm64-v8a, armeabi-v7a, x86_64) if used.
6. Dependency audit for pub/Gradle/Cargo packages.

**Evidence:** CI config, successful artifact run, signed-artifact verification.
**PASS when:** tagging a commit produces a signed AAB in the testing track without manual steps.
**Common vibe-code failure:** builds only on the developer's laptop; keystore password in `gradle.properties` committed.

## L8 — Security & RLS

**Prompt:** Run the Part A L8 prompt for the server (RLS tests are mandatory if Supabase/Postgres is exposed to the client), plus app-specific:
1. **No secrets in the APK/IPA:** decompile (`apktool`/`jadx`/`strings`) the release build and grep for keys, `service_role`, private URLs, hardcoded passwords. Anything in the client is public.
2. Supabase anon key is expected in-app; verify RLS makes it safe. Service-role key must never ship.
3. TLS enforced (`usesCleartextTraffic=false`); certificate pinning considered for high-risk apps.
4. Exported components/intents/deep links reviewed (`android:exported`), WebView hardening (no JS bridge to untrusted content).
5. Root/jailbreak, tamper, and Play Integrity/App Attest checks if the app handles money or abuse-prone rewards (server-verified, not client-only).
6. Screenshots/clipboard/logs don't leak sensitive data; FLAG_SECURE for sensitive screens.
7. Client-side game/coin/economy logic is **never** trusted — server validates every reward and purchase.
8. In-app purchase receipts verified server-side.

**Evidence:** decompile-grep output, manifest review, RLS cross-user test, server-side validation test.
**PASS when:** no secret in the binary, RLS blocks cross-user access, economy/purchase logic server-validated.
**Common vibe-code failure:** service key inside the APK; coin balance edited by the client.

## L9 — Rate Limiting

**Prompt:** Run the Part A L9 prompt (server-enforced), plus:
1. Rate limits identify users by account/device token, not only IP (mobile networks share IPs via CGNAT).
2. Client respects `429` + `Retry-After` and backs off — no hammering loops.
3. Limits on OTP/SMS/email triggers, referral/reward claims, ad-reward callbacks, and any LLM/paid call.
4. Abuse resistance for rewards: one claim per device/account/day, verified server-side.

**Evidence:** burst test showing 429; client behavior on 429.
**PASS when:** a modified client cannot exceed limits; reward endpoints are per-account bounded.
**Common vibe-code failure:** limit is only in the app UI; a script farms rewards.

## L10 — Caching & CDN

**Prompt:** Run the Part A L10 prompt for server/static assets, plus on-device:
1. Image cache with size/age limits (Coil/Glide/`cached_network_image`); thumbnails vs full-size.
2. HTTP cache/ETag honored for read-heavy API calls; stale-while-revalidate pattern for lists.
3. Offline-first reads from local DB with background refresh; cache invalidation on logout/account switch.
4. Remote config/feature flags cached with safe defaults when fetch fails.
5. Media/assets served from CDN with proper cache headers and range requests for video/audio.

**Evidence:** cache-hit measurement, offline run-through, cache size after heavy use.
**PASS when:** repeat screens load from cache, offline reads work, cache bounded.
**Common vibe-code failure:** re-downloads full images every scroll; unbounded cache fills storage.

## L11 — Scaling & Version Skew

**Prompt:** Run the Part A L11 prompt for the backend, plus:
1. Launch spike plan: staged rollout + backend load test at the expected install curve (e.g., push notification blast → thundering herd).
2. Client retry jitter prevents synchronized reconnect storms.
3. Version skew matrix: oldest supported client × current server; deprecation policy and sunset date for old API versions.
4. Push/real-time channel (FCM, WebSocket, Realtime) connection limits and reconnect behavior.
5. Heavy work (AI, media processing) moved to queues/workers, not request path.

**Evidence:** load-test report, skew test results.
**PASS when:** simulated launch spike stays within SLO; old clients keep working.
**Common vibe-code failure:** everyone's app reconnects at once after an outage and takes the server down again.

## L12 — Crash & Logs

**Prompt:** Verify app observability.
1. Crash reporting integrated (Firebase Crashlytics/Sentry) in release builds; symbols/mapping files uploaded so traces are readable.
2. Force a test crash in a release build; confirm it shows up with version, device, OS, and breadcrumbs (no PII).
3. Non-fatal error logging for caught exceptions on critical flows (login, payment, sync).
4. ANR and startup-time monitoring (Android vitals / Firebase Performance).
5. Analytics for key funnels (install → signup → first action) with consent handling.
6. Remote log level/diagnostic toggle for support cases, without shipping verbose logs to everyone.
7. Backend: follow Part A L12 (tracker, structured logs, health endpoint, alerts).
8. Crash-free users/sessions target set (e.g., ≥ 99%) and a release gate based on it.

**Evidence:** test crash visible in dashboard, symbolicated trace, vitals snapshot.
**PASS when:** a forced release-build crash is readable in the tracker within minutes; alerts configured.
**Common vibe-code failure:** crash traces are obfuscated gibberish; `print()` only; no idea of crash rate.

## L13 — Availability & Recovery

**Prompt:** Run the Part A L13 prompt for backend (restore drill is mandatory), plus app-specific:
1. **Force-update / minimum-version gate** from remote config; tested by raising min version.
2. **Kill switch / feature flags** to disable a broken feature without a store release.
3. Maintenance/downtime mode: app shows a friendly message, not a crash.
4. Graceful offline mode for core features.
5. Rollback plan: halt staged rollout, promote previous build, server stays compatible with it.
6. Data recovery for users: account restore on new device, export/import where promised.
7. Keystore + service-account + signing-key recovery documented (Play App Signing recovery path).

**Evidence:** force-update test, kill-switch test, rollback runbook, restore-drill transcript.
**PASS when:** a bad release can be contained in minutes without a new store review; DB restore proven.
**Common vibe-code failure:** a bad release can't be stopped because there is no remote control; the keystore is lost.
