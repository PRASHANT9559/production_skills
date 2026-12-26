---
name: fullstack-production-verify
description: Build and verify web apps and mobile/desktop apps against all 13 real production layers (frontend, APIs, database, auth, hosting, cloud, CI/CD, security/RLS, rate limiting, caching/CDN, load balancing/scaling, error tracking/logs, availability/recovery) and generate a final production-readiness report. Use this skill whenever the user wants to build, finish, review, audit, harden, or ship a website, web app, SaaS, backend API, Flutter/Kotlin/Android/iOS/React Native app, or says "production ready", "full stack", "vibe coding", "deploy", "launch", "kya kuch missing hai", or "verify karo" — even if they only mention frontend + backend. AI agents usually stop at frontend + backend; this skill forces the other 11 layers to be built or consciously skipped, then verified with evidence.
---

> **Full-Stack Verify Navigation:** Covers Metadata, 13 production layers, Workflow (Steps 0–5 — **note:** includes `BUILD` & `Fix loop`, respect user approval / `AUDIT_ONLY` mode), Scoring & verdict, Tone, Don'ts. Start at [README.md](README.md) · Next: [02_web_verify_prompts.md](02_web_verify_prompts.md)

# Full-Stack Production Verify

## Why this exists

Vibe coding sees full-stack as **2 blocks: Frontend + Backend**. Production reality is **13 layers**. An AI that builds only 2 blocks ships something that demos fine and dies on day 1 (no auth rules, no rate limit, no backups, no logs, no rollback).

This skill makes the agent: **plan all 13 layers → (build only when explicitly authorized) → verify each with evidence → report (and fix only after approval per [`../orchestration/05_global_quality_gate.md`](../orchestration/05_global_quality_gate.md)).**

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
Create a table with all 13 layers. For each: decision = `BUILD` / `EXISTS` / `N/A (reason)` / `DEFER (risk accepted)`. A layer may never be silently missing. "N/A" and "DEFER" need a one-line reason. Use the **Project-profile applicability matrix** in [`../orchestration/01_master_router.md`](../orchestration/01_master_router.md) so offline-only apps mark absent server/cloud layers (`L6`, `L9` server, `L10` CDN, `L11` scaling, etc.) as `N/A` instead of failing them. Show the table to the user and proceed unless they object.

### Step 2 — Build _(only when authorized — skip in `AUDIT_ONLY` / `LAUNCH_VERIFY`)_
Skip this step during audit or verification runs. Only when the user explicitly requests building/scaffolding or approves edits (`APPROVED: ...`), implement the feature/project, touching every layer marked `BUILD`. Do not add layers the user's scale doesn't need — right-size (e.g., on one VPS, L11 may be "process supervisor + reverse proxy + documented scale-out path", not a cluster).

### Step 3 — Verify, layer by layer
For each layer L1…L13, run that layer's **Verify Prompt** from Part A (web) or Part B (app). Rules:
1. **Evidence or it didn't happen.** Run real commands (build, tests, curl, lint, grep, scanners, queries). Save output snippets.
2. **Status vocabulary** (only these): `PASS`, `PARTIAL`, `FAIL`, `UNVERIFIED` (could not run here — say exactly why and how the user can check), `N/A`.
3. Never mark `PASS` from reading code alone when the behavior can be executed.
4. Never claim a tool ran if it didn't. If the sandbox has no network/device/cloud access, mark `UNVERIFIED` and give the exact command for the user to run.
5. Each finding gets a severity: `CRITICAL` (data loss, auth bypass, secret leak, no backup), `HIGH`, `MEDIUM`, `LOW`.

### Step 4 — Fix loop _(central approval gate required)_
**Do not modify source automatically in `AUDIT_ONLY` or `LAUNCH_VERIFY` runs.** Deliver the report first and STOP for explicit approval (`APPROVED: <IDs/severity>` per [`../orchestration/05_global_quality_gate.md`](../orchestration/05_global_quality_gate.md)). Once explicitly approved (or when the user directly authorized a build-and-fix session), fix `CRITICAL` and `HIGH` findings, re-run each affected layer's verify prompt, and update status. Leave `MEDIUM/LOW` in the report with a recommended fix. Max 2 fix rounds per layer; after that, report it honestly instead of looping.

### Step 5 — Generate the report
Follow **Part C — Report Template**. Write `PRODUCTION_READINESS_REPORT.md` in the project root (or the user's requested format — if they want Word/PDF, use the docx/pdf skills on top of the same content). Then give the user a short summary in chat: verdict, score, top 3 blockers, what to do next.

## Scoring and verdict

**Primary (strict) score:** `PASS=1`, `PARTIAL=0`, `FAIL=0`, `UNVERIFIED=0`, `N/A` excluded → `Strict Readiness % = PASS / applicable layers × 100`.
**Secondary partial-credit view (display only, never primary):** `PARTIAL=0.5` → label explicitly as secondary.
A high percentage **never** overrides a failed or unverified critical gate. See [`../orchestration/05_global_quality_gate.md`](../orchestration/05_global_quality_gate.md).

Evaluate **in order 1 → 3 (first match wins)** per [`../orchestration/05_global_quality_gate.md`](../orchestration/05_global_quality_gate.md):

| Order | Verdict | Rule |
|-------|---------|------|
| **1** | **NOT READY** | Any open `CRITICAL` (if localized with clear fix plan and no other Rule 1 trigger, note unified verdict **`READY AFTER CRITICAL FIXES`**) OR any applicable core gate (`L3`/`L4`/`L8`/`L13` or profile equivalent) is `FAIL` OR strict score < 70% OR critical `UNVERIFIED` gaps make controlled testing unsafe |
| **2** | **PRODUCTION-READY** | _Only if Rule 1 did not match._ Strict ≥ 90% AND zero open `CRITICAL` AND **zero open `HIGH`** AND **all applicable critical/gate layers `PASS`** (every applicable profile-critical layer, not only L3/L4/L8/L13) AND zero material `UNVERIFIED` checks |
| **3** | **BETA / SOFT-LAUNCH ONLY** | _Fallback only if Rules 1 & 2 did not match._ Zero open `CRITICAL`, limited documented open `HIGH` or bounded non-safety `UNVERIFIED` gaps, explicit restrictions stated |

## Tone

Be blunt and peer-level, no diplomatic softening: say "L9 FAIL — login endpoint has no rate limit, brute-forceable" not "you might consider…". Reply and write the report in the user's language (Hinglish is fine if the user writes Hinglish); keep code, commands, and file names in English.

## Don'ts

- Don't stop at Frontend + Backend and call it done.
- Don't recommend heavy infra (K8s, multi-region) unless scale/budget justify it; recommend the cheapest option that passes the layer.
- Don't put secrets in reports, logs, or client code.
- Don't invent metrics (Lighthouse scores, latency, coverage) — measure or say `UNVERIFIED`.
- Don't mark a layer `N/A` just because it's hard.
