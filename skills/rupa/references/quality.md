# Verification matrix

Read available scripts before running them. Choose scoped checks, then relevant regression tests, lint, types and production build. Capture actual outcomes and distinguish existing failures. Never send real forms or make purchases for a test.

1. Run the primary journey from entry through completion. Exercise invalid input, retry, back, refresh, no results, slow loading and failure where relevant. Inspect console and network errors. Confirm persistence only when a storage layer exists.
2. Render representative states. For a responsive web build try widths 360, 390, 768, 1366, 1440 and 1920 plus awkward breakpoint edges. Check for unintended overflow, clipped content, overlays and missing assets. Inspect screenshots at small and large sizes. Recreate with long translated labels. Repeat the smallest phone width with text at 200%: every word stays on the screen and the text really grows. `inspect_large_text` in [automation](automation.md) does both.
3. Use keyboard alone. Check visible focus, semantic order, form errors, accessible names and reduced motion. Test zoom, screen reader announcements and contrast with available tools. State which checks remain manual.
4. Inspect loading cost, layout shifts, slow interactions, font fallbacks and the largest visible asset. Measure before optimizing. Do not equate a lab score with real traffic.
5. For public pages check meaningful headings, unique titles and descriptions, canonical URLs, crawlable links, valid social previews and accurate structured data where useful. Keep private pages behind authorization. Review indexing settings separately.
6. Summarize checked scenario, environment, result, unresolved issue and next action. Fix blockers and rerun before claiming completion.
