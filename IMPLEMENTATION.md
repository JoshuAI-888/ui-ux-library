# Implementation tracker

Verified 2027-01-01. Demo gallery: `demos/index.html` (self-contained, no external deps).

- Entries: 27 (25 filed, 2 inbox)
- Named rules/patterns/resources unpacked: 317
- References: 104 (29 initial + 66 Dot-merged + 9 official guidance); Skills: 73 (57 + 17 Dot-merged − 1 duplicate Emil row)
- Entries with live demo: 13; reference-only: 13; pending: 1

## Implemented (live demo)

- Recoverable form validation — `demos/index.html#recoverable-form-validation` (1 Jan 2027): synthetic form with explicit submit, retained draft and linked error summary. Distinct from error-shake and generic failure states; no duplicate. Three official guidance references; no repo to fork/star/list. No client data collection or network/persistence. Chromium 390px/1440px reduced-motion DOM checks: no pre-submit errors, two/one/zero error flow, consistent links and description IDs, focus outline, retained valid and invalid inputs, local success and repeat-failure preservation, integer boundary/decimal rejection, native keyboard submit, mobile filter and 44px controls, 16px inputs, no horizontal scroll or JS exceptions. This local fixture needs no network loading/offline state; no real mobile, screen-reader or backend tests.

- Reorder without dragging — `demos/index.html#drag-without-dragging` (31 Dec): original accessibility rule and synthetic ordered-list card, 78 live cards. W3C WAI SC 2.5.7 and APG guidance linked; no repo to fork/star/list. No overlap with generic swipe alternatives or existing explicit reorder-commit note. Isolated Chromium 390px/1440px reduced-motion DOM tests: native-button click and keyboard Enter, identical result with simulated drop, first/last boundary guard, focus retention, status position, canceled and unrelated drops ignored, 44px controls, no horizontal scroll or JavaScript exceptions. No physical touch, real pointer drag, assistive-technology or production conformance test. No animation, network or external dependency required. Source-only guidance; demo code written independently.

- Current-request data and refresh states — `demos/index.html#current-request-refresh` (29 Dec): original synthetic request-race demo. Distinct from pull-to-refresh motion, skeleton animation and zero/missing data. React documentation and W3C WAI guidance; no repo source to star/fork/list. 77 live cards. Chromium 390px/1440px reduced-motion DOM checks passed: cross-scope skeleton, retained same-scope snapshot, out-of-order success and failure rejection, current failure/retry, confirmed empty, offline invalidation/recovery, visible keyboard focus, 16px select, 44px buttons, no horizontal overflow or JS errors. Scoped status role and busy attribute checked; no real network or assistive-technology test. No chart/gauge, signed values or motion required for this card..

- Zero, missing, and gap — `demos/index.html#zero-missing-gap` (28 Dec): one original time-series card, two official sources, separate table and selection-scoped coverage. Not a duplicate of the Flint bar-chart entry; no repo to star/fork/list. 76 live cards. Chromium 390px/1440px reduced-motion DOM check: 4%/3-of-4, 2%/2-of-2, March unavailable, one Jan–Feb segment, measured-zero mark and isolated April mark; table row count, visible keyboard focus, 16px selection input, no horizontal overflow and no JS errors. No network loading/error/offline state needed for this local fixture; no screen-reader or portfolio-return validation.

- Act-now Dot priorities (24 Dec, 18 new cards, 57→75 demos): React Bits spotlight/magnetic/scramble/gradient-text/border-beam/dock (`#spotlight-card`…), Awesome DESIGN.md token specimen (`#design-token-specimen`), SwiftUI glass material/swipe actions/toggle+stepper/Dynamic Island, SmoothUI accordion, UI Layouts bento, Flint spec chart, microinteractions copy morph, Motion easing compare, Apple 44pt targets, Tauri window chrome. Original reimplementations; React Bits licence NOASSERTION — inspect per component.

- Charles Liu 17 polish rules — `demos/index.html#polish-rules`
- Charles Liu polish rules Dec 2026 (type scale, text-wrap, middle truncation, proximity) — `demos/index.html#type-scale`
- Charles Liu hero/polish Dec 2026 (fluted glass, scrim, font aesthetics, poster treatments, footer reward, Jakob's law) — `demos/index.html#fluted-glass`
- Charles Liu / Jakub Antalik 20-transition agent build spec — `demos/index.html#tilt`
- Code & Chill catalogue (277 templates / 85 components / 32 apps, 24 Dec 2026) — `demos/index.html#kpi-glass`
- Code & Chill Lucent frosted-glass CRM dashboard — `demos/index.html#kpi-glass`
- Den Kravchu 66 named patterns + 6-item mobile checklist — `demos/index.html#arrow-relay`
- Seed principles (spacing, failure states, premium micro-interactions, age picker, Emil/Phosphor) — `demos/index.html#spacing-scale`
- Facebook save: Relay site, GetLayers prompt + Obsidian brand vault — `demos/index.html#motif-thread`

## Reference-only (skill/tool/channel — use via source, not reimplemented)

- Charles Liu charles-skills (unslop, design principles, polish, ux-animation, color-analysis) — https://github.com/LemonFace0309/charles-skills
- Charles Liu cinematic-grade photo skill — https://github.com/LemonFace0309/charles-skills
- Charles Liu component-library index (BoardUI, EvilCharts, beUI, Arc UI, Kobra, Bencho, Libraries.dev, HorizonX) — https://www.instagram.com/reel/DhI2acER___/
- Code & Chill Courio parcel app, brand-settings-as-code — https://codeandchill.store/apps/courio
- janm_ux 43 resources, motion sites and Claude skills — https://facebook.com/reel/30846459618277079/
- Impeccable design-vocabulary skill — https://github.com/pbakaus/impeccable
- transitions.dev 43+ crafted transitions skill — https://github.com/Jakubantalik/transitions.dev
- GSAP skills (official GreenSock) — https://github.com/greensock/gsap-skills
- Make Interfaces Feel Better detail-polish skill — https://github.com/jakubkrehel/make-interfaces-feel-better
- Sean Galt anti-AI-slop stack (brand, components, deploy) — https://facebook.com/reel/1479031246999858/
- AITMPL Claude Code Templates, front-end first check — https://aitmpl.com
- Channel: Lindsay.ai, no watch (relay, not originator) — https://facebook.com/reel/1480388100921444/

## Pending

- Reanimate (30 Dec): enriched existing `skill-reanimate` rather than adding a new row or demo; source now pinned, MIT tool licence and collection status verified, social attribution still unconfirmed. [Motion & transitions](categories/motion-transitions.md#reanimate) records capture parity, per-property checks and independent mid-frame geometry/occlusion gates. This tooling reference needs an authorized original fixture and dependency review for runtime testing; no install, script execution or copied assets. Existing 77 demos, 99 references and 73 skills unchanged. Chooser/Alpha mirror via named handoff.

- Facebook AI-slop reel: author/content unverified, inspect before filing.
- Saved GitHub forks leftovers not in Dot slice: erd-studio, WrenAI, OpenTerminal, MAM-design-kit (own, private) — still unvetted.
- Den patterns beyond demo subset (loading screens, 3D/globe/helix effects, CTA/footer variants): named in catalogue, demo subset only.
- janm_ux 43 resources: reference links, not reimplemented.
- Skills (Impeccable, transitions.dev, GSAP, Make Interfaces, charles-skills): verified, NOT installed; trial Impeccable first after owner approval.
- Gaps remaining: WCAG accessibility depth, broader form validation, data-table/chart encoding, UX writing, IA, design tokens, performance budgets, i18n, research/testing. Native mobile partially filled 24 Dec by Dot references; SwiftUI/Apple patterns now have HTML-approximation demos (glass material, swipe actions, toggle/stepper, Dynamic Island, 44pt targets).
- Unfiled Facebook saves (~2,285): UX/UI items may sit there; newest-100 triage would surface them.

## Sync rule
Every new find: add entry to index.json + category file + demo if implementable + Chooser + Alpha mirror, same run, deduped by source URL/title. Update this tracker and SOURCES.md verified date.
- Dot Repo Compass: DONE 24 Dec 2026. Export received (70 UI/UX families + Charles/AITMPL anchors, 10 starred-only) and merged: 66 new reference rows, 17 new skill rows, duplicates merged in place (Impeccable, Make Interfaces Feel Better, UI Skills, Emil; anchors Charles/AITMPL reconciled, neither in collection), 1 duplicate Emil skill row removed. No new area created — all fit existing categories. Priorities: React Bits, Awesome DESIGN.md, SwiftUI Agent Skill (all starred-only). Tambo archived/do-not-adopt. Metadata only: nothing installed, starred, forked or runtime tested; per-component licence check before reuse. Chooser + Alpha mirror sync still to do in the same-run rule.
