> **Full-Stack Verify Navigation:** Covers **Part C — Report Template** (`PRODUCTION_READINESS_REPORT.md`). Note: where the prompt below cites `SKILL.md` for scoring rules, see [01_workflow_and_scoring.md](01_workflow_and_scoring.md). Prev: [03_app_verify_prompts.md](03_app_verify_prompts.md) · Index: [README.md](README.md)

# Part C — Report Template (`PRODUCTION_READINESS_REPORT.md`)
Fill every section. Keep findings blunt and evidence-backed. Do not paste secrets. If a value was not measured, write `UNVERIFIED`, never guess.

---

## Report-Generation Prompt (run as the last step)

> Generate `PRODUCTION_READINESS_REPORT.md` from the verification results of this session. Use the template below exactly. Compute the **primary strict score** (PASS=1, PARTIAL=0, FAIL=0, UNVERIFIED=0, N/A excluded) and optionally show PARTIAL=0.5 only as a labeled secondary view. Apply the tightened verdict rules in [01_workflow_and_scoring.md](01_workflow_and_scoring.md) and [`../orchestration/05_global_quality_gate.md`](../orchestration/05_global_quality_gate.md) (all applicable critical/gate layers must PASS, zero open CRITICAL and zero open HIGH, zero material UNVERIFIED checks, evaluated first-match-wins — score alone never earns PRODUCTION-READY). Every PASS must cite evidence; every FAIL/PARTIAL must have severity, impact, and a concrete fix. List everything that could not be verified here and the exact command/step for the user to verify it. End with a prioritized roadmap. Then give a 5-line chat summary: verdict, score, top 3 blockers, first action, what is UNVERIFIED.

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
