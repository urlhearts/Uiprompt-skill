# Changelog

## 0.4.0 — 2026-12-02

- Raised the visual bar with a mandatory art direction: visual thesis, hero money shot, anchor object, three or more compositions, 6–8 exact hex colors, three typography roles, material rules, and an original asset plan.
- Raised every route to 5–7 substantive sections and required a complete `Layout:` and `Motion:` line on every numbered section; static sections must say `Motion: none`.
- Required a single signature motion tied to a real object, plus entrance choreography, scroll behavior, state/route transitions, at least four durations, easing, a performance budget, and reduced-motion fallback.
- Added explicit mobile recomposition, touch targets, text-crop checks, and screenshot acceptance at both 1440×900 and 390×844 for every route.
- Expanded the prompt contract to 14 required sections plus an optional Variables section, and the quality rubric to 14 items / 28 points with a 24/28 delivery threshold.
- Added `references/visual-direction.md` and `references/implementation-exactness.md` for art direction and implementation-level exactness.
- Rewrote all three examples across 1, 3, and 5 routes; raised content and motion density, and expanded the validator suite to 30 tests.

## 0.2.0 — 2026-12-02

- Made English the default language for generated build prompts, while keeping interface copy language a separate, explicit decision.
- Increased content density: 4–7 content objects per prompt, 4–8 fields and 2–3 states per object, relations, and two or three usable samples.
- Raised the page contract to 4–7 substantive sections per route and added a numeric content inventory so implementations cannot collapse into one placeholder item per section.
- Added a dedicated `### Motion & Animation` contract covering signature motion, entrance choreography, scroll behavior, micro-interactions, state transitions, timing, easing, performance budget, reduced motion, and motion proof.
- Expanded the quality rubric from 9 items / 18 points to 10 items / 20 points, with a 16/20 delivery threshold.
- Upgraded the validator to reject thin content models, under-specified routes, missing or vague motion sections, and missing reduced-motion guidance.
- Expanded the test suite to 18 tests and rewrote all three examples as richer English prompts across 1, 3, and 5 routes.

## 0.1.0 — 2026-12-02

- Initial release. Distilled a standalone `prompt-skill` from 303 website template prompt documents.
- Added three validate-clean example prompts (1, 3, and 5 routes).
- Added a 9-step workflow: normalize the brief, choose a route model, pick an experience card, write the content spine, page contract, visual system, states, technical contract, and acceptance.
- Added 18 independently written experience cards covering campaign, product story, catalog, booking, editorial, portfolio, dashboard, directory, docs, learning, game, community, event, local business, nonprofit, media, data story, and experiential brand.
- Added a 12-section prompt contract and a 9-item quality rubric with red lines.
- Added `scripts/validate_prompt.py` for structure, scaffold markers, unresolved placeholders, state coverage, and word-count checks.
- Added a unit test suite covering valid prompts, missing sections, TODO/placeholder failures, reusable-template placeholders, Chinese headings, mixed-script length counting, and CLI exit codes.
- Fixed the validator so a Don'ts section that says "do not leave TODO/TBD/lorem ipsum" is not itself flagged as an unfinished marker.
- Counted CJK characters individually, so substantial Chinese prompts are not misread as a single token.
- Bundled no source prompt text, brands, copy, palettes, images, icons, fonts, code, or complete layouts.
