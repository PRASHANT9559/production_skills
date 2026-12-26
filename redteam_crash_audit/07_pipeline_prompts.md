> **Red Team & Crash Audit Navigation:** Covers **Part 7** (Stage 1–6 prompts & JSON schemas for deterministic/local-model pipelines). Prev: [06_crash_forensics.md](06_crash_forensics.md) · Next: [08_execution_workflow.md](08_execution_workflow.md)

# PART 7 — Stage prompts and JSON schemas

Use these schemas for pipeline runs. When no pipeline is used, keep equivalent fields in working notes and map to Part 9 report records.

## 7.1 Stage 1 — Fingerprint

```text
Task: fingerprint this project from the file tree and manifest files below.
Return ONLY JSON matching the schema in Part 2.4 (project_types, stack, entry_points,
trust_boundaries, crown_jewels, platforms, evidence, not_provided).
Use only what is in the input. If unsure of a type, omit it.

[FILE TREE]
{{file_tree}}
[MANIFESTS]
{{manifests}}
```

## 7.2 Stage 2 — Prescan (deterministic, no model)

Run searches based on Part 3 patterns and produce candidates:

```json
[
  {"file": "lib/example.dart", "line": 42, "pattern": "Hardcoded secrets", "excerpt": "redacted candidate"}
]
```

Candidates are unverified. Never include a candidate in final findings without trace and verification.

## 7.3 Stage 3 — Chunk audit, Mode A

```text
Project fingerprint: {{fingerprint_json}}
Relevant domain modules: {{module_texts}}
Pre-scan candidates in THIS chunk (unverified; verify each): {{candidates}}

Audit ONLY the code below. File: {{path}}  Lines: {{start}}-{{end}}
Line numbers are prefixed; copy snippets WITHOUT the prefix.

{{numbered_code}}

Return ONLY JSON:
{
  "findings": [
    {
      "id": "F-<short>",
      "title": "<specific defect title>",
      "category": "<verified MASVS/OWASP/CWE or 'Unclassified'>",
      "cwe": "CWE-### or null if not verified",
      "severity": "CRITICAL|HIGH|MEDIUM|LOW|INFO",
      "confidence": "CONFIRMED|PROBABLE",
      "evidence_status": "PROVEN_BY_CODE|VERIFIED_CONFIGURATION|NEEDS_VERIFICATION",
      "file": "{{path}}",
      "line_start": 0,
      "line_end": 0,
      "snippet": "<verbatim code, max 8 lines>",
      "trace": {"source": "...", "path": "...", "sink": "..."},
      "trigger": "<exact attacker/user steps or input>",
      "impact": "<what happens>",
      "fix": "<concrete fix; suggested patch only>",
      "verify_test": "<one-line or specific regression test>",
      "needs_context": ["<file:symbol still needed to confirm, if PROBABLE>"]
    }
  ],
  "needs_runtime_checks": [
    {"what": "...", "how_to_check": "...", "why_it_matters": "..."}
  ]
}
Apply rules E1-E13. Empty arrays are valid and preferred over weak findings.
```

## 7.4 Stage 3B — Crash audit, Mode B

```text
{{if crash_log}}CRASH LOG (authoritative; start here):
{{crash_log}}
Map every frame to the code below, quote the failing line, find the ORIGIN of the bad value.{{/if}}
Audit ONLY the code below for crash sites. File: {{path}}  Lines: {{start}}-{{end}}

{{numbered_code}}

Return ONLY JSON:
{
  "crashes": [
    {
      "id": "C-<short>",
      "title": "<specific crash>",
      "exception": "<exact exception/signal/event type>",
      "evidence_status": "REPRODUCED|PROVEN_BY_CODE|NEEDS_VERIFICATION",
      "file": "{{path}}",
      "line_start": 0,
      "line_end": 0,
      "snippet": "<verbatim code>",
      "trigger": "<ONE sentence: exact condition that makes this crash>",
      "origin": "<where the bad value comes from (file:line) or NOT PROVIDED>",
      "likelihood": "ALWAYS|COMMON|EDGE|RELEASE_ONLY|DEVICE_SPECIFIC",
      "confidence": "CONFIRMED|PROBABLE",
      "event_type": "fatal_exception|caught_exception|uncaught_failure|assertion|build_failure|anr|freeze|os_kill|unknown",
      "fix_patch": "<minimal suggested correction; not applied>",
      "verify_test": "<one-line way to confirm the fix>",
      "needs_context": []
    }
  ]
}
Rule C1: no trigger sentence = do not report. Follow Part 6 proof standard.
```

## 7.5 Stage 4 — Verify (per finding)

```text
Re-examine this single finding using the extra code provided. Try to DISPROVE it.
Finding: {{finding_json}}
Extra code (callers/guards/server rules/tests): {{extra_code}}

Return ONLY JSON:
{
  "verdict": "CONFIRMED|DOWNGRADED|REJECTED",
  "evidence_status": "REPRODUCED|PROVEN_BY_CODE|VERIFIED_CONFIGURATION|NEEDS_VERIFICATION|BLOCKED",
  "new_severity": "CRITICAL|HIGH|MEDIUM|LOW|INFO or null",
  "reason": "<one sentence citing exact file:line>",
  "guard_found": "<file:line or none>"
}
REJECT if a guard exists, if input is not attacker/user-controlled, if code is unreachable or
test-only/debug-only, or if the evidence does not support the claimed impact.
```

## 7.6 Stage 5 — Attack chains

```text
You are given verified findings (id, title, severity, one-line impact, file:line).
Build up to 5 realistic attack chains an attacker could run end-to-end, combining findings.
Use ONLY the given finding ids. Do not invent findings or steps that require unverified access.
Return ONLY JSON:
{
  "chains": [
    {
      "name": "...",
      "steps": [{"finding_id": "F-..", "action": "..."}],
      "end_impact": "...",
      "combined_severity": "CRITICAL|HIGH|MEDIUM|LOW"
    }
  ]
}
```

## 7.7 Stage 6 — Executive summary

```text
Write a concise executive summary for a non-technical owner: overall risk level, top 3 confirmed
issues in plain language, and what to fix first. Use ONLY the numbers and titles below.
Do not add new claims or findings.
{{counts_and_top_titles}}
```
