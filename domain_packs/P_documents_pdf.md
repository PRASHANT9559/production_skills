# Domain pack P — Documents, PDF and OCR

**Activation:** Activate for PDF readers/editors, OCR, indexing and format conversion (e.g. DOCINT or DocuForge). Related T020,T027,T032,T035,T037,T044–T050,T076,T079,T085.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs P-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## P-01 — Format and parsing

- **Inspect:** Inspect real parsing/rendering pipeline, page order, rotations, encrypted/password handling, Unicode/fonts, annotations and malformed docs.
- **Verify:** Use authorized local test docs with known expected output and boundary formats; verify page count/render/content and explicit unsupported cases.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## P-02 — Conversion and export

- **Inspect:** Trace merge/split/compression/image conversion/OCR through native codecs and actual written output; verify permissions and metadata.
- **Verify:** Open output with independent reader/parser where available, compare expected pages/text/quality, validate integrity and no fake progress/success.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## P-03 — Accuracy and provenance

- **Inspect:** Review OCR confidence, layout reading order, source coordinates, extraction quality and derived data.
- **Verify:** Compare to human/reference ground truth on representative docs; label OCR estimates/errors, do not fabricate text or source data.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## P-04 — Large files and privacy

- **Inspect:** Review streaming, chunking, memory limits, temp files, cancellation, encryption, local-only promise.
- **Verify:** Test representative large files and interrupted export in disposable directory; measure peak RAM/time and verify cleanup and no unauthorized uploads.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
