# Module 04 — Performance and resource optimization

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source.

## T031 — CPU usage optimization

- **Inspect / detect:** Find hot loops, repeated recomputation, excessive polling, serialization, blocking calls, unbounded workers and inappropriate parallelism.
- **Verify / acceptance:** Profile release-like builds on representative workloads; record CPU time/utilization, device, input and baseline; distinguish idle/active. PASS against declared budget with correct output.
- **Record / report:** Rank measured hotspots, evidence, candidate optimization and before/after benchmark plan; no assumed speedup.

## T032 — RAM usage optimization

- **Inspect / detect:** Inspect retained collections, caches, buffers, copies, model weights, native heap, allocation churn and peak simultaneous jobs.
- **Verify / acceptance:** Measure baseline/peak/resident memory and repeated workload growth with platform tools and representative low-RAM environment. PASS against memory budget without incorrect results.
- **Record / report:** Report memory peaks, allocation owners, OOM risks, test conditions and bounded cache/streaming options.

## T033 — GPU usage optimization

- **Inspect / detect:** Inspect GPU workload, rendering/inference transfers, shader compilation, texture/model allocations, synchronization and CPU fallback.
- **Verify / acceptance:** Profile actual supported GPU or emulator capability; record frame/GPU memory/utilization if available and output parity. PASS within budget; if GPU not used mark N/A with rationale.
- **Record / report:** Report device/backend, GPU bottleneck or fallback limits, correctness/thermal tradeoffs.

## T034 — Battery consumption optimization

- **Inspect / detect:** Inspect wake locks, timers, background jobs, polling, sensor rates, radio use, CPU/GPU load and retries.
- **Verify / acceptance:** Measure battery/energy under controlled device power/temperature/network and fixed workload where feasible; do not treat CPU alone as energy measurement. PASS against defined budget.
- **Record / report:** Report idle vs active drain/estimate distinction, evidence, background activity and efficient alternatives.

## T035 — Application size optimization

- **Inspect / detect:** Inspect package contents, assets, models, native ABIs, debug symbols, unused dependencies and duplicated resources.
- **Verify / acceptance:** Measure actual release artifact/download/install size by variant, compare budget and dependency contribution; verify stripping/compression does not break features.
- **Record / report:** Report size units and variants, major contributors, supported ABI/model tradeoffs and safe changes.

## T036 — Startup and loading time optimization

- **Inspect / detect:** Trace cold/warm startup, synchronous initialization, migrations, model loading, asset decode and main-thread blocking.
- **Verify / acceptance:** Measure repeated startup/first useful render or request time with documented workload/platform, p50/p95 where meaningful. PASS against startup budget and correct initial state.
- **Record / report:** Report timings, sample count, warmup, hotspots, and verification plan for lazy/deferred work.

## T037 — Algorithm and time complexity

- **Inspect / detect:** Inspect loops/data structures, sorting, search, nested queries, combinatorial growth and worst-case inputs.
- **Verify / acceptance:** Analyze time/space complexity from code and measure scaling across input sizes; test correctness with edge cases. PASS when complexity supports expected bounds.
- **Record / report:** Report algorithm, size variable, complexity basis, measured growth and tradeoffs.

## T038 — Memory leak and resource leak detection

- **Inspect / detect:** Trace file descriptors, sockets, subscriptions, textures, threads, native allocation ownership, cleanup on exceptions/cancel/dispose.
- **Verify / acceptance:** Run repeat/open-close/cancel cycles and leak diagnostics under controlled conditions; distinguish caches from unbounded growth. PASS if resources return to justified steady state.
- **Record / report:** Report retained object/handle, owner, reproduction and lifecycle fix; flag UB/crash risks.

## T039 — Unnecessary background processing

- **Inspect / detect:** Inspect timers, polling, services, schedulers, event listeners and jobs that continue after feature/app closes.
- **Verify / acceptance:** Observe idle/background lifecycle and repeated startup behavior, check permissions and cancel. PASS when necessary work is scoped, bounded and stopped appropriately.
- **Record / report:** List background task purpose, trigger, duration, resources, evidence and event-driven alternative.

## T040 — Low-end device and thermal optimization

- **Inspect / detect:** Review adaptive concurrency, memory tiers, thermal throttling, fallbacks, offline hardware support and batch sizes.
- **Verify / acceptance:** Run supported low-end representative device or constrained test environment; record temperature/clock/power where available, sustained workload correctness, responsiveness and memory. PASS against target budgets.
- **Record / report:** Report device capability and limits, real vs extrapolated results, adaptive quality/throughput options. Do not promise unsupported hardware performance.
