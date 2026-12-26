---
name: fullstack-production-verify
description: Build and verify web apps and mobile/desktop apps against all 13 real production layers (frontend, APIs, database, auth, hosting, cloud, CI/CD, security/RLS, rate limiting, caching/CDN, load balancing/scaling, error tracking/logs, availability/recovery) and generate a final production-readiness report. Use this skill whenever the user wants to build, finish, review, audit, harden, or ship a website, web app, SaaS, backend API, Flutter/Kotlin/Android/iOS/React Native app, or says "production ready", "full stack", "vibe coding", "deploy", "launch", "kya kuch missing hai", or "verify karo" — even if they only mention frontend + backend. AI agents usually stop at frontend + backend; this skill forces the other 11 layers to be built or consciously skipped, then verified with evidence.
---

# Full-Stack Production Verify

## Why this exists

Vibe coding sees full-stack as **2 blocks: Frontend + Backend**. Production reality is **13 layers**. An AI that builds only 2 blocks ships something that demos fine and dies on day 1 (no auth rules, no rate limit, no backups, no logs, no rollback).

This skill makes the agent: **plan all 13 layers → build → verify each with evidence → fix → write a report.**

## The 13 layers (fixed order)

| # | Layer | One-line question |
|---|-------|-------------------|
| L1 | Frontend / Client UI | Does it work in every state, on every target device, in a release build? |
| L2 | APIs & Backend Logic | Are contracts, validation, errors, idempotency, versioning correct? |
| L3 | Database & Storage | Schema, indexes, migrations, integrity, file storage safe? |
| L4 | Auth & Permissions | Who can do what — enforced on the server? |
| L5 | Hosting & Deployment | Can it be deployed repeatably, with env/secrets handled? |
| L6 | Cloud & Compute | Right-sized, costed, region/limits known? |
| L7 | CI/CD & Version Control | Does every commit get built, tested, and deployed by a pipeline? |
| L8 | Security & RLS | OWASP basics, row-level rules, secrets, headers/hardening? |
| L9 | Rate Limiting | Abuse, brute force, and cost-bombs blocked? |
| L10 | Caching & CDN | Hot paths cached, static assets on CDN, invalidation sane? |
| L11 | Load Balancing & Scaling | Survives 10x traffic / instance failure? |
| L12 | Error Tracking & Logs | Will you know it broke *before* users tell you? |
| L13 | Availability & Recovery | Backups restorable, health checks, rollback, RPO/RTO known? |

## Workflow

### Step 0 — Intake (max 1–2 questions, infer the rest)
Detect from the repo/conversation: **target** (`web`, `app`, or `both`), **stack**, **stage** (idea / building / pre-launch / live), **scale expectation**, **budget/hosting constraint**. If target is unclear, ask once. If the user has limited budget (single VPS, free tiers), keep that constraint — do not prescribe Kubernetes.

Then use the matching prompt part of this file:
- web → **Part A — Web Verify Prompts**
- app → **Part B — App Verify Prompts**
- both → use both; shared backend layers (L2–L4, L8–L13) are verified once and cross-referenced.

### Step 1 — Layer plan (before writing code)
Create a table with all 13 layers. For each: decision = `BUILD` / `EXISTS` / `N/A (reason)` / `DEFER (risk accepted)`. A layer may never be silently missing. "N/A" and "DEFER" need a one-line reason. Show the table to the user and proceed unless they object.

### Step 2 — Build
Implement the feature/project, touching every layer marked `BUILD`. Do not add layers the user's scale doesn't need — right-size (e.g., on one VPS, L11 may be "process supervisor + reverse proxy + documented scale-out path", not a cluster).

### Step 3 — Verify, layer by layer
For each layer L1…L13, run that layer's **Verify Prompt** from Part A (web) or Part B (app). Rules:
1. **Evidence or it didn't happen.** Run real commands (build, tests, curl, lint, grep, scanners, queries). Save output snippets.
2. **Status vocabulary** (only these): `PASS`, `PARTIAL`, `FAIL`, `UNVERIFIED` (could not run here — say exactly why and how the user can check), `N/A`.
3. Never mark `PASS` from reading code alone when the behavior can be executed.
4. Never claim a tool ran if it didn't. If the sandbox has no network/device/cloud access, mark `UNVERIFIED` and give the exact command for the user to run.
5. Each finding gets a severity: `CRITICAL` (data loss, auth bypass, secret leak, no backup), `HIGH`, `MEDIUM`, `LOW`.

### Step 4 — Fix loop
Fix `CRITICAL` and `HIGH` findings now, re-run the layer's verify prompt, update status. Leave `MEDIUM/LOW` in the report with a recommended fix. Max 2 fix rounds per layer; after that, report it honestly instead of looping.

### Step 5 — Generate the report
Follow **Part C — Report Template**. Write `PRODUCTION_READINESS_REPORT.md` in the project root (or the user's requested format — if they want Word/PDF, use the docx/pdf skills on top of the same content). Then give the user a short summary in chat: verdict, score, top 3 blockers, what to do next.

## Scoring and verdict

Per layer: `PASS=1`, `PARTIAL=0.5`, `FAIL=0`, `UNVERIFIED=0`, `N/A` excluded.
`Readiness % = sum / applicable layers × 100`.

| Verdict | Rule |
|---------|------|
| **PRODUCTION-READY** | ≥ 90% AND no CRITICAL open AND L3, L4, L8, L13 all PASS |
| **BETA / SOFT-LAUNCH ONLY** | 70–89%, no open CRITICAL |
| **NOT READY** | < 70% OR any open CRITICAL OR any of L3/L4/L8/L13 FAIL |

## Tone

Be blunt and peer-level, no diplomatic softening: say "L9 FAIL — login endpoint has no rate limit, brute-forceable" not "you might consider…". Reply and write the report in the user's language (Hinglish is fine if the user writes Hinglish); keep code, commands, and file names in English.

## Don'ts

- Don't stop at Frontend + Backend and call it done.
- Don't recommend heavy infra (K8s, multi-region) unless scale/budget justify it; recommend the cheapest option that passes the layer.
- Don't put secrets in reports, logs, or client code.
- Don't invent metrics (Lighthouse scores, latency, coverage) — measure or say `UNVERIFIED`.
- Don't mark a layer `N/A` just because it's hard.

---

# Part A — Web Verify Prompts (13 layers)
Contents: Master Prompt · L1 Frontend · L2 APIs · L3 Database · L4 Auth · L5 Hosting · L6 Cloud · L7 CI/CD · L8 Security & RLS · L9 Rate Limiting · L10 Caching & CDN · L11 Load Balancing · L12 Errors & Logs · L13 Availability & Recovery

Each layer prompt has: **Prompt** (what to do), **Evidence** (what to capture), **PASS when**, **Common vibe-code failure**.
Use statuses `PASS / PARTIAL / FAIL / UNVERIFIED / N/A` and severities `CRITICAL / HIGH / MEDIUM / LOW`.

---

## Master Prompt (user can paste this to start a run)

> You are a senior full-stack + DevOps reviewer. Target: **web**. Using the `fullstack-production-verify` skill: (1) detect stack and stage, (2) produce the 13-layer plan table (BUILD / EXISTS / N/A / DEFER), (3) build what's missing, right-sized to my budget and scale, (4) run each layer's verify prompt with real commands and capture evidence, (5) fix CRITICAL/HIGH issues and re-verify, (6) generate `PRODUCTION_READINESS_REPORT.md`. Do not mark anything PASS without evidence. Be blunt.

---

## L1 — Frontend

**Prompt:** Verify the web frontend in a *production build*, not dev mode.
1. Run the production build; record errors and warnings.
2. List every route/page. For each, confirm four states exist: loading, empty, error, success.
3. Check layouts at 360px, 768px, 1280px widths.
4. Accessibility: form labels, alt text, keyboard navigation, focus order, color contrast.
5. Performance: bundle size, largest assets, Lighthouse scores (Performance, Accessibility, Best Practices, SEO).
6. Grep the built output for secrets/keys (`sk_`, `service_role`, `API_KEY`, `.env` values).
7. Forms: client validation AND display of server-side errors; double-submit protection.
8. SEO/meta basics: title, description, canonical, robots, OG tags (public pages only).

**Evidence:** build log tail, route/state matrix, Lighthouse numbers, grep result (must be empty).
**PASS when:** build clean, no secret in bundle, all routes have 4 states, Lighthouse A11y ≥ 90 and Performance ≥ 80 (or documented reason).
**Common vibe-code failure:** only the happy path exists; API key in client JS; no loading/error UI.

## L2 — APIs & Backend Logic

**Prompt:** Verify every endpoint.
1. Inventory endpoints (method, path, auth required, input schema, output schema).
2. Input validation on server for every field (type, length, range, enum); reject unknown fields.
3. Error handling: consistent error shape, correct HTTP status codes, no stack traces to client.
4. Idempotency for payment/create-style POSTs; safe retries.
5. Pagination, filtering limits (max page size), request body size limit, timeouts.
6. Versioning strategy (`/v1`) and a note on backward compatibility.
7. Run integration tests or `curl` each endpoint: happy path, invalid input, unauthorized, not found.
8. Business-logic invariants (e.g., balance never negative, state machine transitions) covered by tests.

**Evidence:** endpoint table, test output, curl transcripts for failure cases.
**PASS when:** all endpoints validated, tests pass, no 500 on malformed input, no stack trace leakage.
**Common vibe-code failure:** trusts client input; returns raw DB errors; no pagination; no tests.

## L3 — Database & Storage

**Prompt:** Verify the data layer.
1. Schema reviewed: primary keys, foreign keys, NOT NULL, UNIQUE, CHECK constraints, correct types (money as integer/decimal, timestamps as timestamptz).
2. Indexes exist for every WHERE/JOIN/ORDER BY on hot queries; run `EXPLAIN` on the top 5 queries (no seq scan on large tables).
3. Migrations are versioned, forward-only, reproducible from empty DB (`migrate` on a fresh DB succeeds).
4. Connection pooling configured; pool size matches DB limit.
5. File/object storage: bucket privacy (default private), size/type limits, signed URLs, no user-controlled paths.
6. N+1 query check on list endpoints.
7. Seed/test data separate from production data; no prod credentials in repo.

**Evidence:** schema dump, `EXPLAIN` output, fresh-DB migration run, storage policy.
**PASS when:** constraints + indexes present, migrations rebuild clean DB, storage private by default.
**Common vibe-code failure:** no indexes, no constraints, schema edited by hand in a dashboard with no migration history, public bucket.

## L4 — Auth & Permissions

**Prompt:** Verify authentication and authorization — enforced **on the server**, never only in the UI.
1. Auth flow: signup, login, logout, refresh, password reset, email verification; token expiry and rotation.
2. Password storage (argon2/bcrypt), no plaintext, no custom crypto.
3. Role/permission matrix: list every role × resource × action. Test each *denied* cell with a real request.
4. IDOR test: user A requests user B's resource by ID → must be 403/404.
5. Admin routes protected separately; no "isAdmin" flag trusted from the client.
6. Session security: HttpOnly + Secure + SameSite cookies, or short-lived JWT with refresh; logout invalidates.
7. OAuth redirect URIs locked to exact URLs.

**Evidence:** permission matrix, IDOR test transcripts, cookie/token flags.
**PASS when:** every denied cell is actually denied, no IDOR, tokens expire.
**Common vibe-code failure:** UI hides the button but the API accepts the call; role stored in localStorage; infinite-lifetime JWT.

## L5 — Hosting & Deployment

**Prompt:** Verify deployment is repeatable.
1. One documented command/pipeline deploys from a clean checkout.
2. Environment variables: `.env.example` lists all; none committed; prod ≠ staging values.
3. HTTPS enforced, HTTP → HTTPS redirect, valid certificate, HSTS.
4. Reverse proxy/web server config reviewed (Nginx/Caddy): gzip/brotli, timeouts, body limit, security headers.
5. Process supervision (systemd/Docker restart policy/PM2): app restarts on crash and on reboot.
6. Staging environment exists, or a documented reason it doesn't.
7. DNS records documented (A/CNAME/MX/TXT).
8. Zero-downtime or near-zero-downtime deploy strategy stated.

**Evidence:** deploy command output, `curl -I` of prod URL, supervisor config, env checklist.
**PASS when:** fresh deploy works from docs alone; app survives `kill -9` and reboot.
**Common vibe-code failure:** "works on my machine"; running via `npm start` in an SSH session; secrets pasted into the server by hand with no record.

## L6 — Cloud & Compute

**Prompt:** Verify compute is right-sized and costed.
1. Document instance/plan: CPU, RAM, disk, region, provider limits.
2. Measure idle and under-load CPU/RAM/disk (`htop`, `docker stats`, load test) — report real numbers.
3. Disk growth estimate (DB + logs + uploads) and alert threshold.
4. Monthly cost estimate; identify the top 3 cost drivers and any unbounded cost (egress, serverless invocations, AI/API calls).
5. Billing alerts/budget caps configured.
6. Region choice justified (user latency, data-residency).
7. Least-privilege cloud IAM; no root keys in use.

**Evidence:** resource measurements, cost sheet, budget alert screenshot/config.
**PASS when:** headroom ≥ 30% at expected peak; cost ceiling known.
**Common vibe-code failure:** no idea what it costs until the bill; logs fill the disk; root cloud keys in repo.

## L7 — CI/CD & Version Control

**Prompt:** Verify the pipeline.
1. Git: protected main branch, PR flow, meaningful commits, `.gitignore` covers secrets/build output; scan history for leaked secrets (`gitleaks`/`trufflehog` if available).
2. CI runs on every PR: install, lint, type-check, unit/integration tests, build.
3. CD deploys from main/tag automatically (or one-click) with the same artifact tested in CI.
4. Pipeline secrets stored in the CI secret store, never in YAML.
5. Dependency/vulnerability scan in CI (`npm audit`, `cargo audit`, `pip-audit`, Dependabot/Renovate).
6. Rollback path: previous artifact/tag can be redeployed in one step.
7. Build is reproducible (lockfile committed, pinned versions).

**Evidence:** CI config, a green run link/log, secret-scan output, lockfile presence.
**PASS when:** a broken test blocks merge; deploy needs no manual file copying.
**Common vibe-code failure:** no CI at all; deploy by `scp`; lockfile missing; `.env` in git history.

## L8 — Security & RLS

**Prompt:** Verify security posture (OWASP Top 10 mindset).
1. **RLS / row-level rules** (Postgres/Supabase): RLS enabled on EVERY table with user data; list policies; test as user A, user B, anon, and service role — A must not read/write B's rows. No table with RLS disabled in an exposed schema.
2. Injection: parameterized queries only; grep for string-concatenated SQL.
3. XSS: output encoding, no `dangerouslySetInnerHTML`/`innerHTML` with user data; CSP header present.
4. CSRF: SameSite cookies or CSRF tokens on state-changing requests.
5. CORS: explicit allowed origins (no `*` with credentials).
6. Security headers: HSTS, X-Content-Type-Options, X-Frame-Options/frame-ancestors, Referrer-Policy.
7. Secrets: none in repo/bundle/logs; rotation plan; service-role keys server-side only.
8. File uploads: type/size validation, stored outside web root, malware risk noted.
9. Dependency scan results triaged (HIGH/CRITICAL fixed).
10. SSRF/path traversal checks wherever the server fetches URLs or reads files from user input.

**Evidence:** RLS policy list + cross-user test results, header scan (`curl -I`), grep outputs, audit output.
**PASS when:** cross-tenant access impossible, no CRITICAL/HIGH vulns, headers present.
**Common vibe-code failure:** RLS off (or `USING (true)`); service-role key in the frontend; CORS `*`.

## L9 — Rate Limiting

**Prompt:** Verify abuse protection.
1. Global per-IP limit and per-user limit configured at proxy or app layer.
2. Stricter limits on login, signup, password reset, OTP/SMS/email-sending, search, and any AI/paid-API endpoint.
3. Account lockout/backoff after repeated failed logins.
4. Prove it: fire N+1 requests with a script; capture the `429` and `Retry-After`.
5. Limits are keyed correctly behind a proxy (real client IP via trusted `X-Forwarded-For`, not spoofable).
6. Request size, upload size, and concurrent-connection caps.
7. Cost-bomb review: can one user trigger unbounded paid work (email, SMS, LLM, storage)?

**Evidence:** load-script output showing 429s, config snippet.
**PASS when:** brute-force and cost-bomb paths demonstrably return 429.
**Common vibe-code failure:** no limit anywhere; limiter keyed on proxy IP so everyone shares one bucket.

## L10 — Caching & CDN

**Prompt:** Verify caching.
1. Static assets fingerprinted (hash in filename) with `Cache-Control: public, max-age=31536000, immutable`; HTML short/no-cache.
2. CDN in front of static assets (and public pages if suitable); confirm `cf-cache-status`/`x-cache: HIT` on second request.
3. API caching for read-heavy, rarely-changing data (HTTP cache headers/ETag, or server cache with TTL).
4. Never cache per-user/private responses in shared caches (`Cache-Control: private`/`no-store`).
5. Invalidation strategy documented (TTL, purge on deploy, versioned keys).
6. Image optimization: modern formats, responsive sizes, lazy loading.
7. Measure: response time before/after cache on the top 3 slow endpoints.

**Evidence:** `curl -I` header pairs (MISS then HIT), before/after timings.
**PASS when:** static assets HIT on CDN; no private data cacheable publicly.
**Common vibe-code failure:** everything uncached; or worse, authenticated JSON cached publicly.

## L11 — Load Balancing & Scaling

**Prompt:** Verify the app survives growth and failure — right-sized to budget.
1. Statelessness: no in-memory sessions/files on a single instance; state lives in DB/Redis/object storage.
2. Run a load test (`k6`, `wrk`, `hey`, `ab`) at 1×, 5×, 10× expected peak; record p50/p95/p99 latency, error rate, saturation point.
3. Identify the first bottleneck (CPU, DB connections, disk, external API).
4. Load balancer/reverse proxy: health checks, graceful drain, sticky sessions only if required. On a single VPS: proxy + supervisor + documented scale-out path counts.
5. Horizontal/vertical scale plan with triggers (e.g., CPU > 70% for 10 min).
6. Background jobs/queues for slow work; workers scale separately.
7. DB read-load plan (indexes first, replica/pool later).

**Evidence:** load-test report, bottleneck note, scale plan.
**PASS when:** p95 within target at expected peak, error rate < 1%, bottleneck and next scaling step known.
**Common vibe-code failure:** app keeps sessions in RAM; first traffic spike exhausts DB connections.

## L12 — Error Tracking & Logs

**Prompt:** Verify observability.
1. Frontend + backend error tracker wired (Sentry/GlitchTip/etc.) with release/version tagging and source maps.
2. Trigger a deliberate error in staging; confirm it appears in the tracker with stack trace and user/request context (no PII/secrets).
3. Structured logs (JSON) with request ID propagated frontend → API → DB; log levels used properly.
4. Log rotation/retention so disks don't fill; central log location.
5. Metrics: request rate, error rate, latency, CPU/RAM/disk; dashboards or at least a status script.
6. Uptime monitor on the public URL + a health endpoint (`/healthz` shallow, `/readyz` checks DB).
7. Alerts routed to a real channel (email/Telegram/Slack) with thresholds; test-fire one.

**Evidence:** screenshot/log of the test error, log sample, alert test result.
**PASS when:** a deliberate failure reaches the human within minutes.
**Common vibe-code failure:** `console.log` only; errors swallowed in `catch {}`; you learn about outages from users.

## L13 — Availability & Recovery

**Prompt:** Verify you can recover — a backup you never restored is not a backup.
1. Automated DB backups on a schedule; stored off the primary machine/region; encrypted.
2. **Restore drill:** restore the latest backup into a scratch DB and run a sanity query. Record how long it took (RTO) and data-loss window (RPO).
3. Uploaded files/object storage backed up or versioned.
4. Rollback: redeploy the previous release in one step; test it.
5. Health checks drive auto-restart; failover plan for single points of failure (DB, server, DNS).
6. Runbook: top 5 incidents (site down, DB full, bad deploy, leaked key, DDoS) with exact steps.
7. Secrets/key recovery: where they live, who can rotate them.
8. Graceful degradation: maintenance page, read-only mode, or feature flags.

**Evidence:** backup schedule config, restore-drill transcript with timing, rollback transcript, runbook file.
**PASS when:** restore drill succeeded with measured RPO/RTO and rollback works.
**Common vibe-code failure:** no backups, or backups exist but were never restored; no rollback; no runbook.

---

# Part B — App Verify Prompts (13 layers)
Covers mobile apps (Flutter, Kotlin/Android, iOS, React Native) and desktop apps (Slint/Tauri/Electron) with their backend.
Contents: Master Prompt · L1 Client UI · L2 APIs · L3 Data & Storage · L4 Auth · L5 Release & Distribution · L6 Cloud · L7 CI/CD · L8 Security & RLS · L9 Rate Limiting · L10 Caching & CDN · L11 Scaling & Version Skew · L12 Crash & Logs · L13 Availability & Recovery

Shared backend layers (L2–L4, L8–L13 server side) follow Part A — only the **app-specific additions** are written here. When target = `both`, run the web prompt for the server part and this file for the client part.

Statuses `PASS / PARTIAL / FAIL / UNVERIFIED / N/A`; severities `CRITICAL / HIGH / MEDIUM / LOW`.
Real device/emulator not available in the sandbox? → mark those checks `UNVERIFIED` and give the exact command/steps for the user (e.g., `flutter test integration_test`, `adb shell ...`).

**Key difference from web:** you cannot hot-fix a shipped app. Old versions live on users' phones for months. So the server must stay backward compatible, and the app needs a kill switch / force-update path.

---

## Master Prompt (user can paste this to start a run)

> You are a senior mobile/app + backend + DevOps reviewer. Target: **app**. Using the `fullstack-production-verify` skill: (1) detect stack (Flutter/Kotlin/etc.), backend, and stage, (2) produce the 13-layer plan table (BUILD / EXISTS / N/A / DEFER), (3) build what's missing, right-sized to my budget, (4) run each layer's verify prompt with real commands and capture evidence — release builds only, not debug, (5) fix CRITICAL/HIGH issues and re-verify, (6) generate `PRODUCTION_READINESS_REPORT.md`. Remember old app versions stay installed: check API backward compatibility and force-update. No PASS without evidence. Be blunt.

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

---

# Part C — Report Template (`PRODUCTION_READINESS_REPORT.md`)
Fill every section. Keep findings blunt and evidence-backed. Do not paste secrets. If a value was not measured, write `UNVERIFIED`, never guess.

---

## Report-Generation Prompt (run as the last step)

> Generate `PRODUCTION_READINESS_REPORT.md` from the verification results of this session. Use the template below exactly. Compute the score with the formula in SKILL.md (PASS=1, PARTIAL=0.5, FAIL=0, UNVERIFIED=0, N/A excluded). Apply the verdict rules (including the CRITICAL-layer gate on L3, L4, L8, L13). Every PASS must cite evidence; every FAIL/PARTIAL must have severity, impact, and a concrete fix. List everything that could not be verified here and the exact command/step for the user to verify it. End with a prioritized roadmap. Then give a 5-line chat summary: verdict, score, top 3 blockers, first action, what is UNVERIFIED.

---

## Template

```markdown
# Production Readiness Report — <Project Name>

| Field | Value |
|---|---|
| Date | <YYYY-MM-DD> |
| Target | web / app / both |
| Stack | <frontend, backend, DB, hosting> |
| Commit / version | <hash or version> |
| Stage | idea / building / pre-launch / live |
| Constraints | <budget, single VPS, team size> |

## 1. Verdict

**<PRODUCTION-READY | BETA / SOFT-LAUNCH ONLY | NOT READY>** — Readiness **<NN>%** (<sum>/<applicable layers>)

<3–5 lines, blunt: what is solid, what will hurt on day 1.>

## 2. Scorecard

| # | Layer | Status | Severity of open gaps | Evidence | One-line note |
|---|-------|--------|----------------------|----------|---------------|
| L1 | Frontend / Client UI | PASS/PARTIAL/FAIL/UNVERIFIED/N/A | – | <file/log ref> | |
| L2 | APIs & Backend Logic | | | | |
| L3 | Database & Storage | | | | |
| L4 | Auth & Permissions | | | | |
| L5 | Hosting & Deployment / Release | | | | |
| L6 | Cloud & Compute | | | | |
| L7 | CI/CD & Version Control | | | | |
| L8 | Security & RLS | | | | |
| L9 | Rate Limiting | | | | |
| L10 | Caching & CDN | | | | |
| L11 | Load Balancing & Scaling | | | | |
| L12 | Error Tracking & Logs | | | | |
| L13 | Availability & Recovery | | | | |

Gate layers (must PASS for production-ready): **L3, L4, L8, L13** → <met / not met>.

## 3. Blockers (CRITICAL / HIGH still open)

| ID | Layer | Severity | Problem | Impact | Fix | Effort |
|----|-------|----------|---------|--------|-----|--------|

## 4. Per-Layer Findings

### L1 — <name> — <STATUS>
- **Checked:** <what was run>
- **Evidence:** <command + key output lines>
- **Result:** <what passed / failed>
- **Fix applied this session:** <or "none">
- **Remaining:** <recommended fix>

(repeat for L2 … L13; for N/A layers write the reason)

## 5. Fixed During This Session

| Layer | Issue | Fix | Re-verified? |
|-------|-------|-----|--------------|

## 6. Could Not Verify Here (UNVERIFIED)

| Layer | Check | Why not possible | Exact command / steps for you |
|-------|-------|------------------|-------------------------------|

## 7. Residual Risks Accepted (DEFER)

| Layer | Risk | Reason for deferring | Revisit when |
|-------|------|----------------------|--------------|

## 8. Roadmap

**Now (before any real user):** …
**Before public launch:** …
**After launch (first 30 days):** …
**At scale triggers:** <e.g., > 1k DAU → read replica, queue workers>

## 9. Key Numbers (measured only)

| Metric | Value | How measured |
|--------|-------|--------------|
| p95 latency at expected peak | | |
| Error rate under load | | |
| Backup restore time (RTO) | | |
| Data-loss window (RPO) | | |
| Lighthouse / cold start / crash-free % | | |
| Monthly cost estimate | | |

## 10. Appendix — Commands Run
<list of commands with timestamps / short outputs>
```

---

## Output format notes

- Default: Markdown in the project root. If the user asks for PDF/Word, generate it from the same content using the pdf/docx skills.
- Keep the report ≤ ~6 pages of content; link to log files for long outputs instead of pasting them.
- Re-running the skill later should **update** the report and add a "Changes since last report" line under the verdict.
