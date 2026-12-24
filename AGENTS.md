# AGENTS.md — instructions for coding agents

You are building UI. This repo is the shared UI/UX canon. Follow it.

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


## Routing table (task -> area -> demo filter -> owner layer)

| Task | Area file | Demo filter | Owner skill layer |
|---|---|---|---|
| dashboard/KPI/chart | `categories/dashboards-data.md` | dashboard | dashboard |
| landing/hero | `categories/hero-landing.md` | hero | hero |
| transitions/scroll motion | `categories/motion-transitions.md` | motion | component-motion / scroll-motion |
| buttons/feedback | `categories/micro-interactions.md` | micro | component-motion |
| forms/errors/pickers | `categories/forms-inputs.md` | micro | components |
| tabs/menus/sheets | `categories/navigation.md` | micro | components |
| layout/spacing/grid | `categories/layout-spacing.md` | principles | taste |
| type/fonts | `categories/typography.md` | principles | taste |
| anti-slop review/polish | `categories/polish-anti-slop.md` | principles | taste |
| states/a11y/touch | `categories/principles-ux.md` | principles | taste |
| choose component library | `categories/components-libraries.md` | micro | components |
| find/install a skill | `categories/skills-tools.md` | principles | directory (preview first) |
| source provenance/watch | `categories/channels-sources.md` | principles | — |

Machine routing: `llms.txt` (map), `index.json` areas[]/tags/use_when, `METADATA.md` (audit + query tests). Run `python3 scripts/validate.py` after edits; it must pass.

## Non-negotiable rules

- **Retain the source** of every rule you apply or add: name + URL + licence.
- **Never name the owner** in this public repo: say "the owner", never a
  personal name, in titles, rules, approvals or commit messages.
- **Never copy paid source or paid prompts** (Code & Chill templates,
  GetLayers prompts, MotionSites prompts, Pro component tiers). Paraphrase
  the pattern, build original code.
- **Preview scripts before installing** any skill; skills may run shell.
  Do not install skills, buy, sign up, comment or follow without the owner's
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

## Scan first — never duplicate (the owner, 24 Dec 2026)

Before adding ANYTHING, always scan existing content first:
`index.json` (entries, references, skills), every `categories/*.md`,
`references/SITES-AND-REPOS.md`, `SOURCES.md`, and demo card names in
`demos/index.html`. Search by source URL, title, author, pattern name and
synonyms (e.g. "pill morph" = sliding-pill tabs).

- **Already exists** → do not duplicate. Update/enrich the existing entry
  in place: new detail, better demo, fresh verified date, extra source.
  Note the merge in `IMPLEMENTATION.md`.
- **Same pattern, new source** → add the source to the existing entry;
  one canonical entry per pattern/rule/skill/site.
- **Genuinely new** → file it in the right existing area (category file +
  demo filter category). Pick the area by what the agent is building when
  they need it, not by who posted it.
- **New type that fits no existing area** → create a new area: new
  `categories/<area>.md`, new category value in `index.json`, new filter
  tab in `demos/index.html`, new section/link in `docs/index.html` and
  README category list — same run, so the area is browsable everywhere,
  never an orphan file. Name areas in plain building terms
  (e.g. `forms-inputs`, not `misc` or an author's name).

## Adding a new find

After the scan above, same run, all of: (1) entry in `index.json`,
(2) rule in the right `categories/*.md` (or new area per above) with
source + how-to-use, (3) live demo card in `demos/index.html` if
implementable (else mark reference/pending in `IMPLEMENTATION.md` with
reason), (4) UI Element Chooser entry, (5) Alpha Library Pillar 1
mirror. Update `SOURCES.md` verified date and watch status. Paraphrase
in your own words, retain source name + URL + licence always.

## Watch cadence

Thursday weekly: Code & Chill + Charles Liu (active). Trial to 14 Jan 2027:
Den Kravchu + janm_ux (keep/drop verdict after 24/31 Dec, 7/14 Jan runs).
Silent unless material. No comment/follow/buy/signup on any watch.

## Build preflight checklist (mandatory, from A/B test 24 Dec 2026)

Before writing code, list which of these apply; before finishing, verify
each in the rendered page (390px + desktop screenshot or DOM check) and
state pass/fail in your notes. Agents using this library missed these
even when the rule existed — checking is part of the build, not optional.

- [ ] Period/tab controls fit 390px: pill-morph track must not clip or
      overlap labels ("All" test); allow shrink/wrap, test longest label.
- [ ] `100svh` used; no horizontal scroll at 390px (measure scrollWidth).
- [ ] Every input font-size >= 16px.
- [ ] States: empty, error-with-explanation + retry, AND offline notice;
      retry shows skeleton loader, not a frozen panel.
- [ ] Skip link; table `scope`/caption; chart has data-table or
      keyboard-readable values (arrows/Home/End), tooltip on tap+focus,
      not hover-only.
- [ ] Gauge: numeric value + word band; avoid rainbow colour bands
      (colour-alone + slop signal) — single accent arc on neutral track.
- [ ] Signed values carry sign + arrow/word, never colour alone;
      tabular figures; allocation bars preferred over donut when values
      must be compared (donut only for share-of-whole glance, labelled).
- [ ] Contrast: muted text on dark >= 4.5:1 — measure, do not eyeball.
- [ ] Motion: springs 200-400ms, reduced-motion = opacity only;
      1-2 named motions per component, cite pattern + source in notes.
- [ ] KPI sparklines labelled or clearly decorative (aria-hidden);
      weights/contributions sum to the stated total.

## Full-coverage element inventory (mandatory, test2 24 Dec 2026)

Long briefs cause silent element drops (both agents missed named
elements that existed as demos). Before coding, extract EVERY element
the brief names into an inventory table in your notes: element ->
demo id/area -> implemented? After coding, grep your own file for each
element name and mark pass/fail; a named element absent = build not
done. Do not substitute an unnamed equivalent for a named pattern.

Frequently dropped — implement explicitly when briefed, from demos:
spotlight-card (pointer-tracked radial highlight, touch = static glow),
magnetic-button (translate toward pointer <=6px, reset on leave,
disabled under reduced-motion/touch), skeleton (shimmer blocks matching
final layout, aria-busy), tooltip-grow (focus+tap, not hover-only),
marquee, bento-grid, dock-magnify, swipe-actions (+ non-gesture path),
ios-toggle-stepper, breadcrumb, confetti (reduced-motion: no burst),
typing-dots, avatar stack (negative margin, text never overlaps faces),
text-scramble (final text in DOM/aria-label, no glyph overlap, settles
<1.2s), chart keyboard values (focusable points or data table).
