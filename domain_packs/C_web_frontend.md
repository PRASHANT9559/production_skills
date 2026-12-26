# Domain pack C — Web frontend

**Activation:** Activate for SPA, SSR, PWA, browser components and forms. Related T022,T027,T051–T060,T061–T064,T089,T095,T096.

Read core 01–05 and related assigned universal modules. This pack adds specialized project-specific checks, not a parallel score for the same acceptance criterion. Assign pack-specific IDs C-01, etc., or reference an existing universal check where equivalent. For each applicable check record required evidence, expected and actual behavior, PASS/FAIL/UNVERIFIED/N/A, snapshot, variant and finding IDs; N/A requires justification. Never change source or run unsafe tests.

## C-01 — Route and interaction

- **Inspect:** Inventory routes including direct navigation, history, auth guards, components, forms and API status.
- **Verify:** Test on supported browsers and viewports; verify actual effects, loading/empty/error/offline and forbidden routes.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## C-02 — Rendering and assets

- **Inspect:** Inspect hydration, unnecessary re-renders, bundle splits, image sizing/cache, font layout and SSR/SEO metadata when required.
- **Verify:** Measure production bundle and page/frame/load metrics under controlled device/network; inspect visual/accessibility states.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## C-03 — Web security

- **Inspect:** Check client-side secrets, storage, output encoding, XSS/CSRF/CSP, cookies/session and server authorization assumptions.
- **Verify:** Use safe local tests and static analysis; verify auth and encoding boundaries; never treat client guard as authoritative.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.

## C-04 — Compatibility

- **Inspect:** Check accessibility semantics, focus, keyboard, responsive layouts, locales, offline PWA/cache versioning.
- **Verify:** Test supported browser/device matrix and stale cache/deployment transition; report untested targets.
- **Acceptance:** pass only when the relevant contract and safeguards above are demonstrated with the required evidence; otherwise fail or mark unverified with prerequisites. Record actual conditions, result, impacts and minimal corrective action.
