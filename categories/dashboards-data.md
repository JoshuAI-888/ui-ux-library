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
