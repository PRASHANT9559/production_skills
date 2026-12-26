# Domain pack Q — Image, video and audio processing

**Activation:** Activate for media converters/editors, playback, segmentation and media codecs. Related T020,T027,T031–T040,T043–T050,T076,T085.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs Q-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## Q-01 — Format contracts

- **Inspect:** Inventory supported input/output codecs/containers, color spaces, metadata, EXIF/orientation, timebase/sample rate and unsupported claims.
- **Verify:** Run authorized test media through actual decode/encode, compare metadata/dimensions/duration and inspect independent playback.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## Q-02 — Transform correctness

- **Inspect:** Trace crop/filter/background segmentation/resampling/retiming/export, alpha and color/audio quality.
- **Verify:** Compare deterministic reference/golden outputs or controlled quality criteria; label lossy transformations and inference uncertainty.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## Q-03 — Resources

- **Inspect:** Inspect streaming, native buffers, image tiling, GPU transfers, memory peaks and cancellation, long media batches.
- **Verify:** Measure representative large media processing and low-RAM device behavior; validate output and cleanup.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## Q-04 — Licensing and privacy

- **Inspect:** Review codec/model/assets license obligations, local processing, temp paths, metadata stripping and uploads.
- **Verify:** Inspect package/config and authorized test artifacts; verify privacy claims and export handling; no unauthorized media use.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
