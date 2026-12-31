# Reference sites and repos

Every site/repo mentioned across the videos and sources, investigated 2026-12-24 (web search + local inventories). One paragraph each: what it is, what it's used for, licence, when agents reach for it. Paraphrased; paid content never copied. Limits noted where a catalogue could not be independently verified.

## 60fps.design
- https://60fps.design · inspiration · Free browse; PRO paid for filters/export/MCP · mentioned by: janm_ux · verified 2026-12-24

Curated recordings of animations from well-made shipped apps (mostly iOS, ~2,200 shots), filterable by the gesture itself — bottom sheet, card stack, pull, morph, confetti. It is a motion-quality benchmark, not a code source: agents should study trigger/start/move/settle timing here before implementing a mobile-feeling interaction, then build original code. A paid PRO MCP can expose breakdowns to agents; do not buy without the owner's approval.

## Design Spells
- https://designspells.com · inspiration · Free to browse · mentioned by: janm_ux · verified 2026-12-24

A feed of single delightful details from real shipped products — one micro-interaction or easter egg at a time, named for the exact gesture, never a whole screen. Agents reach for it when a product needs one memorable detail, then paraphrase the pattern into our catalogue rather than copying the product's execution.

## Mobbin
- https://mobbin.com · inspiration · Freemium; Pro paid · mentioned by: janm_ux · verified 2026-12-24

The largest searchable library of real shipped app and website screens and flows (600k+ screens: onboarding, checkout, empty states, settings). It answers 'how do real products solve this screen?' — agents use it for flow/pattern research before designing, especially onboarding and paywalls. Free tier is limited; no signup/purchase without approval.

## MotionSites
- https://motionsites.ai · prompt library · Freemium; most prompts paid · mentioned by: janm_ux · verified 2026-12-24

Interactive animated website sections paired with the AI prompts behind them; a few prompts free, the rest paywalled. Treat exactly like GetLayers: previews are inspiration for section/motion ideas, paid prompts are never copied or retrieved. Agents note the pattern name and build original.

## Ultramock
- https://ultramock.io · tool · Free watermarked; Pro ~US$20/mo · mentioned by: janm_ux · verified 2026-12-24

Browser WebGL studio turning app/website screenshots into polished animated device mockups (laptop/iPhone, bloom, grain, liquid-glass looks), with an MCP server for AI tools. Agents reach for it for launch/hero/portfolio visuals of a finished build — not for UI design itself. Free exports are watermarked and capped.

## Liquid Glass Design
- https://liquidglassdesign.com · inspiration · Free to browse (as indexed) · mentioned by: janm_ux · verified 2026-12-24

Gallery of UI concepts in Apple's Liquid Glass aesthetic (translucent, refractive surfaces). Useful reference when a build wants glass panels done well; pair with our fluted-glass/scrim demos and keep text contrast legal — glass is where readability usually dies.

## Gridfonts
- https://gridfonts.orielle.studio · tool · Free tool (as indexed) · mentioned by: janm_ux · verified 2026-12-24

Tool for designing custom grid/pixel typefaces by editing letterforms on a grid. Niche: display type for playful/retro brand moments. Agents reach for it only when the brand kit calls for grid type; check export licence before shipping a generated font.

## PixelArtIcons
- https://pixelarticons.com · icons · Free icons shown; check pack licence · mentioned by: janm_ux · verified 2026-12-24

Pixel-style icon package with a distinctive retro grid look. Use when the brand is deliberately pixel/retro; for general product UI prefer Phosphor. Verify the licence of the specific pack before commercial use.

## UI Skills (ibelick/ui-skills)
- https://github.com/ibelick/ui-skills · skill repo / directory · MIT · mentioned by: janm_ux / seed tips / Dot · verified 2026-12-24

Act now (Dot): design-engineering rules and concrete UI guidance for coding agents; exact upstream reconciled with the ui-skills.com directory. Starred and forked, not runtime tested. Map individual rules to brand-kit tokens; AITMPL first, preview scripts, owner approves any install.

## SkillsSH (skills.sh)
- https://skills.sh · skills directory · Mixed; verify per skill · mentioned by: janm_ux · verified 2026-12-24

Large agent-skills directory (frontend-design, prototype, ui-taste etc.) installable via skills CLI. WARNING from 24 Dec Facebook core check: skills.sh rankings were gamed by ~9,100 fake skills dropping a Windows infostealer (LeaderboardCoup; doctor.mjs payload). Never install from rankings; verify publisher/repo, preview every script, owner approves.

## transitions.dev
- https://transitions.dev · skill/library · Free tier; Pro paid · mentioned by: Lindsay.ai / Charles Liu · verified 2026-12-24

43+ crafted UI transitions (modals, dropdowns, menus, toasts) as copyable CSS plus an installable agent skill; implementation source for Charles Liu's 20-transition spec. Our component-motion layer owner candidate. Free tier first; Pro only with approval.

## AITMPL
- https://aitmpl.com · tool/repo · MIT repo (davila7/claude-code-templates) · mentioned by: the owner standing rule 12 Dec · verified 2026-12-24

1,980+ Claude Code components — skills, agents, commands, MCPs — installable via npx claude-code-templates. Standing rule: check creative-design/frontend-design skill, then frontend-developer agent, before any front-end build. Preview every file before install.

## BoardUI
- https://boardui.com · component library · Free MIT tier; Pro from ~US$179 once · mentioned by: Charles Liu index · verified 2026-12-24

React/Tailwind v4 design system for dashboards and agent interfaces (~105 components incl. 19 charts, React Aria, TanStack Table), installable via CLI/skill/MCP. First check after AITMPL for investment/data dashboards. Verify Tailwind v4 fit and licence per component.

## EvilCharts
- https://evilcharts.com · component library · Free, MIT · mentioned by: Charles Liu index · verified 2026-12-24

Animated chart components for shadcn/ui on Recharts/ECharts. Our chart layer candidate for fund/portfolio dashboards — pair with numeric labels and tabular figures; animation must not distort values. Free and MIT, safest of the index.

## beUI
- https://beui.dev · component library · Free MIT library; Pro paid · mentioned by: Charles Liu index · verified 2026-12-24

~243 animated React components plus ~89 React Native, shadcn CLI install, MCP available. Reach for animated components that must also work on mobile. Check Tailwind v4 requirement and Pro licence boundaries.

## Arc UI (uiarc)
- https://uiarc.dev · component library · 122 free MIT; Pro paid · mentioned by: Charles Liu index · verified 2026-12-24

Animated components and full blocks for shadcn/Next.js, agent-installable via MCP/skill, llms.txt docs. Good general animated-component source; free core is MIT, Pro blocks need a licence key.

## Kobra
- https://kobra.systems · component library · 11 free PERSONAL-USE ONLY; Individual ~US$199 once · mentioned by: Charles Liu index · verified 2026-12-24

120+ shadcn/ui components with per-component tuned motion and sound. Licence trap: the free tier is personal-use only, so agents must not ship free Kobra components in client/commercial work. Reference for motion tuning quality only unless purchased.

## Bencho
- https://bencho.dev · component library · 40+ blocks free MIT; Pro ~€79/yr · mentioned by: Charles Liu index · verified 2026-12-24

~196 interactive React blocks you can play with and tune in the browser, plus synthesised UI sounds. Reach for tactile micro-interaction blocks and sound design references; free blocks are MIT, Pro adds sounds/MCP/taste skill.

## Libraries.dev
- https://libraries.dev · effects library · 9 micro-FX free MIT; Pro ~US$9/mo · mentioned by: Charles Liu index · verified 2026-12-24

Border beams, thinking orbs and AI wait-state effects as small npm packages (by transitions.dev's Jakub Antalik). Reach for agent-thinking/waiting states. Note: only the 9 FX packages are MIT; on-device perception models are non-commercial on free tier.

## HorizonX
- https://horizonx.so · kits/shaders · Subscription from ~US$24.99/mo · mentioned by: Charles Liu index · verified 2026-12-24

1,000+ UI kits, templates, shaders and 3D scenes as Figma files or code, MCP with membership. Paid catalogue — inspiration only for us; never copy assets without a subscription the owner approved.

## Phosphor Icons
- https://phosphoricons.com · icons · MIT, free commercial · mentioned by: Seed tips · verified 2026-12-24

1,512 icons in six weights (thin→duotone), React/Vue/HTML/Flutter/SwiftUI packages. Our default icon family: one set covers dense dashboards (light/regular) and bold landing pages (bold/duotone). Keep MIT notice in distributed code.

## Impeccable
- https://github.com/pbakaus/impeccable · skill repo · Free; not installed · mentioned by: Lindsay.ai · verified 2026-12-24

Design-vocabulary/taste skill for coding agents: steer with polish/bolder, review with critique/audit, catch AI slop before shipping. Trial first on a real page vs unskilled output, only with the owner's approval.

## GSAP skills
- https://github.com/greensock/gsap-skills · skill repo · Free official; not installed · mentioned by: Lindsay.ai · verified 2026-12-24

GreenSock's official agent skills for correct GSAP: ScrollTrigger, pinning, parallax, timelines. Our scroll-motion layer owner candidate; safest install of the Lindsay four.

## Make Interfaces Feel Better
- https://github.com/jakubkrehel/make-interfaces-feel-better · skill repo · Free; not installed · mentioned by: Lindsay.ai · verified 2026-12-24

Detail-polish skill: shadows, spacing, hover states and the small decisions that make an interface feel expensive. Detail pass after Impeccable; watch overlap with Charles polish — one owner per layer.

## charles-skills
- https://github.com/LemonFace0309/charles-skills · skill repo · MIT; unslop CC BY 4.0; not installed · mentioned by: Charles Liu · verified 2026-12-24

Charles Liu's public skill pack — the real artefact behind his POLISH reel, no comment-gated DM needed: unslop, design-principles, polish, ux-animation, color-analysis, cinematic-grade. Preview scripts before any install; never install the whole pack blindly.

## Code & Chill store
- https://codeandchill.store · template store · Paid templates/apps; pattern only · mentioned by: Code & Chill watch · verified 2026-12-24

277 templates / 85 components / 32 apps (24 Dec 2026): glass dashboards, KPI cards, gauges, liquid forms, progress buttons. Licence allows unlimited client projects but no resell/share of source. For us: pattern taxonomy and inspiration; build original unless owner approves a purchase.

## GetLayers
- https://getlayers.ai · prompt library · Paid (tiers ~US$139–249); pattern only · mentioned by: Den Kravchu · verified 2026-12-24

Den Kravchu's paid prompt library of cinematic website templates/sections/3D scenes: copy prompt, paste into Claude, get a site; source + MCP only on top tier. We take only the free named-pattern vocabulary; paid prompts/source are never copied or retrieved.

## Emil Kowalski skills (emilkowalski/skills)
- https://github.com/emilkowalski/skills · skill repo · MIT · mentioned by: Seed tips / Dot · verified 2026-12-24

Act now (Dot): design-engineering guidance with motion and visual polish; canonical upstream, starred and forked, not runtime tested. The attentiondotnet wrapper is a near-duplicate — do not import both.

## Saved GitHub forks shortlist
- https://github.com/JoshuAI-888 · collection pointer · Per-repo licence in index · mentioned by: Dot Repo Compass · verified 2026-12-24

Merged 24 Dec 2026 via Dot's UI/UX slice: 70 families as individual index rows (10 starred-only). Leftovers not in the slice: erd-studio, WrenAI, OpenTerminal, MAM-design-kit (own, private).

## Dot Repo Compass UI/UX slice — merged 2026-12-24

70 collection families imported as individual rows in `index.json`
(references/skills), paraphrased from Dot's metadata-only slice; nothing
installed or runtime tested, per-component licence still to verify before
reuse. Duplicates merged in place, not re-added: Impeccable,
Make Interfaces Feel Better, UI Skills (ibelick/ui-skills) and
Emil Kowalski skills (emilkowalski/skills); Charles and AITMPL anchors
reconciled (neither observed in the collection). Priorities: React Bits,
Awesome DESIGN.md and SwiftUI Agent Skill first.

Starred-only (10, no fork observed — fork/star status flagged in index):
DavidHDev/react-bits (act now, NOASSERTION), h3nryprod01/design-taste (MIT),
MengTo/Skills (MIT), VoltAgent/awesome-design-md (act now, MIT),
juliobsz/skills (MIT), twostraws/SwiftUI-Agent-Skill (act now, MIT),
paper-design/shaders (Apache-2.0), dgreenheck/webgpu-claude-skill (unknown
licence), Barty-Bart/motion-graphics (NOASSERTION), CanvyDocs/CanvyDocs
(AGPL-3.0).

Starred and forked (60): animate-css/animate.css, airbnb/lottie-web,
greensock/GSAP (custom terms), motiondivision/ai-kit, kepano/flexoki,
educlopez/smoothui (act now), ui-layouts/uilayouts (act now),
cocopon/tweakpane, microsoft/flint-chart (act now), ibelick/ui-skills
(act now, merged), jakubkrehel/make-interfaces-feel-better (act now,
merged), Leonxlnx/taste-skill, miqdadbadjuber/anti-slop, Nutlope/hallmark,
pbakaus/impeccable (merged), AThevon/genjutsu, ckryptickunal/OpenDesigner,
meta/astryx (act now), plugin87/ux-ui-agent-skills, agmmnn/tauri-ui
(act now), CopilotKit/OpenIntelligentUI, tambo-ai/tambo (archived — do not
adopt), thesysdev/open-intelligent-ui, thesysdev/openui,
microsoft/fluentui-emoji, guillermolg00/morphicons, Jaksenc/icon-design,
abi/screenshot-to-code, bernaferrari/FigmaToCode (GPL-3.0),
ethanplusai/designtaste, MengTo/threeui, DavidHDev/canvas-ui,
prazzon/Flexbox-Labs, Appllama/appllama-skills,
juandinella/microinteractions.dev (act now),
attentiondotnet/emilkowalski_skills (near-duplicate wrapper — upstream
canonical), emilkowalski/skills (act now, merged),
LottieFiles/motion-design-skill (act now), felipemenezes098/swiftui-flx
(AGPL-3.0), dickwu/apple-design-skill (act now), storytold/figcraft,
superdesigndev/superdesign, nateherkai/scroll-craft, megh-bari/pattern-craft,
kuroi17/flimsy, nilbuild/page-mascot, microsoft/data-formulator,
Aryanutkarsh/SeeCode, cathrynlavery/diagram-design, tt-a1i/archify,
virattt/financial-agent-ui, lucasmarkes/hairline, blendi-remade/dioramas,
mrdoob/three.js, pmndrs/react-postprocessing,
algorithm-visualizer/algorithm-visualizer, iart-ai/motion-skills,
Leonxlnx/cinetic, Aaryan1524/Visualize, careerhackeralex/visualize.
Full purpose/licence/activity/overlap/install caution per repo: `index.json`.

## ONS line-chart missing-data guidance
- https://service-manual.ons.gov.uk/data-visualisation/chart-types/line-chart#missing-data · official guidance · Open Government Licence v3.0 except where stated · verified 2026-12-28
Use for scheduled time series where missing observations must interrupt lines, not become zero. See [canonical pattern](../demos/index.html#zero-missing-gap).

## W3C WAI complex images
- https://www.w3.org/WAI/tutorials/images/complex/ · official guidance · [W3C Document License](https://www.w3.org/WAI/about/using-wai-material/) · reference only · verified 2026-12-28
Use for an accessible chart description and separate structured tabular data. See [canonical pattern](../demos/index.html#zero-missing-gap); original code and wording.

## React documentation — fetching data
- https://react.dev/learn/you-might-not-need-an-effect#fetching-data · [CC BY 4.0](https://github.com/reactjs/react.dev/blob/main/LICENSE-DOCS.md) documentation · verified 2026-12-29
Concept reference for guarding asynchronous results. [Original demo](../demos/index.html#current-request-refresh); no React source reused.

## W3C WAI — status messages
- https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html · [W3C Document License](https://www.w3.org/WAI/about/using-wai-material/) · reference only · verified 2026-12-29
Use for accessible status feedback without focus displacement. [Original demo](../demos/index.html#current-request-refresh); not a conformance claim.

## Reanimate (skill reference)
- https://github.com/NiazMorshed2007/reanimate · motion verification · [MIT tool](https://github.com/NiazMorshed2007/reanimate/blob/3f7a55a2986a84ca2173e86ee9127eefe31d046d/LICENSE); reference-specific rights separate · verified 2026-12-30.
See the existing [canonical skill entry](../categories/motion-transitions.md#reanimate) for capture settings, independent geometry checks, maturity and trial restrictions. This cross-link is not a second catalogue row.

## W3C WAI — dragging movements and rearrangeable listbox
- https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html · official WCAG 2.2 guidance · [W3C Document License](https://www.w3.org/WAI/about/using-wai-material/) · verified 2026-12-31.
- https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-rearrangeable/ · illustrative ARIA APG example, not production-ready · same licence, reference only.
Use these when an interface requires drag-to-reorder. Include ordinary click/tap alternatives independent of keyboard shortcuts; preserve item identity and focus. [Original demo](../demos/index.html#drag-without-dragging); no WAI code reproduced.

## GOV.UK Design System and W3C WAI — recoverable form validation
- [GOV.UK Design System — Recover from validation errors](https://design-system.service.gov.uk/patterns/validation/) · [Open Government Licence v3.0; except where otherwise stated; guidance reference only](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) · verified 2027-01-01.
- [GOV.UK Design System — Error summary](https://design-system.service.gov.uk/components/error-summary/) · [Open Government Licence v3.0; except where otherwise stated; guidance reference only](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) · verified 2027-01-01.
- [W3C WAI — Form user notifications](https://www.w3.org/WAI/tutorials/forms/notifications/) · [W3C Document License; guidance reference only](https://www.w3.org/WAI/about/using-wai-material/) · verified 2027-01-01.

[Original form demo](../demos/index.html#recoverable-form-validation): preserve fields and provide linked, actionable errors; no source examples copied.
