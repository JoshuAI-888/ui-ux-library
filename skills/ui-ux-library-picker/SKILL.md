---
name: ui-ux-library-picker
description: Pick UI/UX rules, named patterns, transitions and component sources from the owner's UI/UX library repo before building any front end. Use for dashboards, landing pages, forms, navigation, motion and polish passes.
---

# UI/UX Library Picker

Not installed by default — owner approves installation. Until then, agents
read the repo directly.

## Workflow

1. Open `index.json` in the ui-ux-library repo; filter by category/kind.
2. Apply stack order: brand kit → AITMPL first check → one owner per layer
   (taste / component motion / scroll motion / components) → deploy gate.
3. For each screen, choose: layout/spacing rule, typography rule, 1–2 named
   motions (demo anchor in index.json), failure/empty/error states.
4. Implement from the demo card's approach in `demos/index.html`; adapt,
   don't paste paid source (there is none here — demos are original).
5. Cite source name + URL in code comments/PR description for each rule used.
6. New find while working? Scan existing content first (index.json,
   categories, references, demo names; URL/title/author/synonyms) and
   never duplicate: update the existing entry, or file in the right
   area, or create a new area (category file + index category + demo
   filter tab + docs section) if it's a genuinely new type. Then follow
   AGENTS.md "Adding a new find" — retain source, demo if feasible,
   sync Chooser + Alpha same run.

## Guardrails

- Springs, 200–400ms, reduced-motion fades, touch + keyboard parity.
- Numeric labels on gauges; never colour alone; tabular figures.
- Preview any skill's scripts before install; no installs/buys/signups
  without the owner's approval.
