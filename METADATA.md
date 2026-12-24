# Metadata audit & routing (24 Dec 2026)

## Audit — gaps found
- References (95) and skills (73) had **no id, no category, no tags, no
  use_when**; references had no status; 3 skills had no URL
  (Alyn Dev skills collection, Motion Dev presets, Stewdio).
- Entries (23) had id/category/licence but no tags/use_when/area_file.
- Demos (75 cards) existed only as HTML: no machine index, no backlinks
  from index items beyond 19 demo_anchor values; demo filter taxonomy
  (motion/micro/principles/hero/dashboard) was undocumented and did not
  match the 13 category files.
- Category files had no frontmatter; no areas[] in index.json; no
  llms.txt; AGENTS.md had no routing table.
- Reference `type` had ~45 free-text values, skill `layer` ~32 — kept as
  descriptive fields, but routing now uses the single 13-area taxonomy.
- No broken demo anchors or internal links found.

## Fixes applied
- Every entry/reference/skill: stable unique `id`, `category` (13-area
  taxonomy = `categories/<id>.md`), `tags` incl. synonyms
  (gauge=ring/dial, sheet=bottom-sheet/drawer, tabs=pill-morph,
  tokens=design-md/brand-kit…), `use_when`, source + licence,
  `area_file`. Skills keep layer + install_route + status; the 3
  URL-less skills now carry `url: null` + `url_status` (verify first).
- `demos[]` added to index.json (75): id = card id, title, demo_filter,
  category, anchor, source, how_to_use, tags, and backlinks
  entry_ids/reference_ids/skill_ids (both directions resolve).
- `areas[]` (13) with file, demo_filter, use_when, related_areas and
  per-area counts; `taxonomy` + `routing` blocks; counts reconciled.
- Frontmatter on all 13 category files (area/title/use_when/
  demo_filter/related_areas/index pointer).
- `llms.txt` agent map; routing table in AGENTS.md
  (task -> area file -> demo filter -> owner layer).
- `scripts/validate.py` (stdlib): JSON, unique ids, taxonomy, tags/
  use_when/licence, skill layer/install/status, demo card <-> index
  both ways, backlinks, area counts/frontmatter, internal links/
  anchors, counts, no standalone owner name. **Passes clean.**

## Routing tests (query -> resolves to)
Scored over tags/use_when/title; top area must match intent.
1. dashboard gauge -> dashboards-data; entries code-chill-catalogue/
   lucent, demo #kpi-glass. PASS
2. landing hero motion -> hero-landing; entry charles-hero-polish,
   demos #scrim/#gradient-text. PASS
3. form errors -> forms-inputs area; demo #failure-states +
   seed-principles entry (tagged form/error-state after first run was
   ambiguous). PASS after fix
4. chart -> dashboards-data; ref-flint-chart, demo #flint-chart. PASS
5. mobile sheet -> demo #bottom-sheet + charles-20-transitions
   (tagged mobile/sheet/drawer after first run was ambiguous);
   area navigation/micro-interactions. PASS after fix
6. anti-slop review -> polish-anti-slop; skill-design-taste,
   ref-impeccable, make-interfaces-feel-better. PASS
7. component library choice -> components-libraries; ref-react-bits,
   ref-smoothui, ref-kobra (licence cautions in entries). PASS
8. DESIGN.md tokens -> ref-awesome-design-md, demo
   #design-token-specimen. PASS

## Known limits
- Category assignment for Dot-merged references/skills is keyword-based
  from Dot's notes; spot-check on next touch. Forms/navigation/
  typography/layout areas have few/no demos (tracked in
  IMPLEMENTATION.md) — routing resolves, implementation is thin there.
