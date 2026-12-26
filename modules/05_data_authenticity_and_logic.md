# Module 05 — Real data and business logic

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source.

## T041 — Mock and dummy data detection

- **Inspect / detect:** Search source/assets/configs/seeds/tests/migrations for mock/demo/dummy/sample/fixture, fabricated identities, placeholder charts and test endpoints.
- **Verify / acceptance:** Trace production entrypoints, dependencies/build flags and release package; classify every occurrence using the five categories below. PASS if no fake data reaches production as real.
- **Record / report:** Register path, symbol, category, reachability, effect, priority; preserve isolated tests/reference data.

Classify each occurrence exactly once: (1) legitimate required unit/integration fixture; (2) dev-only correctly isolated; (3) accidentally reachable in production; (4) incomplete temporary implementation; (5) legitimate sourced reference/specification data. Do not delete tests or reference constants. Categories 3/4 need findings when production behavior is affected. If real data is unavailable, represent Unavailable / Unsupported / Not measured / Permission required / Offline; never substitute fabricated values.

## T042 — Hardcoded and placeholder output

- **Inspect / detect:** Find fixed values, lorem ipsum, default arrays/history, fixed success responses, hardcoded credentials/IDs and sample screens.
- **Verify / acceptance:** Trace source and fallback paths; verify constants that are legitimate spec/reference and labels for uncertainty. PASS if outputs derive from correct source/intent and unavailable values aren't fabricated.
- **Record / report:** Record output location and whether production reachable, reference provenance or corrective real-source plan.

## T043 — Fake algorithm and simulated results

- **Inspect / detect:** Find RNG/time seeded measurements, stub scoring, fixed inference response, simulated progress/result masquerading as real, guessed benchmark values.
- **Verify / acceptance:** Execute actual algorithm/inference/measurement on known real test input; compare output with independent result or invariants and verify failure branches. PASS if real computation runs and simulation is explicitly labeled/isolated.
- **Record / report:** Document real workload vs fake, output provenance, reproducibility and impact; P0 when shown as real.

## T044 — Real data source verification

- **Inspect / detect:** Trace sensor/OS API, DB, user input, file, API, calculation and cache sources; check environment/device/tenant association.
- **Verify / acceptance:** Observe actual source→transformation→display/export path; verify unsupported API/permission and offline behavior, source timestamp and lineage. PASS when real origin and correctness are evidenced.
- **Record / report:** Record field/source/method, identity, freshness, availability, status and display label.

## T045 — Data accuracy and authenticity

- **Inspect / detect:** Inspect units, accuracy, stale/default values, source confidence, detected vs estimated/cached/user-entered/derived and potentially misleading labels.
- **Verify / acceptance:** Compare against reference or known inputs; verify missing values don't enter aggregates, historical records retain original identities, and estimates are identified. PASS against defined tolerance/provenance contract.
- **Record / report:** Report expected/observed value, uncertainty and identity, restrictions and any fake as severity gate.

## T046 — Mathematical formula verification

- **Inspect / detect:** Inventory formulas, aggregations, weights, normalization, unit conversions, money/time/rounding and precision.
- **Verify / acceptance:** Test independently calculated examples, extreme/boundary values, zero, invalid, overflow, float precision and timezone/DST. PASS with domain-appropriate tolerance and correct exclusion of failed values.
- **Record / report:** Record formula/source, inputs, expected/observed outputs and regression cases.

## T047 — Business rule correctness

- **Inspect / detect:** Compare pricing, scoring, entitlement, ranking, permission decisions and status transitions to authoritative requirements.
- **Verify / acceptance:** Run decision-table scenarios including invalid and conflicting rules; check duplicates and bypass paths. PASS when required rules hold, including failure and edge cases.
- **Record / report:** Map rule IDs to implementation and evidence, mismatch, user impact and fix acceptance.

## T048 — Data validation and sanitization

- **Inspect / detect:** Inspect input contracts, parsing, ranges, schema and output encoding across UI/API/FFI/file imports; do not confuse validation with security escaping.
- **Verify / acceptance:** Test valid, malformed, null, long, out-of-range and locale cases in safe environment. PASS if invalid input fails safely and correct data is retained.
- **Record / report:** Record validation gaps, error handling and boundary/mutation point; cross-reference security issues.

## T049 — Data lifecycle and ownership

- **Inspect / detect:** Map creation, transformation, cache, persistence, export, update, retention, deletion and audit history; track owner/entity/session/device/tenant.
- **Verify / acceptance:** Test restart, owner switch, account/tenant separation, deletion and update; verify stale/incorrect attribution absent. PASS if lifecycle and ownership invariants hold.
- **Record / report:** Document data flow, identity keys, orphan risks, privacy and integrity impact.

## T050 — Edge cases and boundary conditions

- **Inspect / detect:** Identify empty/large input, zero/negative, max/min, malformed formats, unsupported feature, permission loss, timezone and concurrency interactions.
- **Verify / acceptance:** Run boundary values and state-transition cases; compare actual behavior and error outputs. PASS if documented limits handled safely without default fabricated results.
- **Record / report:** Provide edge-case matrix with attempted/expected/observed and gaps; route material failures to related topics.
