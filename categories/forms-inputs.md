---
area: forms-inputs
title: Forms & inputs
use_when: forms, validation, error/empty states, pickers
demo_filter: micro
demo_gallery: demos/index.html
related_areas: [principles-ux, micro-interactions]
index: index.json (filter category == forms-inputs)
---

# forms-inputs

Forms and inputs — glass/liquid fields, OTP, payment, validation states. Includes submit-time error recovery; broader validation research remains incomplete.

## Mobile input rules
- Source: Den Kravchu mobile checklist — https://facebook.com/reel/2048741732485777/
- Implementation: demo | Verified: 2026-12-24
- How to use: Input text >=16px or iOS zooms on tap; no hover-only menus; error shake always paired with text. Demo: [demos/index.html#mobile-checklist](../demos/index.html#mobile-checklist).

## Recoverable form validation
- Sources: [GOV.UK Design System — Recover from validation errors](https://design-system.service.gov.uk/patterns/validation/), [Error summary](https://design-system.service.gov.uk/components/error-summary/), and [W3C WAI — form user notifications](https://www.w3.org/WAI/tutorials/forms/notifications/).
- Licence: GOV.UK guidance [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) (exceptions apply); WAI [W3C Document License](https://www.w3.org/WAI/about/using-wai-material/). Linked guidance, independently authored example. Verified: 2027-01-01.
- How to use: Treat validation as a recovery path, not an animation. Let people finish entering values; on attempted submit retain both valid and invalid answers, show a concise overview of problems, move focus to it, and link each problem to its input. Repeat actionable text beside the field; mark the invalid field and associate the message with it. If the input is amended, recheck on the next submit (avoid intrusive per-keystroke errors). Announce actual success, not merely a button press.
- Real submissions: rerun constraints on the server or authoritative service; do not let a successful client check imply persistence. Handle denied permissions, outages and conflicts separately from field mistakes. Preserve non-sensitive draft values where appropriate; do not echo passwords or other secrets.
- Demo: [Recoverable form validation](../demos/index.html#recoverable-form-validation). Local synthetic settings only; no backend, persistence, network requests or user data collection. Focus, linked errors, retained inputs, corrected submission and repeat failure are testable. No claim of assistive-technology or production conformance. No GitHub repo source to fork/star/list.
