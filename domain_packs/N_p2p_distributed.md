# Domain pack N — Peer-to-peer and distributed systems

**Activation:** Activate for peer communication, replicated state, libp2p or decentralized systems. Related T020,T062,T065,T072–T079,T083,T089.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs N-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## N-01 — Network and identity

- **Inspect:** Inspect peer identity, authenticated handshake, key lifecycle, NAT/traversal assumptions, message framing and protocol compatibility.
- **Verify:** Use isolated test nodes, verify authorization and identity across connection changes, deny invalid peers.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## N-02 — Consistency

- **Inspect:** Review ordering, duplication, partitions, conflict handling, retries, idempotence and replication semantics.
- **Verify:** Test delayed/dropped/replayed messages and concurrent updates in local cluster/controlled network, compare invariant.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## N-03 — Resources and lifecycle

- **Inspect:** Inspect peer/connection limits, backpressure, discovery, background processing, timeout and cancellation.
- **Verify:** Measure bounded throughput/memory and idle behavior; verify reconnect and resource cleanup.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## N-04 — Privacy and failure

- **Inspect:** Trace metadata, key storage, retention, offline delivery limitations, error/fallback behavior.
- **Verify:** Verify actual transmission and storage policy, avoid claims of anonymity/security not evidenced; document connectivity limits.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
