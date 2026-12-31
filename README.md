# UI/UX Library

Agent-usable library of UI/UX rules, named patterns, transitions, skills and
component sources — each with its **source retained**, **how to use it**, and,
where feasible, a **live implementation** in `demos/index.html` showing agents
exactly how to build it.

Built 24 Dec 2026 from a full verification scan of the owner's sources
(see `SOURCES.md`). Dot's Repo Compass UI/UX slice merged the same day:
70 collection families (10 starred-only) as reference/skill rows —
95 references, 73 skills, 23 entries at that merge; duplicates merged in place. Current counts: see `index.json`. Kept in sync with the UI Element Chooser (canonical
growing home, 22 entries / 16 sources at build; 23 repo entries here because
Charles Liu's 17 polish rules are unpacked as their own entry) and the Alpha
Library Pillar 1 mirror. New finds are added here, to the Chooser and to Alpha
in the same run, deduped by source URL/title.

## Stack order (every build)

1. **Brand kit file first** — colours, type, spacing, voice, do-not list
   (Sean Galt stack; Relay/GetLayers brand-vault pattern).
2. **AITMPL first check** — `creative-design/frontend-design` skill, then
   `frontend-developer` agent (aitmpl.com), before writing front-end code.
3. **One owner per layer** — taste (Impeccable or Charles unslop/polish),
   component motion (transitions.dev or the 20-transition spec), scroll
   motion (GSAP skills), components (named library). Never stack two owners
   on one layer.
4. **Deploy gate last** — performance, SEO/GEO, accessibility checks.

## How agents use this repo

- Start with `index.json` (machine-readable: category, source, licence,
  status, implementation state, demo anchor, how-to-use).
- Read `AGENTS.md` before implementing or adding anything.
- Browse `categories/*.md` by need; open `demos/index.html` for live,
  copyable implementations (search/filter by category, code toggle per card).
- Check `IMPLEMENTATION.md` for what is implemented vs reference vs pending.
- Check `SOURCES.md` for verification dates, watch status and limits.

## Honest scope

Strong on agent-built web UI: anti-slop, motion/micro-interactions,
dashboards, hero/polish, component sources. Not yet complete: WCAG depth,
broader form validation, data-table/chart encoding, UX writing, information
architecture, native mobile, design tokens, performance budgets, i18n,
user research. Skills named here are verified but **not installed**;
trial Impeccable first, only with the owner's approval. Paid source/prompts are
never copied — patterns are paraphrased and reimplemented originally.

## Viewing / GitHub Pages

- Local: open `docs/index.html` (overview + references) or
  `demos/index.html` (79 live examples) — relative paths only, no build step.
- GitHub Pages: Settings → Pages → deploy from branch `main`, folder `/` (root; root index.html redirects to docs/, so demos/ and categories/ links resolve)
  (`.nojekyll` included). The gallery and category files are linked relatively
  and work from Pages or a local checkout alike.
- `references/SITES-AND-REPOS.md`: every site/repo mentioned across the
  videos, investigated with licence and agent guidance.
