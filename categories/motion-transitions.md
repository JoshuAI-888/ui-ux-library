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
