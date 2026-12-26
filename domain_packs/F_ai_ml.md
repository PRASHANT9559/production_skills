# Domain pack F — Artificial intelligence / ML / LLM / SLM

**Activation:** Activate for model training, vision, on-device inference, LLM/SLM, RAG, embeddings or AI tool use. Related T032,T033,T035,T037,T043–T050,T067,T070,T094.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs F-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## F-01 — Model and data provenance

- **Inspect:** Inspect model/version/hash, license, download/packaging, dataset provenance, splits, consent, preprocessing/tokenization and labels.
- **Verify:** Verify actual model loaded, real input inference and output contract using known evaluation samples; no canned results or silent fallback.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## F-02 — Accuracy

- **Inspect:** Review metrics, task-specific ground truth, data leakage, calibration, nondeterminism, hallucination/uncertainty handling and output postprocessing.
- **Verify:** Use held-out or representative tests with documented metric definitions; compare expected tolerances and state limitations; do not fabricate accuracy.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## F-03 — On-device budgets

- **Inspect:** Inspect weight precision/quantization, operator support, runtime (NCNN/native/etc.), memory/CPU/GPU, model copies, concurrency and offline promise.
- **Verify:** Measure artifact size, peak RAM and actual latency/throughput on supported target; verify fallback semantics and no unexpected remote inference.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## F-04 — Safety and privacy

- **Inspect:** Trace prompts, documents, retrieved context, tool calls, PII, logs, untrusted prompt/tool injection and permission controls.
- **Verify:** Test benign adversarial inputs in sandbox; ensure context/tool isolation, user confirmation for sensitive actions, redaction, bounded execution and honest failures.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
