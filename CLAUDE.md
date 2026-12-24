# CLAUDE.md — Claude / Claude Code instructions

Read `AGENTS.md` first; it is canonical. This file repeats the rules
Claude must never miss.

## Scan first — never duplicate (the owner, 24 Dec 2026)

Before adding any rule, pattern, transition, skill, site or repo, always
scan existing content: `index.json`, all `categories/*.md`,
`references/SITES-AND-REPOS.md`, `SOURCES.md`, demo names in
`demos/index.html`. Search source URL, title, author, pattern name and
synonyms.

- Exists → update/enrich the existing entry in place. Never a second copy.
- Same pattern, new source → add source to the existing entry.
- New → file in the right existing area, by building use, not author.
- New type fitting no area → create the new area same run:
  `categories/<area>.md` + `index.json` category + demo filter tab +
  `docs/index.html` section + README list. No orphan files, no `misc`.

## Always

- Stack order: brand kit → AITMPL first check → one owner skill per
  layer → deploy gate. Prefer named patterns from this library.
- Retain source name + URL + licence on every rule used or added.
- Never copy paid source/prompts. Preview skill scripts before install;
  no install/buy/signup/comment/follow without the owner's approval.
- Motion: springs, 200–400ms, reduced-motion fades, touch + keyboard
  parity, focus ring kept. Gauges carry numeric labels, never colour
  alone. Design empty/error/offline states.
- New finds sync same run: repo + UI Element Chooser + Alpha Pillar 1.
