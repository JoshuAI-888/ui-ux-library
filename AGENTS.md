# AGENTS.md — instructions for coding agents

You are building UI for Joshua. This repo is the shared UI/UX canon. Follow it.

## Before building

1. Read `index.json`; pick entries by category. Read the category file.
2. Stack order: brand kit file → AITMPL first check
   (`creative-design/frontend-design`, then `frontend-developer`) →
   one owner skill per layer → deploy gate.
3. Prefer a named pattern from this library over inventing one. Ask/implement
   by name (e.g. "pill morph", "odometer counter", "bottom-sheet spring") —
   1–2 named motions per component, never decorate everything.
4. Copy implementation approach from `demos/index.html` cards; adapt to the
   project's stack. Demos are original vanilla CSS/JS reimplementations.

## Non-negotiable rules

- **Retain the source** of every rule you apply or add: name + URL + licence.
- **Never copy paid source or paid prompts** (Code & Chill templates,
  GetLayers prompts, MotionSites prompts, Pro component tiers). Paraphrase
  the pattern, build original code.
- **Preview scripts before installing** any skill; skills may run shell.
  Do not install skills, buy, sign up, comment or follow without Joshua's
  explicit approval.
- **Motion**: spring easing, not linear; 200–400ms components, ≤600ms
  entrances; `prefers-reduced-motion` → opacity fades; touch fallback for
  every hover; keyboard focus parity; never remove the focus ring.
- **Data**: gauges/rings always carry a numeric label; never colour alone
  for meaning; tabular figures for numbers that change.
- **Mobile**: input text ≥16px (iOS zoom), no sideways scroll, no
  hover-only menus, `100svh`, test on a real phone width.
- **States**: design empty, error (with explanation) and offline states,
  not just the happy path.
- Verify licence per component before use (mixed MIT/paid libraries;
  Kobra free tier is personal-use only; HorizonX is subscription).

## Adding a new find

Same run, all of: (1) entry in `index.json`, (2) rule in the right
`categories/*.md` with source + how-to-use, (3) live demo card in
`demos/index.html` if implementable (else mark reference/pending in
`IMPLEMENTATION.md` with reason), (4) UI Element Chooser entry,
(5) Alpha Library Pillar 1 mirror. Dedupe by source URL/title first —
update the existing entry instead of adding a copy. Update `SOURCES.md`
verified date and watch status. Paraphrase in your own words.

## Watch cadence

Thursday weekly: Code & Chill + Charles Liu (active). Trial to 14 Jan 2027:
Den Kravchu + janm_ux (keep/drop verdict after 24/31 Dec, 7/14 Jan runs).
Silent unless material. No comment/follow/buy/signup on any watch.
