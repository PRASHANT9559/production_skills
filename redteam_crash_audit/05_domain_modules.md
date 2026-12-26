> **Red Team & Crash Audit Navigation:** Covers **Part 5** (Conditional domain modules M1–M11 & OWASP MASVS baseline). Activate only modules supported by code. Prev: [04_review_checklist.md](04_review_checklist.md) · Next: [06_crash_forensics.md](06_crash_forensics.md)

# PART 5 — Conditional domain modules (activate only when supported by code)

Record which modules were activated and the files supporting the classification. A missing feature is not automatically a bug.

**Type hints:** `cart|checkout|order|sku|coupon` → ecommerce; `tenant|org|workspace|subscription|plan|invoice` → saas; `match|chat|profile|swipe|avatar` → social; `wallet|mnemonic|seed|transfer|ledger` → fintech; `student|fees|exam|batch|certificate` → education; `coins|level|reward|score|leaderboard` → game; `prompt|llm|model|inference` → ai; no network code → offline utility. A hybrid app can activate several modules.

### M1 — E-commerce / marketplace
Crown jewels: payments, orders, inventory, customer PII.
- Price/total/discount computed in client and trusted by server (price tampering).
- Coupon stacking, reuse, race conditions (parallel requests), negative quantity, quantity overflow.
- IDOR on `orderId` / `addressId` / invoice endpoints.
- Payment webhook signature, server-side amount/currency verification, order marked paid from client callback.
- Inventory oversell race, refund/return abuse, seller/admin panel exposure to normal users.

### M2 — SaaS / multi-tenant
Crown jewels: tenant data, API keys, billing.
- Tenant isolation: queries filtered by tenant from token, not from request; RLS policies per tenant.
- Server-side RBAC; function-level authorization on admin endpoints.
- API keys shown once, hashed, scoped and rotatable; no keys in client bundle.
- Plan limits and feature flags enforced server-side; trial-reset loops.
- Invite/SSO/password-reset flows: token reuse, no expiry, account takeover via email change.
- Rate limiting, export endpoints, audit logs.

### M3 — Social / dating / chat
Crown jewels: private chats, location, photos, identity.
- Chat/room access by ID only, media URLs public/guessable, over-fetching of phone/email.
- Precise location leak/distance trilateration.
- Block/report/ban enforced only in UI; client-side age gate; bot spam; missing rate limits.
- Push-notification content leaking private text.

### M4 — Fintech / wallet / crypto
Crown jewels: keys, seed phrases, balances, signing.
- Seed/private key storage in plain prefs/logs/clipboard/screenshots/backups; no keystore/secure enclave use.
- Signing prompts missing real transaction details; address substitution; clipboard hijack.
- Client-trusted balances/ledger; replay/double-spend; non-atomic transfers; float for money.
- Client-only biometric gate; missing screen-capture protection.

### M5 — Education / institute management
Crown jewels: student PII, fees, marks, certificates.
- Role boundaries (student/teacher/admin/branch) enforced server-side; branch/tenant isolation.
- Fee/marks records editable by request tampering; guessable/forgeable certificate IDs; missing verification endpoint integrity.
- Exam answers/timer controlled client-side, answer keys shipped in app, attempt replay.

### M6 — Games / coin economy / rewards
Crown jewels: virtual currency, leaderboards, IAP.
- Coin/score/level written by client; reward-claim replay/race; unauthenticated ad-reward callbacks.
- IAP receipts validated only locally; brute-forceable promo codes; arbitrary leaderboard scores.
- Save-file tampering, speed/time manipulation, root/emulator checks only in client.

### M7 — AI / LLM apps
Crown jewels: API keys/credits, user prompts, tools.
- Provider API key extractable from APK → credit theft; missing backend proxy/per-user limits.
- Prompt injection from user/web/file content; model output executed without allowlist/confirmation.
- Cross-user conversation/PII leakage, prompt logging, local model weight tampering (checksum).
- Unbounded token usage (cost DoS), missing rate limits.

### M8 — Offline / utility / local-first apps
Crown jewels: local data, files, permissions.
- Sensitive data in plaintext DB/prefs/files, world-readable external storage, backup extraction.
- Exported components/intents accepting file paths (path traversal), zip-slip imports, unsafe deserialization of imported files with no validation/size limits.
- Over-broad permissions; native parsers panicking/overflowing on malformed input.

### M9 — Backend API (any stack)
Map to OWASP API Top 10:
- API1 BOLA, API2 broken auth, API3 property-level authz/mass assignment, API4 resource consumption/rate limits, API5 function-level authz, API6 sensitive business flows, API7 SSRF, API8 misconfig (CORS `*`, verbose errors, debug on), API9 inventory (old/unprotected versions), API10 unsafe consumption of third-party APIs.

### M10 — Healthcare / personal data
- Consent, minimization, encryption at rest, access logs, PII in logs/analytics/crash reports.
- Do not assert clinical accuracy or legal compliance without qualified evidence.

### M11 — Booking / delivery / ride / marketplace
- Fake orders, price/ETA manipulation, location spoofing, driver/vendor privilege split, OTP brute force.

### Always-on baseline
OWASP MASVS: STORAGE, CRYPTO, AUTH, NETWORK, PLATFORM, CODE, RESILIENCE, PRIVACY — only as mapping aids when IDs/descriptions are verified; never claim compliance.
