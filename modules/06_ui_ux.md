# Module 06 — UI and UX

Read core 01–05, your task assignment, the project profile and relevant activated domain packs. Apply each topic to all appropriate files and features. Use the criteria to instantiate atomic checks before grading; mark irrelevant checks N/A with reason. For runtime claims static evidence alone is insufficient. Submit findings and sanitized evidence using core 04 and template 03. Do not modify source.

## T051 — UI component quality

- **Inspect / detect:** Inspect actual component structure, reusable styles, controls and state bindings; distinguish copied placeholders and decorative features.
- **Verify / acceptance:** Exercise rendered component states and interactions, check clipping and disabled semantics. PASS if components render and fulfill actual purpose consistently.
- **Record / report:** Record screen/control, screenshot if authorized, issue and acceptance criterion.

## T052 — UX workflow consistency

- **Inspect / detect:** Compare similar flows, confirmation, irreversible actions, status feedback, terminology and back/cancel/retry behavior.
- **Verify / acceptance:** Follow typical and error user journeys; verify consistent results across entrypoints. PASS if no confusing or contradictory state transitions impede required use.
- **Record / report:** Report task, step, observed friction, impact and proposed improvement.

## T053 — Navigation and routing

- **Inspect / detect:** Inventory routes, links, deep links, tabs, redirects, back stack, auth guards and route parameters.
- **Verify / acceptance:** Exercise direct/deep links, back/restore, invalid IDs and permission/role changes. PASS if route lands correctly and data/auth checks hold.
- **Record / report:** Report broken routes, duplicate screens, stale route state and tested variants.

## T054 — Responsive and adaptive layout

- **Inspect / detect:** Inspect fixed dimensions, overflow, constraints, scaling, orientation, screen sizes, safe areas and keyboard insets.
- **Verify / acceptance:** Render supported small/large screens, orientation and text scaling; test long labels and forms. PASS if required content and controls remain usable, no material clipping.
- **Record / report:** Report device/viewport/text scale and exact screen issue; no invented screenshots.

## T055 — Animation and rendering performance

- **Inspect / detect:** Inspect unnecessary rebuilds, layout thrashing, excessive animation, GPU texture work and main-thread tasks.
- **Verify / acceptance:** Profile frame time/jank under target device/refresh rate; check reduced-motion preference when relevant. PASS against defined rendering budget and no functional regressions.
- **Record / report:** Report trace, frame stats, problematic widgets/loops and optimized alternative.

## T056 — Loading, empty and error states

- **Inspect / detect:** Review UI/API state models for idle/loading/success/empty/error/cancel/offline/permission states and repeated calls.
- **Verify / acceptance:** Simulate no results, slow operation, failure, retry and cancel safely; verify feedback matches actual state, no indefinite spinner or fake success.
- **Record / report:** Report state matrix and missing transitions; PASS when all relevant states have honest actionable representation.

## T057 — Form and input validation

- **Inspect / detect:** Inspect field types, required/optional data, sanitization, locale parsing, validation timing, submission and keyboard behavior.
- **Verify / acceptance:** Exercise valid, invalid, duplicate submission, accessibility and server/domain validation behavior. PASS if feedback and guards match business rules.
- **Record / report:** Report field/screen, expected/observed handling and regression scenarios.

## T058 — Accessibility and usability

- **Inspect / detect:** Review semantics, focus, keyboard navigation, screen-reader labels, contrast, text scaling, touch targets and accessible errors.
- **Verify / acceptance:** Use available accessibility tooling plus manual keyboard/screen reader/large text checks; state standard/target if known. PASS for applicable committed requirements, UNVERIFIED if no test.
- **Record / report:** Record exact screen/control barrier, severity and concrete remediation.

## T059 — Theme and design system consistency

- **Inspect / detect:** Inspect token use, light/dark/high contrast, typography, spacing, icon semantics and per-module hardcoded colors.
- **Verify / acceptance:** Render theme variants and key states; check readability and interaction labels. PASS if design is consistent and usable, not dependent on aesthetic preference.
- **Record / report:** List inconsistent components with visible impact and shared token guidance.

## T060 — Localization and internationalization

- **Inspect / detect:** Inspect string resources, plural grammar, date/currency/number formatting, RTL, Unicode and fallback language; avoid hardcoded user-visible strings when localization promised.
- **Verify / acceptance:** Exercise supported locale and long/RTL text if relevant, parse localized values and verify canonical storage. PASS when claimed locales work accurately.
- **Record / report:** Report missing translations, truncation, locale-specific calculations and unsupported locales explicitly.
