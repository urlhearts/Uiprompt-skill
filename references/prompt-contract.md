# Prompt Contract

A `prompt.md` is a build contract, not a mood board. A competent implementer who never saw the conversation must be able to build the site without guessing the stack, layout, content, motion, or acceptance criteria.

## Language

- The build prompt is English by default: section headings, component names, copy examples, motion parameters, prohibitions, and acceptance are English.
- Interface copy language is declared separately in `Mission` and `Brief`.
- If the user explicitly asks for a Chinese prompt, the prompt may be Chinese, but the interface language remains independently declared.

## Required decisions

A prompt is incomplete until it settles all eight layers:

1. **Product fact** — audience, job, success, interface language, demo boundary.
2. **Art direction** — visual thesis, hero money shot, anchor object, palette, type, material, composition, original asset method.
3. **Content** — objects, fields, states, relations, sample records, exact visible strings.
4. **Routes** — one job per route and the content object that drives it.
5. **Sections** — 5–7 per route; each with `Action`, `Proof`, full `Layout`, full `Motion`.
6. **System** — tokens, grid, breakpoints, type scale, surfaces, motion curves, reduced-motion.
7. **Implementation** — stack versions, licenses, setup, file map, data/state locations, build output.
8. **Proof** — desktop/mobile screenshots, interactions, keyboard, state coverage, motion capture.

## Section-by-section requirements

### Mission

Write the deliverable, stack, routes, interface language, demo boundary, and non-negotiables. State plainly what never happens: no payment, no email, no server save, no fake publish.

### Brief

Include project name and one-sentence concept; audience; problem; primary job; success; tone; content inventory; 1–3 assumptions. Tone must be observable, not “modern and clean”.

### Variables

Only for reusable templates. Each variable gets a default value, type, where it appears, and which copy/assets must be rewritten when it changes.

### Stack

Lock the exact implementation:

- framework and version;
- styling approach and version;
- every library with license;
- font packages and licenses;
- setup sequence;
- build and preview commands;
- output directory;
- source-map, bundle-size, and network rules.

### Art Direction

Mandatory H3s:

- `Visual Thesis`
- `Hero Money Shot`
- `Composition System`
- `Palette`
- `Typography`
- `Material & Lighting`
- `Image & Art Plan`

The money shot is a shot list with object size, position, foreground/midground/background, type interaction, edge crop, and motion. The composition system names at least three distinct layouts and at least one full-bleed/structural break. Palette gives 6–8 hex values with roles and contrast. Typography names Display/Body/Meta families, weights, sizes, line heights, tracking. Material rules cover radius, border, shadow, opacity, texture, lighting, and where each is allowed.

### Content Model

Define 4–7 objects. Each has id, type, 4–8 fields, 2–3 states, relations, and 2–3 usable samples. Include a numeric content inventory. Samples must read like real records, not schema labels.

### Routes

List route, path, job, primary object, primary action, shared objects, navigation, and deep-link behavior. No two routes may share the same job.

### Page Contract

One H3 per route. Use numbered sections and this exact pattern:

```text
1. **Section name** — the content object and the visible copy intent.
   - Action: what the user can do.
   - Proof: what the user sees change or learn.
   - Layout: container, columns, widths, gaps, padding, min-height, sticky/fixed behavior, z-index, ratios, crop, type scale, mobile reorder.
   - Motion: trigger, target, properties, duration, delay, stagger, easing, performance budget, reduced-motion fallback, screenshot/recording proof; or `none`.
```

A layout line should usually run 30–60 words and the hero 60+. A motion line should usually run 15–35 words. `Motion:` is mandatory for every numbered section.

### Visual System

Translate the art direction into tokens and rules: CSS custom properties, grid, container width, gutters, breakpoints, type scale, radius, border, shadow, texture, image ratios, structural break, signature compositions, and anti-pattern.

Add `### Motion & Animation` with signature motion, entrance choreography, scroll behavior, micro-interactions, state/route transitions, at least four durations, easing curves, motion budget, reduced-motion fallback, and recording proof.

### Interaction & States

Use a state table:

| State | Trigger | Visible result | Recovery |
| --- | --- | --- | --- |
| default | initial load | ... | ... |
| empty | filter returns zero | ... | clear filter |
| error | invalid input | ... | edit field |
| success | local save | ... | reset or continue |

Add keyboard path, focus management, persistence key, disabled behavior, status announcements, and exact empty/error/success copy.

### Responsive & Accessibility

Name `1440×900` and `390×844`. Describe mobile reorder, local horizontal scrollers, sheets, fixed navigation, touch target minimum, semantics, accessible names, focus-visible, contrast, error association, and reduced-motion.

### Technical Contract

Include a concrete file map:

```text
src/main.jsx
src/App.jsx
src/pages/<route>.jsx
src/components/<unit>.jsx
src/data/<domain>.js
src/lib/<helper>.js
src/styles/<route>.css
public/<asset>
```

Name the content/data source, state/persistence layer, motion implementation, build command, output folder, asset limits, console error target, and overflow rule.

### Assets

One line per asset: path, source/generation, dimensions or ratio, crop, lighting, alt text, license, and placement. This includes fonts, icons, textures, SVG illustrations, and images. Require `ASSETS.md` when assets are downloaded or generated.

### Don'ts

Prohibit generic hero plus three feature cards, equal-card walls, fake loading, fake success, copied source copy/assets/code, uniform fades, mobile desktop-shrinking, omitted reduced-motion, and unresolved placeholders.

### Acceptance

Use evidence:

- build exits 0 and emits the named folder;
- primary task completes end to end;
- every route has 5–7 substantive sections;
- each section has `Layout:` and `Motion:`;
- all routes screenshot at `1440×900` and `390×844`;
- inspect clipping, overflow, wrapping, sticky/fixed navigation, 44px touch targets;
- verify money shot, full-bleed sections, anchor-object continuity, no equal-card fallback;
- keyboard, focus, contrast, empty/error/success, reduced-motion;
- record the signature motion.

## Length

- Single route: 2,200–3,500 words.
- Multi-route: 3,000–5,500 words.
- Complex 3D/game/interactive: up to 6,000 words.

Density beats length. Every paragraph should remove an implementation decision.

## Final test

After reading the prompt, the implementer should only decide **how to execute accurately**, not **what the page should look like**.
