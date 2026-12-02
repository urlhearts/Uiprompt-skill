# Build Prompt: <Project Name>

Implement a complete runnable <site type> with <route count> routes. All interface copy is in <language>. Use the exact stack below. This is a front-end demo: <local behavior>; nothing is sent to a server. Do not substitute a generic hero-and-cards template.

## Mission

- Deliverable: <routes, interactions, content layer, visual signature>.
- Primary job: <one task>.
- Audience: <specific audience and context>.
- Interface language: <language>.
- Demo boundary: <what is local; what never happens>.
- Must preserve: <money shot, anchor object, primary action>.
- Must avoid: <specific generic trap>.

## Brief

- One-sentence concept: <concept>.
- Problem: <problem>.
- Success: <visible success state>.
- Tone: <observable writing and visual choices>.
- Content inventory: <n objects, n records, n assets>.
- Assumptions: <1–3 reversible assumptions>.

## Variables

<!-- Omit for a one-off prompt. Use 3–6 variables only for a reusable template. -->

- `[BRAND]` — default `<name>`; affects wordmark, title, copy, assets.
- `[PLACE]` — default `<place>`; affects address, maps, local references.

## Stack

- Framework: <exact version>.
- Styling: <exact method and version>.
- Libraries: <package + version + license>.
- Fonts: <Fontsource package + license>.
- Setup: <commands and config>.
- Build: `<command>` → `<output directory>`.
- Network boundary: no remote runtime assets, no backend, no third-party APIs.

## Art Direction

### Visual Thesis

<One sentence naming the real object and visual mechanism that organizes the page.>

### Hero Money Shot

At 1440×900, <object size and position>, <foreground/midground/background>, <how type crosses it>, <intentional edge crop>, <pointer/scroll change>. The first screenshot must show <specific proof>. At 390×844, <mobile recomposition>.

### Composition System

- Full-bleed opening: <object, crop, grid escape>.
- Asymmetric split: <columns and content roles>.
- Structural strip / overlay / stack: <second and third composition modes>.
- Mobile recomposition: <what moves, collapses, or becomes a sheet>.

### Palette

- `<name>` `#RRGGBB` — <role and contrast>.
- `<name>` `#RRGGBB` — <role and contrast>.
- `<name>` `#RRGGBB` — <role and contrast>.
- `<name>` `#RRGGBB` — <role and contrast>.
- `<name>` `#RRGGBB` — <role and contrast>.
- `<name>` `#RRGGBB` — <role and contrast>.

### Typography

- Display: <family>, weight <n>; <clamp size>/<line-height>, tracking <em>; used for <...>.
- Body: <family>, weight <n>; <size>/<line-height>, max <ch>; used for <...>.
- Meta: <family>, weight <n>; <size>, uppercase/tracking <em>; used for <...>.

### Material & Lighting

- Radius: <values and where>.
- Border: <width/color/placement>.
- Shadow: <offset/blur/color/where>.
- Texture: <type/opacity/layer>.
- Lighting: <direction/softness/color temperature>.
- Prohibited material: <e.g. no glassmorphism, no gradient glow>.

### Image & Art Plan

- <Original SVG/Canvas/CSS system, ratio, crop, color, lighting>.
- <Generated/licensed photo plan with source and treatment>.
- <Font and icon plan with licenses>.
- `ASSETS.md` records path, source, dimensions, crop, alt, license, placement.

## Content Model

- Content inventory: <n> objects, <n> records, <n> assets.

- Object: <Name>
  - id: <stable id>
  - type: <type>
  - fields: <4–8 fields>
  - states: <2–3 states>
  - relations: <relationship>
  - samples:
    - `<full usable sample 1>`
    - `<full usable sample 2>`

<!-- Repeat for 4–7 objects. -->

## Routes

1. <Route> — `<path>` — <single job> — <primary object> — <primary action>.
2. <Route> — `<path>` — <single job> — <primary object> — <primary action>.

Shared objects: <...>
Navigation: <...>
Deep-link behavior: <...>

## Page Contract

### <Route> (`<path>`)

1. **<Section name>** — <object and visible copy intent>.
   - Action: <interaction>.
   - Proof: <what changes or is visible>.
   - Layout: <container; columns and widths; gaps and section padding; min-height; sticky/fixed and z-index; object ratio and crop; type scale; mobile order and mode>.
   - Motion: <trigger; target; properties; duration; delay; stagger; easing; concurrent budget; reduced-motion fallback; what the screenshot/recording proves>.
2. **<Section name>** — <...>.
   - Action: <...>.
   - Proof: <...>.
   - Layout: <...>.
   - Motion: <... or `none` with a reason>.
3. **<Section name>** — <...>.
   - Action: <...>.
   - Proof: <...>.
   - Layout: <...>.
   - Motion: <...>.
4. **<Section name>** — <...>.
   - Action: <...>.
   - Proof: <...>.
   - Layout: <...>.
   - Motion: <...>.
5. **<Section name>** — <...>.
   - Action: <...>.
   - Proof: <...>.
   - Layout: <...>.
   - Motion: <...>.

<!-- Repeat for every route. Each section needs both Layout and Motion. -->

## Visual System

- CSS tokens: <names mapped to palette and geometry>.
- Layout and grid: <container, columns, gutters, breakpoints>.
- Type scale: <display/body/meta values>.
- Structural break: <which object crosses a boundary>.
- Surface and shape: <radius, border, shadow, texture, filter>.
- Image geometry: <ratios, crops, loading behavior>.
- Signature compositions: <three named moves>.
- Anti-pattern: <the generic trap to reject>.

### Motion & Animation

- Signature motion: <object, properties, duration, easing>.
- Entrance choreography: <order, delay, stagger, total>.
- Scroll-linked behavior: <what changes; or `none`>.
- Micro-interactions: <hover, press, focus, drag, toggle>.
- State and route transitions: <save, filter, select, route change>.
- Timing and easing: <at least four numbers and curves>.
- Motion budget: <max concurrent elements, transform/opacity only, 60fps, device limits>.
- Reduced motion: <what stops and what remains>.
- Motion proof: <recording path and visible checks>.

## Interaction & States

| State | Trigger | Visible result | Recovery |
| --- | --- | --- | --- |
| default | initial load | <...> | n/a |
| empty | <filter/delete> | `<exact empty copy>` | <clear/restore> |
| error | <invalid input> | `<exact error copy>` | <edit field> |
| success | <local save> | `<exact success copy>` | <reset/continue> |

- Keyboard path: <...>
- Focus management: <...>
- Persistence: `<storage key>` stores <...>.
- Status announcements: <...>
- Disabled state: <...>

## Responsive & Accessibility

- Desktop reference: `1440×900`.
- Mobile reference: `390×844`.
- Mobile reorder: <explicit sequence and layout-mode changes>.
- Fixed navigation: <height, replacement, safe area>.
- Local scrollers: <which regions, sticky labels>.
- Touch targets: at least 44×44px.
- Semantics: <landmarks, headings, lists, tables, dialogs>.
- Accessible names: <...>
- Focus-visible: <...>
- Contrast: <...>
- Reduced motion: <...>

## Technical Contract

- Bootstrap: `src/main.jsx` — <...>.
- Routes: `src/App.jsx` — <...>.
- Pages: `src/pages/<route>.jsx` — <one job each>.
- Components: `src/components/<unit>.jsx` — <named units>.
- Content: `src/data/<domain>.js` — all visible copy and sample records.
- State: `src/lib/<helper>.js` — persistence/readiness/date logic.
- Styles: `src/styles/<route>.css` — tokens, layout, motion, responsive.
- Assets: `public/<asset>` — local only.
- Motion implementation: <CSS/WAAPI/Motion/Canvas>.
- Build command and output: <...>.
- Runtime limits: zero console errors; no hidden page overflow; bundle <...>; animation budget <...>.

## Assets

- `public/<path>` — <source/generation>, <dimensions or ratio>, <crop>, <lighting>, <alt>, <license>, <placement>.
- `<font package>` — <license>, self-hosted, used for <role>.
- `<icon package>` — <license>, <count and placement>.

## Don'ts

- No backend, payment, email, or third-party API: <local alternative>.
- Do not fake a server success, loading state, payment, or publication.
- Do not copy source template copy, brand, assets, fonts, icons, code, or complete layout.
- Do not use a generic hero plus three feature cards.
- Do not turn the primary task into an equal-width card wall or plain admin table.
- Do not animate every section with the same fade.
- Do not shrink desktop for mobile.
- Do not omit `prefers-reduced-motion`.
- Do not leave `TODO`, `TBD`, `lorem ipsum`, or unfilled placeholders.

## Acceptance

- Build: `<command>` exits 0 and emits `<output>`; console is clean at both viewports.
- Task: <end-to-end interaction>.
- Content: object and record counts match the inventory.
- Sections: every route has 5–7 sections; every section has `Layout:` and `Motion:`.
- Desktop: screenshot every route at `1440×900`; verify money shot, anchor object, full-bleed break, no clipping.
- Mobile: screenshot every route at `390×844`; verify recomposition, no horizontal page overflow, no one-word lines, fixed nav does not cover content.
- Interaction: verify empty, error, success, selected, and disabled states; focus is visible and restored.
- Accessibility: keyboard path, contrast, names, 44px touch targets, reduced-motion.
- Motion: record the signature motion, entrance, state transition, and reduced-motion fallback.
- Visual review: reject any route that reads as a generic card wall, admin sidebar, or shrunken desktop.
