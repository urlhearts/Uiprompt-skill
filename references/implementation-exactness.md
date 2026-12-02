# Implementation Exactness

This reference closes the gap between a persuasive concept and a buildable page. Use it after the art direction is chosen and before the first page section is written.

## The template pattern

The strongest source templates repeat the same contract:

```text
## Brief
## Stack
## Variables              # optional
## Design
## Pages & Sections
## Assets
## Don'ts
```

Every substantive page section contains two implementation lines:

```text
Layout: columns, widths, gaps, padding, min-height, sticky position, z-index,
aspect ratio, crop, type scale, mobile reorder.
Motion: trigger, target, animated property, duration, delay, stagger, easing,
performance budget, reduced-motion fallback.
```

The point is not to copy a template's subject or styling. The point is to copy its **decision density**. An implementer should never invent the width of a split, the crop of a hero object, the mobile order, or whether a section animates.

## Fail signals

Reject the prompt if any of these are true:

- `Layout: asymmetric split with large image` names no columns, widths, gaps, crop, or mobile rule.
- `Motion: fade in on scroll` names no trigger, target, duration, stagger, easing, or reduced-motion behavior.
- The hero is described only as “full-screen” and “immersive”.
- The mobile plan says only “stacks on mobile”.
- The stack says “React + Tailwind” without versions, setup, data files, or build output.
- The page contract lists section names but not copy, records, states, and actions.
- Assets are “generated images” without ratio, crop, lighting, alt, license, or placement.
- Acceptance says “works on desktop and mobile” but not `1440×900` and `390×844`.
- No screenshot or recording can prove the signature motion.
- Every section uses the same reveal.

## Hero money-shot test

Write the first viewport as a camera shot. Include:

1. Object, material, and approximate pixel diameter or bounding box.
2. Position relative to viewport and grid.
3. Foreground, midground, and background layers.
4. How display type crosses, overlaps, or avoids the object.
5. Which edge is intentionally cropped.
6. What changes on pointer movement and scroll.
7. What must be visible in the `1440×900` screenshot.
8. How the same object recomposes at `390×844`.

Example:

> At 1440×900, a 760px octagonal aperture sits at x=62%, y=52%, occupying 58% of the viewport height. Its outer vermilion ring is cropped 26px by the right edge. The word CHROMATIC spans 15vw across it in two misregistered halves. A 1px grid sits behind; room labels sit in front. At 390×844 the aperture becomes a 94vw semicircle behind the title, and the left room rail becomes a fixed bottom bar.

That is implementable. “A dramatic color portal” is not.

## Section layout formula

For each section, answer in this order:

1. **Container**: full-bleed, 12-column, 8-column, or custom.
2. **Column allocation**: e.g. `4 / 8`, `5 / 7`, `260px 1fr 240px 190px`.
3. **Spacing**: section padding, internal gaps, rule offsets.
4. **Height and attachment**: min-height, sticky top, fixed bottom, z-index.
5. **Object geometry**: aspect ratio, crop, transform, overlap.
6. **Type scale**: display size, body measure, meta style.
7. **Mobile recomposition**: what comes first, what collapses, what scrolls locally, what becomes a sheet.

Example:

> `Layout:` 96px top and 128px bottom padding; 12 columns with a 24px gutter. Copy occupies columns 2–5; the artwork spans columns 7–12 and bleeds 84px past the right edge. Artwork is 4:5, object-position 42% 36%. Headline is clamp(56px, 7vw, 112px)/0.92. At 900px, copy becomes full width and artwork moves above the headline; at 390px, artwork is 100vw with a 68vh height and 12px gutters.

## Section motion formula

For each section, answer:

1. **Trigger**: load, enter viewport, pointer, scroll progress, click, state change.
2. **Target**: one named object or a small group.
3. **Property**: transform, opacity, clip-path, stroke-dashoffset, filter.
4. **Timing**: duration, delay, stagger.
5. **Easing**: named curve or spring.
6. **Budget**: maximum concurrent elements and whether it is interruptible.
7. **Fallback**: final state under reduced motion.
8. **Proof**: what the screenshot or recording must show.

Example:

> `Motion:` On first intersection at 35% viewport, the six year labels enter with opacity 0→1 and translateY(14px→0) over 460ms, 65ms stagger, cubic-bezier(.22,1,.36,1). The red route line draws once with stroke-dashoffset over 1100ms after a 180ms delay. No more than eight concurrent elements; transforms and opacity only. Reduced motion shows the route fully drawn and labels at rest.

Use `Motion: none` only when the section is intentionally static. A static section still needs a reason in `Proof` or `Layout`.

## File-level map

Do not leave architecture to the implementer. A prompt should name:

- app bootstrap and router;
- one file per route;
- reusable visual components;
- data modules with all visible copy;
- local state and persistence helpers;
- geometry/motion/date/readiness utilities;
- global tokens plus per-route style files;
- local public assets and their manifest.

Example:

```text
src/main.jsx
src/App.jsx
src/pages/overview/Overview.jsx
src/pages/episodes/EpisodeBoard.jsx
src/pages/episodes/EpisodeDetail.jsx
src/components/SignalRail.jsx
src/components/TuningDial.jsx
src/data/signalRoom.js
src/lib/signalWorkspace.js
src/styles/base.css
src/styles/signal-room.css
public/favicon.svg
```

## Content density

Each route needs enough copy to survive a real layout:

- one 18–32 word hero sentence and one 35–70 word supporting paragraph;
- 3–6 eyebrow/meta labels;
- 5–12 record titles with dates, owners, and states;
- at least two empty/error/success messages written verbatim;
- button labels that state the action;
- one honest demo-boundary sentence.

Do not write “card title” or “description here”. Use actual English strings.

## Asset plan

Each asset line should answer:

- what it is and where it appears;
- generated SVG/Canvas/CSS or licensed source;
- dimensions or aspect ratio;
- crop and object-position;
- light direction and palette;
- alt text;
- license;
- responsive replacement.

Example:

> `public/images/hero-pigment.webp` — 1600×2000, 4:5, generated from the site palette; soft upper-left light, no faces, no text. Used as the opening plate, object-position 44% 38%; on mobile replace with a 1:1 crop at 50% 42%. Alt: “Four concentric pigment rings surrounding a blurred orange core.” Generated for this project, redistributable.

## Acceptance that catches ugly pages

Require screenshots for every route at both sizes:

- `1440×900`;
- `390×844`.

Inspect for:

- horizontal overflow that is hidden rather than fixed;
- clipped display words;
- one-word lines caused by a too-narrow mobile column;
- fixed sidebars consuming the phone viewport;
- sticky elements covering content;
- cards that all have the same size and weight;
- missing anchor object after the hero;
- motion that is only a uniform fade;
- controls below 44px;
- unreachable primary action.

The prompt is ready when the implementer can build without making a single visual or structural decision of their own.
