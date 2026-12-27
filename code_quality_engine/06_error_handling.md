# 06 — Error handling and reliable workflows

Use for API/UI handlers, parsing, files, database, native/FFI, asynchronous work and boundary conditions. Complements T029, T048 and T071–T079. Diagnose root causes, not merely suppress symptoms.

## Define the contract at every boundary

List valid inputs, untrusted inputs and explicit failure categories (invalid, unsupported, denied, unavailable, timeout, cancelled, conflict, corruption, internal error). Validate at authority boundary as well as useful UI feedback. Keep typed results/errors or existing structured error contracts; no invented fallback values, success codes or generic swallowed exceptions.

- Distinguish success, partial work, empty result, unavailable, cancelled and failure. Never count failed or skipped work as a real measurement or successful export. Default zero is not a legitimate source unless specified and labeled.
- Propagate the original actionable cause through error translation. At native/language boundaries, define ownership, error code/result mapping and unwind/exception handling appropriate to the ABI/compiler settings. Do not assume all FFI panics are catchable.
- Handle missing permissions, unsupported platform APIs, invalid parse, resource limits, missing/deleted files, network offline, auth expiry and configuration mismatch. Do not bypass security checks to make a test pass.
- Release resources in guaranteed lifecycle paths (finally/dispose/RAII/owned callbacks as appropriate), including cancellation, component teardown and failed initialization. Bound retries with deadlines/backoff and only retry idempotent work or work with verified duplicate prevention.
- Use atomic writes/transactions or explicit resumable checkpoints for multistep effects. Preserve existing user data and consistency on interruption. Do not mask transaction failure or treat a written partial file as complete.
- Redact credentials and personal data in exception messages/telemetry. Use useful localized user messages and bounded diagnostic context; avoid displaying internal sensitive details or auto-uploading logs without approval.

## Failure scenario matrix

For each affected workflow, instantiate relevant acceptance checks rather than testing only the happy path:

| Scenario | Expected observable response |
| --- | --- |
| Empty/invalid input | Correct validation; no unintended state or effect |
| Dependency unavailable | Honest status; documented safe retry or no-op |
| Permission denied/revoked | No prohibited operation; actionable feedback |
| Timeout/cancel | Work stops or documented safe continuation; cleanup and accurate state |
| Retry/replay/double action | No duplicate side effects; correct dedup/idempotency |
| Lifecycle teardown | No stale UI access, leaked listeners, unsafe memory ownership |
| Partial write/process interruption | Recoverable state or rollback; no false success |
| Overflow/large malformed input | Bounded error; no corruption or uncontrolled allocation |

Exercise failures only in authorized isolated environments using disposable data. Do not mutate production, intentionally crash live apps, or contact unapproved endpoints. Verify exact effect/state and redacted logs, not just a caught exception.

If a failing case cannot be exercised, trace guards and handlers, classify the proof accurately, and mark runtime outcome UNVERIFIED. Keep failed acceptance checks open until a real result supports closure.
