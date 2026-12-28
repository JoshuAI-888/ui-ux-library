---
area: dashboards-data
title: Dashboards & data
use_when: KPI cards, gauges, charts, tables, Cmd-K, data screens
demo_filter: dashboard
demo_gallery: demos/index.html
related_areas: [principles-ux, components-libraries]
index: index.json (filter category == dashboards-data)
---

# dashboards-data

Dashboards and data — KPI cards, gauges with numeric labels (never colour alone), drag boards, Cmd-K.

## Code & Chill catalogue (277 templates / 85 components / 32 apps, 24 Dec 2026)
- Source: Code & Chill (Hasibul Hasan) — https://codeandchill.store
- Licence: Mostly paid; no resell/share source | Status: filed | Implementation: demo | Verified: 2026-12-24
- How to use: Pattern reference: glass KPI cards, animated counters, drag boards, gauges/rings with numeric labels, liquid/glass forms, progress-to-success buttons. Build original unless purchase approved. Demo: [demos/index.html#kpi-glass](../demos/index.html#kpi-glass).

## Code & Chill Lucent frosted-glass CRM dashboard
- Source: Code & Chill — https://codeandchill.store/templates/lucent
- Licence: Paid US$91; pattern only | Status: filed | Implementation: demo | Verified: 2026-12-24
- How to use: KPI overview + drag pipeline + quota ring + Cmd-K + live appearance panel for deal/fund/research screens. Demo: [demos/index.html#kpi-glass](../demos/index.html#kpi-glass).

## Dot Repo Compass data sources (merged 2026-12-24)
Reference rows in `index.json`: Flint Chart (act now, MIT, agent-readable
chart representation; units/source/axis/missing-data checks still apply),
Data Formulator (exploration UI patterns), Financial Agent UI (unknown
licence, interface examples only), Tweakpane (parameter panels),
Diagram Design / Archify / SeeCode (diagrams; animation never source of
truth).

## Dashboard build checklist (A/B test 24 Dec 2026)
- Source: library A/B test vs unaided builds — AGENTS.md "Build preflight checklist"
- How to use: Mandatory preflight for any dashboard/KPI/chart/table build:
  390px tab-track fit, svh, 16px inputs, empty/error/offline+skeleton,
  skip link, table scope, chart keyboard values + data table, single-accent
  gauge with numeric+word, sign+arrow never colour alone, bars over donut
  for comparison, measured contrast, sums reconcile. Verify rendered at
  390px and desktop before finishing; report pass/fail per item.

## Zero, missing, and gap (verified 2026-12-28)
- Sources: [ONS line-chart guidance](https://service-manual.ons.gov.uk/data-visualisation/chart-types/line-chart#missing-data) — Open Government Licence v3.0, except where stated; [W3C WAI complex images](https://www.w3.org/WAI/tutorials/images/complex/) — [W3C Document License](https://www.w3.org/WAI/about/using-wai-material/); use as reference only. Original synthetic data and implementation, no copied source examples.
- How to use: Show measured zero as an actual mark; leave a break at unavailable scheduled observations. Summaries and accessible table use the same filtered data. Label the observed simple mean and coverage; no observations means unavailable, not zero. In a time series of scheduled periods, a missing observation is unknown, not measured zero. Draw only consecutive observed segments. If a product explicitly models an estimate, label it as such. Use a short chart description and a separately captioned table with scoped headers.
- Example: Jan 4%, Feb measured 0%, Mar unavailable, Apr 8%. The observed-period arithmetic mean is 4% across 3 of 4 periods; the full-period mean is unavailable. Filter to Mar: no observations, no fabricated mean or mark. Keep this illustrative statistic separate from compounded or portfolio return calculations.
- Implementation: [interactive demo](../demos/index.html#zero-missing-gap). Original, dependency-free, no external data, no repository star/fork/List needed for guidance websites. Assistive-technology conformance requires additional testing.

## Current-request data and refresh states
- Sources: [React documentation: fetching data](https://react.dev/learn/you-might-not-need-an-effect#fetching-data) ([CC BY 4.0 documentation licence](https://github.com/reactjs/react.dev/blob/main/LICENSE-DOCS.md)); [W3C WAI status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) ([W3C Document License](https://www.w3.org/WAI/about/using-wai-material/), reference only). Original independent vanilla implementation. Verified 2026-12-29.
- How to use: Bind results to the selected scope and latest request identity; discard superseded responses, including failures. On same-scope refresh distinguish retained snapshot from new data; on scope change hide unrelated data. Label empty, failure and offline states; offer retry and announce status without stealing focus.
- Acceptance: a slow response for A cannot replace a later B response, nor can its error replace B. A same-scope refresh can show the retained value with its original snapshot label, never as new data. Changing scope hides unrelated values immediately; failure, offline, and confirmed zero records are different states. Retry issues a new request. A persistent status region announces meaningful changes without transferring focus.
- Demo: [Current-request data and refresh states](../demos/index.html#current-request-refresh). Synthetic records and snapshot identifiers; no API, real connectivity check or production data. No framework dependency or repo to fork/star/list (guidance pages only).
