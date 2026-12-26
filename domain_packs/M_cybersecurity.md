# Domain pack M — Defensive cybersecurity applications

**Activation:** Activate for authorized scanners, defensive security, diagnostics or security audit utilities. Related T043–T045,T061–T070,T089,T094.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs M-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## M-01 — Authorization boundaries

- **Inspect:** Inspect consent/scope, target allowlist, privileges, timeouts, rate limits and tool isolation.
- **Verify:** Use owned lab targets or fixtures only; verify scope restrictions, denied operations and no unintended traffic.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## M-02 — Result authenticity

- **Inspect:** Trace scanner/probe/measurement actual execution, evidence, confidence, false positives/negatives and unsupported states.
- **Verify:** Compare controlled known test cases and independently verify findings; no fabricated vulnerability detections.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## M-03 — Sensitive output

- **Inspect:** Review logs, captured data, token handling, retention, export/redaction and isolation.
- **Verify:** Test with synthetic secrets/records; verify no raw secrets or unapproved retention or transmission.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## M-04 — Defensive safety

- **Inspect:** Inspect non-destructive defaults, cancellation, bounded parallelism, safe packaging, update provenance.
- **Verify:** Verify in isolated lab with explicit scope; no exploit against real systems; report limitations and mitigation only.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
