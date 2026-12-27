# 04 — Memory, battery and resource efficiency

Activate for offline-first applications, large documents/media/datasets, hardware diagnostics, native bridges, inference, UI-heavy or long-running workloads. Complements T031–T040, T072–T080 and packs D/E/K/P/Q/F. Resource-saving changes must preserve correctness, safety, output quality and user expectations.

## Map lifecycle and budgets

Record the target device(s), actual runtime, OS, package size budget, workload/input sizes, concurrent tasks, latency, supported feature limits and memory/energy constraints. If the user targets low-end Android hardware, use that capability as an explicit test profile rather than assuming any RAM or GPU availability. Inventory allocation, ownership and release points for buffers, files, handles, sockets, streams, subscriptions, threads, GPU textures and model weights. Distinguish app process RSS/heap/native/GPU where tools support that distinction.

| Resource | Quality practice | Verification |
| --- | --- | --- |
| RAM | Bounded caches/queues; streaming for large inputs; avoid simultaneous full copies | Peak and steady state; repeated run/cancel/restart |
| CPU | Avoid blocking UI/hot paths, polling and redundant computation | Profile representative input plus idle |
| GPU | Avoid excess textures/transfers; supported device/backend fallback | Actual rendering/inference performance and output parity |
| Battery | No unnecessary wake locks, periodic jobs or network polling | Device energy or explicitly labeled proxy; conditions logged |
| Storage | Atomic writes, quota/free-space handling, temporary cleanup | Disposable file tests and integrity checks |
| Package | Measure release artifact by target; justify native ABIs/models/assets | Artifact size plus supported variant checks |
| Concurrency | Bound workers, buffers and retries, backpressure and cancellation | Stress test and clean shutdown |

## Offline-first/mobile/native patterns

- Prefer local computation and already available runtime/libraries where the project requires it. Do not introduce remote APIs/fetches, hosted dependencies or server fallback without explicit approval.
- Process chunks or pages/tiles for PDFs, images/audio/video and large datasets. Avoid unnecessary base64/JSON copies, full-file decoding and cross-language round trips; treat zero-copy as a lifetime/ownership contract, not a universal goal.
- For Flutter + Rust/Kotlin/C/C++ boundaries, map allocation owner, buffer lifetime, release protocol, error conversion, cancellation and invocation thread. Never pass a borrowed buffer to an async task whose lifetime is not guaranteed. Avoid unnecessary crossings and full serialization; validate lengths and bounds before sharing.
- Keep UI responsive by using appropriate worker/isolate/native execution without unbounded parallelism. Ensure progress comes from real workload milestones, not fake timers claimed as work.
- For on-device model use, account for actual weights, tensors, copies, accelerator support, quantization/output accuracy and fallback. Use smaller models only when contract and independently verified quality permit.
- Adapt workload size/concurrency using documented capability and memory pressure; fail honestly when unsupported. Stop background work after feature/session closes. Respect platform restrictions and cancellation.

## Measurement and acceptance

Use the existing allowed profiling tools and a representative build. Record baseline and candidate on the same device/input/version, with warmup, repetitions, peak RAM and unit definitions, measured timing/CPU/energy where supported. Check output integrity and quality after each optimization. Never infer power savings solely from faster runtime or report unsupported GPU metrics as real.

For leaks, repeat open/process/cancel/close and observe retained resources, distinguishing legitimate bounded cache from unbounded growth. Test failure/permission loss/low storage/interrupted write with disposable input. Keep partial outputs labeled, remove only authorized temporary files, preserve original data.

If environment lacks the target hardware, tools or authorization, capture the exact unverified test and budget rather than inventing a result. Roll back an approved optimization if it breaks correctness, contracts, cleanup or compatibility. Record measured improvement, any regression/tradeoff and what remains unverified.
