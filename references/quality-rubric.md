# Quality Rubric

Score the prompt before delivery. Fourteen items, 0–2 each. Deliver at **24/28 or above**. A red-line failure means no delivery regardless of score.

## 1. Single job (2)

- 2: One sentence states the primary job; every route and section serves it.
- 1: Job is clear, but one route or section wanders.
- 0: Reads like several sites stitched together.

## 2. Art direction (2)

- 2: Visual thesis, hero money shot, anchor object, three compositions, 6+ hex, three type roles, material rules, asset plan.
- 1: Direction exists, but one visual pillar is missing.
- 0: Only mood words such as modern, premium, immersive.

## 3. Hero and continuity (2)

- 2: A real object fills a significant part of the first viewport, type interacts with it, and the object returns in later sections.
- 1: Hero has an object, but later sections return to generic containers.
- 0: Hero is only a headline, paragraph, and buttons.

## 4. Content thickness (2)

- 2: 4–7 objects; fields, states, relations, and 2+ real samples; numeric inventory; each section cites an object.
- 1: Counts are present, but samples or states are thin.
- 0: Only component names or abstract benefits.

## 5. Section-level exactness (2)

- 2: Every numbered section has a detailed `Layout:` and `Motion:`; hero layout is 60+ words; mobile recomposition is explicit.
- 1: Most sections have both lines, but several are generic.
- 0: Missing Layout or Motion lines, or only “asymmetric split / fade up”.

## 6. Route and page contract (2)

- 2: Every route has a distinct job, 5–7 substantive sections, actions, proofs, and content references.
- 1: Routes exist but overlap or have thin sections.
- 0: Only a page list.

## 7. Visual system (2)

- 2: Palette, type, grid, sizes, radii, borders, shadows, texture, ratios, breakpoints, and structural break are implementation-ready.
- 1: Direction is clear but tokens are insufficient.
- 0: Atmosphere only.

## 8. Motion system (2)

- 2: One signature motion, entrance, scroll, micro-interactions, state/route transition, four durations, easing, budget, reduced-motion, recording proof.
- 1: Strong signature, but missing timing, budget, or fallback.
- 0: “Smooth and beautiful” or uniform fades.

## 9. Interaction and states (2)

- 2: Trigger, visible result, recovery; keyboard and focus; exact empty/error/success copy.
- 1: Main states covered, but recovery or keyboard is missing.
- 0: Hover only, or every state is a toast.

## 10. Responsive and accessibility (2)

- 2: Mobile reorders priority and changes layout mode; fixed elements, touch targets, focus, semantics, contrast, reduced-motion all specified.
- 1: Mobile is covered but mostly desktop shrinking.
- 0: “Responsive” only.

## 11. Implementation map (2)

- 2: Exact versions, licenses, setup, entry, routes, components, content, state, utilities, styles, assets, build output.
- 1: Stack is clear but files or motion implementation are vague.
- 0: Implementer must invent architecture.

## 12. Asset plan (2)

- 2: Every asset has path, source/generation, dimensions or ratio, crop, lighting, alt, license, placement.
- 1: Source is clear, but ratio/crop/license/alt are partly missing.
- 0: “Use some images”.

## 13. Honesty and originality (2)

- 2: Demo boundary is explicit; no fake submit/payment/publish; no copied source copy, brand, assets, or layout.
- 1: Mostly clear, but one boundary or originality risk.
- 0: Claims a real action or copies a template.

## 14. Screenshot-based proof (2)

- 2: Every route at 1440×900 and 390×844; explicit clipping, overflow, wrapping, sticky nav, touch-target, money-shot, full-bleed, and motion-recording checks.
- 1: Acceptance exists, but evidence is incomplete.
- 0: Only “looks good”.

## Red lines

No delivery if any are true:

- `TODO`, `TBD`, `lorem ipsum`, or unresolved placeholders;
- fewer than four content objects;
- no content inventory;
- no `## Art Direction`;
- fewer than six exact hex colors;
- no hero money shot;
- no named font families and weights;
- no asset source plan;
- no `### Motion & Animation`;
- no signature motion, duration, ease, or reduced-motion;
- any numbered section missing `Layout:` or `Motion:`;
- no 1440×900 and 390×844 screenshot acceptance;
- no-backend site shows a fake successful submission;
- asks to copy a template's brand, copy, assets, or code.

## Over-specification signals

- Every noun becomes a variable;
- three or more “signature” interactions on one page;
- a different easing curve on every component;
- pixel values with no responsive rule;
- prohibitions replacing a positive visual contract.

## One-line test

The implementer should need to decide only **how to execute accurately**, never **what the page should look like**.
