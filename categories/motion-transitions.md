---
area: motion-transitions
title: Motion & transitions
use_when: named transitions, scroll motion, easing, springs
demo_filter: motion
demo_gallery: demos/index.html
related_areas: [micro-interactions]
index: index.json (filter category == motion-transitions)
---

# motion-transitions

Motion and transitions — springs, 200-400ms components, 600ms entrances max, reduced-motion opacity fades, touch and keyboard parity, one motion owner per layer.

## Charles Liu / Jakub Antalik 20-transition agent build spec
- Source: Charles Liu, inspired by Jakub Antalik — https://facebook.com/reel/1727141392310244/
- Licence: Own-words spec; implement original/transitions.dev | Status: filed | Implementation: demo | Verified: 2026-12-24
- How to use: 20 named transitions (tilt, number pop-in, text swap, confetti, gooey plus, icon swap, success check, avatar hover, card stack, error shake, input clear, skeleton, text reveal, shimmer, dropdown morph, toast, like, learn-more, checkbox). Global: spring not linear, 200-400ms, reduced-motion fades, touch+keyboard parity, one motion owner per layer. Demo: [demos/index.html#tilt](../demos/index.html#tilt).

## transitions.dev 43+ crafted transitions skill
- Source: Jakub Antalik (via Lindsay.ai) — https://github.com/Jakubantalik/transitions.dev
- Licence: Free; not installed | Status: filed | Implementation: reference | Verified: 2026-12-24
- How to use: Component-motion layer owner if installed; implementation source for 20-transition spec.

## GSAP skills (official GreenSock)
- Source: GreenSock (via Lindsay.ai) — https://github.com/greensock/gsap-skills
- Licence: Free official; not installed | Status: filed | Implementation: reference | Verified: 2026-12-24
- How to use: Scroll-motion layer: ScrollTrigger, pinning, parallax, timelines. Safest install of Lindsay four.

## Dot Repo Compass motion sources (merged 2026-12-24)
Reference rows in `index.json`: animate.css, lottie-web, GSAP runtime
(custom terms — distinct from GSAP skills), Motion AI Kit,
microinteractions.dev (act now; reorder commits explicitly, never on blur),
Emil Kowalski skills (act now, canonical), Motion Design Skill (act now),
Scroll Craft, Morphicons, Paper Shaders (starred-only, hero/decorative).
Library timing/reduced-motion rules prevail over every source.

## Reanimate
- Source: NiazMorshed2007/reanimate — https://github.com/NiazMorshed2007/reanimate; [pinned skill workflow](https://github.com/NiazMorshed2007/reanimate/blob/3f7a55a2986a84ca2173e86ee9127eefe31d046d/skills/reanimate/SKILL.md); prior janm_ux / UI Skills lead (https://ui-skills.com), identity of that social recommendation unconfirmed.
- Licence: [MIT tool](https://github.com/NiazMorshed2007/reanimate/blob/3f7a55a2986a84ca2173e86ee9127eefe31d046d/LICENSE); source-reviewed, not production validated | Status: reference / trial pending | Verified: 2026-12-30. Collection: star, fork and appropriate design-list membership verified.
- What/when: For a motion reference the owner has rights to use, or a synthetic test target, fix viewport, region, trigger, duration and frame rate on both captures. Specify each element/property's timing, travel, order, stagger and easing. Capture filmstrips of the original implementation and revision; compare the tracks and inspect the difference frames. Keep one motion owner, reduced-motion and accessible input paths.
- Independent geometry gate: matching timing and bounding boxes does not establish matching mid-frame geometry. Compare key landmarks or surface corners and foreground occlusion separately. Choose tolerances before testing; compare each property rather than trusting an average. The upstream 80 ms timing and 2% mean pixel mismatch are suggested gates for different fidelity levels, not locally measured results. Correct the smallest verified discrepancy; stop after a bounded number of rounds (upstream suggests five) and report residual failures.
- Maturity and boundaries: upstream documents Bun 1.1+, macOS/Linux; Windows untested; its supported agent format is broader than its actual testing (Claude Code only). First run fetches roughly 250 MB of browser/video tooling. No installation or script execution. For scroll or GPU effects, require matching conditions and inspect residual differences. No copying third-party assets, shaders, proprietary code or paid prompts; MIT covers the tool, not arbitrary reference content. Use source-reviewed workflow alongside the existing design/motion guidance, rather than replacing transitions.dev or Emil's rules.
- Demo: reference/pending; this is a capture-and-comparison tool, not a new standalone UI motion pattern. No demo added; an authorized original fixture and pinned dependency review are required before a runtime trial. Canonical ID: `skill-reanimate`.
