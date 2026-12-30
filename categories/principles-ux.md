---
area: principles-ux
title: UX principles
use_when: states, accessibility basics, touch targets, heuristics
demo_filter: principles
demo_gallery: demos/index.html
related_areas: [forms-inputs, layout-spacing]
index: index.json (filter category == principles-ux)
---

# principles-ux

UX principles — build order, failure states, Fitts, Jakob's law, spacing.

## Sean Galt anti-AI-slop stack (brand, components, deploy)
- Source: Sean Galt (seanaiux) — https://facebook.com/reel/1479031246999858/
- Licence: Pattern only; skills not public | Status: filed | Implementation: reference | Verified: 2026-12-24
- How to use: Build order every site/app: brand kit file first, named components second, deploy gate last (performance/SEO/GEO). One owner skill per layer.

## Seed principles (spacing, failure states, premium micro-interactions, age picker, Emil/Phosphor)
- Source: Alpha Library seed entries / Facebook Design and UI saves — https://facebook.com/reel/1324677346454502/
- Licence: Paraphrased principles | Status: filed | Implementation: demo | Verified: 2026-12-24
- How to use: One spacing scale, grouping gaps; design offline/error/empty states; premium motions (bottom-sheet spring, tooltip growth, typing dots, add-to-cart arc, submit morph, button press, pull-to-refresh); Fitts target size; Phosphor Icons. Demo: [demos/index.html#spacing-scale](../demos/index.html#spacing-scale).

## Failure states
- Source: Seed principles — https://facebook.com/reel/1829906794685478/
- Implementation: demo | Verified: 2026-12-24
- How to use: Design offline, error-with-explanation, and first-run empty states — the moments between the happy path win the second visit. Demo: [demos/index.html#failure-states](../demos/index.html#failure-states).

## Age picker principles
- Source: Seed principles — https://facebook.com/reel/1297190012534063/
- Implementation: demo | Verified: 2026-12-24
- How to use: Fitts full-width drag, hierarchy, one accent (Von Restorff), object constancy, snapping, tabular figures, animate only the delta, inertia. Demo: [demos/index.html#age-picker](../demos/index.html#age-picker).

## Reorder without dragging
- Sources: [W3C WAI, WCAG 2.2 SC 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html); [WAI ARIA APG, rearrangeable listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-rearrangeable/).
- Licence: [W3C Document License](https://www.w3.org/WAI/about/using-wai-material/); guidance linked only; original code, no copied example. Verified: 2026-12-31. Maturity: isolated working example; assistive-technology and physical touch tests not claimed.
- How to use: Provide visible click/tap Move up and Move down controls when drag reorders a list. Use the same stable-ID move operation for both paths, keep focus with the moved item, announce its final position, and do not change order on canceled drag or animation completion. Keyboard shortcuts alone are not sufficient pointer alternatives. Essential dragging and unchanged browser-native dragging are scoped exceptions to SC 2.5.7. This example uses native list and button semantics, not a custom listbox. Distinguish active identity from rank; a drag preview never writes the committed order.
- Demo: [Reorder without dragging](../demos/index.html#drag-without-dragging). For each path verify identical final order, focus retention, first/last boundaries and canceled or invalid drops. No GitHub repo source to star, fork or list.
