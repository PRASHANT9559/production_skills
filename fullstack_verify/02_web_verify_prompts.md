> **Full-Stack Verify Navigation:** Covers **Part A — Web Verify Prompts** (Master Prompt + L1–L13). Prev: [01_workflow_and_scoring.md](01_workflow_and_scoring.md) · Next: [03_app_verify_prompts.md](03_app_verify_prompts.md)

# Part A — Web Verify Prompts (13 layers)
Contents: Master Prompt · L1 Frontend · L2 APIs · L3 Database · L4 Auth · L5 Hosting · L6 Cloud · L7 CI/CD · L8 Security & RLS · L9 Rate Limiting · L10 Caching & CDN · L11 Load Balancing · L12 Errors & Logs · L13 Availability & Recovery

Each layer prompt has: **Prompt** (what to do), **Evidence** (what to capture), **PASS when**, **Common vibe-code failure**.
Use statuses `PASS / PARTIAL / FAIL / UNVERIFIED / N/A` and severities `CRITICAL / HIGH / MEDIUM / LOW`.

---

## Master Prompt (user can paste this to start a run)

> You are a senior full-stack + DevOps reviewer. Target: **web**. Using the `fullstack-production-verify` skill (with [`../orchestration/05_global_quality_gate.md`](../orchestration/05_global_quality_gate.md)): (1) detect stack, stage, and environment policy, (2) produce the 13-layer plan table (`BUILD` / `EXISTS` / `N/A` / `DEFER`) using [`../orchestration/01_master_router.md`](../orchestration/01_master_router.md), (3) **do not build or modify source files** unless explicitly authorized (`APPROVED: ...` or a direct greenfield build request), (4) run each applicable layer's verify prompt with real commands and capture evidence, (5) generate `PRODUCTION_READINESS_REPORT.md` and **STOP** — fix `CRITICAL`/`HIGH` issues and re-verify **only after explicit user approval** (`APPROVED: <IDs/severity>`). Do not mark anything PASS without evidence. Be blunt.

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
