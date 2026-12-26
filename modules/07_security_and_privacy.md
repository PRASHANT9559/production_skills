# Module 07 — Security and privacy

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source.

## T061 — Application security audit

- **Inspect / detect:** Map trust boundaries, input surfaces, sensitive functions, configuration and least privilege; inspect authentication, injection, file handling, network and local storage.
- **Verify / acceptance:** Review source/linter in owned sandbox; test benign regression cases against local test instances, never unauthorized targets. PASS only against defined threat controls and evidence.
- **Record / report:** Report vulnerability class, affected surface/impact, evidence and mitigation; redact secrets.

## T062 — Authentication and authorization

- **Inspect / detect:** Trace authentication lifecycle, session/token handling, role checks, object ownership, guards and service endpoints.
- **Verify / acceptance:** Test owned test identities, invalid/expired sessions, denied roles, logout and cross-entity access; verify enforcement in authoritative layer. PASS when access denied safely and correct roles allowed.
- **Record / report:** Report bypass/missing checks, affected data/action, relevant variant and regression matrix.

## T063 — OWASP vulnerability verification

- **Inspect / detect:** Check applicable injection classes (SQL/command/template/path), XSS, CSRF, SSRF, insecure deserialization, access control, misconfiguration and vulnerable components.
- **Verify / acceptance:** Use safe static analysis and non-destructive local validation with authorization; distinguish potential from confirmed. PASS each applicable control only with required evidence.
- **Record / report:** Map finding to relevant vulnerability category, trust boundary, risk and defensive remediation; no live exploitation.

## T064 — Sensitive data exposure

- **Inspect / detect:** Inspect logs, diagnostics, exports, crash reports, caches, screenshots, user records, metadata, network requests and developer responses.
- **Verify / acceptance:** Trace sensitive fields into sinks; review sanitized test outputs and permissions. PASS when sensitive data is minimized/redacted and retained only as required.
- **Record / report:** Record data types/locations without values, audience, retention and exposure impact.

## T065 — Encryption and key management

- **Inspect / detect:** Review transport and local protection, key generation/storage/rotation, nonce use, certificate handling and secure deletion requirements.
- **Verify / acceptance:** Check approved libraries/config and test key lifecycle with isolated keys; verify downgrade and failure policy. PASS if required data protection and authenticated transport/storage meet project threat model.
- **Record / report:** Report weak/missing protection or unverifiable configuration, recommend vetted primitives and platform keystore.

## T066 — Secrets and credentials detection

- **Inspect / detect:** Scan source/history where authorized, manifests, CI, examples, binaries/configs and logs for credentials and secret-like values.
- **Verify / acceptance:** Confirm whether real secret, placeholder or false positive without printing value; inspect production injection and secret boundaries. PASS if no exposed live secrets or unsafe defaults.
- **Record / report:** Report redacted path/range and rotation/revocation recommendation; never transmit secrets or automatically rotate.

## T067 — Dependency and supply-chain security

- **Inspect / detect:** Inspect lockfiles, transitive dependency origins, integrity/signatures where applicable, known advisory tooling and install scripts.
- **Verify / acceptance:** Run existing offline/safe ecosystem audit if available; if advisory data stale/no network report limitations; verify runtime relevance and versions. PASS only for documented verified scope.
- **Record / report:** Report dependency/version, evidence/advisory freshness, exploitability assessment and compatible remediation path.

## T068 — Permission and privilege management

- **Inspect / detect:** Inventory OS capabilities, service/database roles, file access, elevated functions, permissions prompt and denied paths.
- **Verify / acceptance:** Test least privilege in sandbox, denied/revoked permission, correct role scope and fallback. PASS if actions require only necessary permission and never silently fabricate or bypass.
- **Record / report:** Report overbroad/missing permissions and effect, required changes and denied-path tests.

## T069 — Threat modeling and attack surface

- **Inspect / detect:** Inventory assets, data flows, actors, trust boundaries, entrypoints, operational threats and abuse cases; prioritize realistic risks.
- **Verify / acceptance:** Trace mitigations to code/config/tests and check assumptions, including offline device compromise limits. PASS when material risks have evidenced controls or explicitly block readiness.
- **Record / report:** Produce threat-control matrix with residual risks, owners, applicable tests and limits.

## T070 — Privacy and unauthorized data collection

- **Inspect / detect:** Inspect consent, telemetry, permissions, user data retention/deletion/export, third-party SDKs and offline/privacy claims.
- **Verify / acceptance:** Trace actual outbound data and local writes using safe test environment, test consent revocation and deletion where required. PASS if collection limited to authorized purposes and policy claims match actual behavior.
- **Record / report:** Report data category/purpose/destination/retention, permission and evidence; flag unauthorized transmission; do not claim legal certification.
