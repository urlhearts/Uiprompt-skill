# Build Prompt: Chromatic — A Museum Where Color Behaves Like Matter

Implement a complete, runnable single-route color museum experience for an invented contemporary gallery.
Use React 18, Vite, React Router 6, plain CSS, and self-hosted Fontsource fonts. All interface copy is in English.
This is a front-end demo: rooms, artworks, events, and notes are local data; visitor notes live in localStorage and nothing is sent to a server.
Do not substitute a generic gallery grid, an editorial template with colored cards, or any asset from a source template.

## Mission

- Deliverable: one runnable route at `/`, a rich local content layer, an artwork viewer, a persistent note composer, and a scroll-driven aperture controller.
- Primary job: move through four color rooms, open one artwork, and save a personal viewing note.
- Audience: design-curious museum visitors who want an exhibition experience with a strong point of view, not an online catalogue.
- Interface language: English.
- Demo boundary: no ticket payment, account, server save, email, audio stream, or real exhibition inventory. Notes persist only under `chromatic.visitor-notes.v1`.
- Must preserve: the opening frame must be dominated by a large concentric color aperture, not by a conventional headline-and-buttons hero.
- Must avoid: a masonry image grid, a row of equal exhibition cards, stock photography, or color used only as a flat background.

## Brief

- One-sentence concept: enter a gallery where color is staged as weather, pigment, signal, and light, and the architecture itself opens like a camera aperture as you move.
- Problem: most gallery sites present exhibitions as card listings, flattening spatial and sensory work into thumbnails and captions.
- Success: a visitor can name the four rooms, open an artwork in a focused viewing state, read its physical and interpretive details, and save a note that survives refresh.
- Tone: precise curator wall text with a trace of physical wonder; short declaratives, exact materials, no luxury-brand posturing.
- Content inventory: 4 rooms, 8 artworks, 6 palette studies, 4 events, and 3 seeded visitor notes.
- Assumptions: gallery, artists, works, and dates are fictional; all copy and visual assets are original.

## Stack

- Framework: React 18.3.1 with Vite 5.4.10 and `@vitejs/plugin-react` 4.3.4.
- Routing: `react-router-dom` 6.30.1 in browser mode; one route at `/`, with `?work=<slug>` as the only deep-link state.
- Styling: one global stylesheet, `src/styles/chromatic.css`, plus CSS custom properties; no Tailwind, no CSS-in-JS, no component library, no icon package.
- Dependencies and licenses: react and react-dom (MIT), react-router-dom (MIT), vite and @vitejs/plugin-react (MIT), `@fontsource/archivo-black` (OFL-1.1), `@fontsource-variable/newsreader` (OFL-1.1), and `@fontsource/ibm-plex-mono` (OFL-1.1).
- Setup: scaffold with `npm create vite@5 chromatic -- --template react`, then install `react-router-dom` and the three Fontsource packages. Import each font CSS once from `src/main.jsx`. Keep scripts as `dev: vite`, `build: vite build`, and `preview: vite preview`.
- Build: `npm run build` emits static files to `dist/`; `npm run preview` serves that folder. No backend, server functions, analytics, or external API calls.
- Runtime limits: no console errors or warnings, no document-level horizontal scrollbar used as a workaround, initial JavaScript under 180 KB gzip, Latin-only font subsets, and zero remote asset requests.

## Art Direction

### Visual Thesis

A giant mechanical-eye aperture made from concentric pigment rings sits at the center of the page; scroll and pointer movement make it dilate, rotate, and expose a different color field in each room, so navigation feels like focusing a lens.

### Hero Money Shot

At 1440×900, a 760px-diameter octagonal aperture occupies roughly 62% of the viewport, centered slightly to the right. Its outer ring is saturated vermilion, followed by cobalt, acid lime, and a near-black center containing a blurred pigment cloud. The display word CHROMATIC is set at 15vw across the aperture in Archivo Black, split by a 10px vertical clip so vermilion and off-white halves register imperfectly. A vertical room index runs along the left edge; an issue label and live room counter sit at the lower right. At the viewport edge, the outermost ring is cropped by 26px. On load, rings begin stacked and rotate outward over 1200ms with a cubic-bezier(0.16, 1, 0.3, 1) ease; the pointer shifts the center field by up to 12px.

### Composition System

- Full-bleed / edge-breaking opening: the aperture is larger than its grid cell and is cropped by the right and bottom viewport edges; the title freely crosses both the ring and negative space.
- Asymmetric split: wall text occupies columns 2–5 while artwork objects begin in column 7 and bleed beyond the right margin.
- Sticky horizontal strip: the room index remains pinned at the left while each full-width color room scrolls vertically.
- Stacked specimen composition: one selected artwork becomes a full-height viewing chamber with oversized title, material ledger, and a single object cropped at the top.
- Mobile recomposition: the aperture moves behind the title as a 94vw semicircle, the sticky room index becomes a bottom color rail, and the artwork viewer becomes a single vertical label sheet.

### Palette

- Gallery ink `#101114` — page field and primary text on light surfaces; 16.4:1 against Chalk.
- Chalk `#F3EEE3` — reading text and paper labels; 14.1:1 against Gallery ink.
- Afterimage vermilion `#FF4D24` — Room 01 field and primary accent; use Chalk or Gallery ink for text, never mid-gray.
- Ink-weather cobalt `#2140E8` — Room 02 field and focus ring; 6.8:1 with Chalk.
- Signal lime `#D6FF3F` — Room 03 field and saved-state highlight; pair only with Gallery ink.
- Low-light lilac `#B7A6F4` — Room 04 field and quiet secondary accent; pair with Gallery ink.
- Ember yellow `#F5C84B` — event availability and hover glints; 10.5:1 against Gallery ink.
- Oxblood `#7B0E12` — deep state and small-room detail; use Chalk text at 9.1:1.

### Typography

- Display: Archivo Black, weight 400; clamp(4.5rem, 13.5vw, 13rem), line-height 0.78, tracking -0.055em, uppercase only for room names and the opening title.
- Body: Newsreader Variable, weights 400–600 and italic 400; 1.08–1.35rem, line-height 1.38, max measure 34ch; italics carry curatorial asides.
- Meta: IBM Plex Mono, weights 400–600; 0.62–0.78rem, line-height 1.35, tracking 0.12em, uppercase for labels and tabular numerals for dates, dimensions, and counters.
- Do not use a geometric sans for body copy and do not set long paragraphs in all caps.

### Material & Lighting

- Radius: aperture rings are perfect circles inside an octagonal clipping frame; content surfaces use 2px radius only, never pill cards.
- Border: 1px hairline rules in current text color at 34% opacity; active artwork gets a 3px doubled registration line.
- Shadow: no soft floating-card shadows; depth comes from hard-offset color plates, 10–26px, and 1px inner rims on pigment objects.
- Texture: a 5% SVG noise grain sits above large color fields, with multiply blending disabled on text layers.
- Opacity / blend: room transitions use `mix-blend-mode: difference` for the index and plain alpha for body copy; never place small type on a live blend layer.
- Lighting rule: all pigment objects have one directional highlight from upper left and a dark occluded lower edge, as if lit by a single gallery spot.

### Image & Art Plan

- Build every visual asset from inline SVG, CSS gradients, and one programmatic Canvas pigment field; do not use stock photography or remote images.
- Create eight square artwork plates, each 1:1, with a distinct procedural treatment: split field, scan bands, registration grid, orb, folded cloth, scanline video surface, misprint, and door seam.
- Add a 1600×1600 transparent SVG grain/noise tile, reused at low opacity; document it and all Fontsource packages in `ASSETS.md`.
- Record source, license, alt text, aspect ratio, and intended room for every asset in `ASSETS.md`.
- Forbid remote image hotlinks, Unsplash placeholders, copied artwork, and decorative icon libraries.

## Content Model

- Content inventory: 4 rooms, 8 artworks, 6 palette studies, 4 events, and 3 seeded visitor notes.

- Object: Room
  - id: stable slug such as `afterimage`
  - type: exhibition room
  - fields: number, name, hue_pair, wall_color, premise, sound_note, sequence, artwork_ids
  - states: open, quiet-hour, closed
  - relations: owns two Artwork records; referenced by Event
  - samples:
    - `01, Afterimage, red and green, #FF4D24, "Look long enough and the room answers back.", low strings at 42 Hz, eye to wall to memory, two artwork ids`
    - `03, Signal Garden, acid and violet, #D6FF3F, "A garden grown from fluorescent instruction rather than sunlight.", pulse sequence at 104 BPM, seed to signal to bloom, two artwork ids`

- Object: Artwork
  - id: stable slug such as `red-has-no-shadow`
  - type: exhibition work
  - fields: title, artist, year, room_id, medium, dimensions, palette, duration, pattern, caption, viewing_note
  - states: on-view, rotation, not-photographable
  - relations: belongs to one Room; referenced by VisitorNote and PaletteStudy
  - samples:
    - `red-has-no-shadow, Red Has No Shadow, Mina Okafor, 2024, afterimage, pigment on linen, 240 by 180 cm, vermilion green black, 4 minutes, split, "A red field held against a green edge until the boundary vibrates.", "Stand at the tape line for forty seconds."`
    - `blue-until-the-room-hums, Blue Until the Room Hums, Theo Vale, 2025, ink-weather, projected light and glass, 8 by 5 m, cobalt cyan chalk, 12 minute loop, bands, "A blue field crosses three glass panels and loses density as visitors move.", "View from the far bench."`

- Object: PaletteStudy
  - id: stable slug such as `heat-register`
  - type: three-color pigment study
  - fields: name, colors, temperature, note, room_id, print_state
  - states: available, archived
  - relations: references one Room and one Artwork
  - samples:
    - `heat-register, Heat Register, vermilion yellow black, warm, "A sunset flattened into a signal.", afterimage, available`
    - `cold-current, Cold Current, cobalt cyan chalk, cool, "A horizon after the weather has moved on.", ink-weather, archived`

- Object: Event
  - id: stable slug such as `after-dark`
  - type: public gallery program
  - fields: title, date, time, host, format, capacity, room_ids, state, note
  - states: open, waitlist, sold-out
  - relations: references one or two Rooms
  - samples:
    - `after-dark, Color After Dark, 20 February 2027, 19:30, Mina Okafor, curator walk, 24, rooms 01 and 04, open, "A slow walk with gallery lights at forty percent."`
    - `aperture-cinema, Aperture Cinema: Blue, 21 March 2027, 18:00, Felix Arlo, screening, 90, room 02, sold-out, "Blue films followed by a conversation about temperature."`

- Object: VisitorNote
  - id: local timestamp plus artwork id
  - type: device-local viewing note
  - fields: artwork_id, title, body, palette, saved_at, updated_at
  - states: saved, edited, deleted
  - relations: belongs to one Artwork; appears in the note ledger
  - samples:
    - `note-004, blue-until-the-room-hums, "A blue that keeps moving", "The far bench is the only place where the panels line up as one color.", cobalt cyan chalk, 18 January 2027`
    - `note-011, acid-register, "Misregistration as a flower", "The eye solves the circle before the ink does.", lime vermilion chalk, 23 January 2027`

## Routes

1. Chromatic — `/` — one continuous exhibition — the aperture, four rooms, artwork viewer, palette studies, events, and visitor notes.

Shared objects: Room, Artwork, PaletteStudy, Event, VisitorNote.
Navigation: a fixed wordmark returns to the aperture; room links scroll to each full-bleed room; artwork titles open a viewing chamber; the note ledger opens from the header.
Deep-link behavior: `?work=red-has-no-shadow` opens that artwork on load; invalid ids fall back to the room index with a visible status message.

## Page Contract

### Chromatic (`/`)

1. **Aperture opening** — Room 01 and the exhibition title.
   - Action: move the pointer across the aperture and scroll into the room sequence.
   - Proof: the visitor sees four concentric rings and the show title as one optical object.
   - Layout: a 100vh section on a 12-column grid, with 72px side padding and a 760px aperture centered at 58% viewport width; the aperture is cropped 26px by the right and bottom edges, the left rail is 72px wide, the CHROMATIC title is 15vw Archivo Black split by a 10px vertical clip, and the visit ledger sits 48px from the lower-right corner. On mobile the aperture is a 94vw semicircle behind the title.
   - Motion: on load, the four rings rotate outward over 1200ms with cubic-bezier(0.16, 1, 0.3, 1); pointer movement translates the pigment field by at most 12px through one rAF loop; reduced motion renders the final rings and removes parallax.
2. **Curatorial statement** — exhibition premise and room count.
   - Action: jump directly to any room from the sticky index.
   - Proof: four rooms are named and their color behavior is legible before the first artwork.
   - Layout: an asymmetric 4/8 split inside a 1600px container, with 240px top and bottom padding and a 2px ink rule between columns; the `04` numeral is set at 22vw and bleeds 90px into the text column, body copy is 30px/1.35 Newsreader with a 34ch measure, and the room index stays sticky at 96px from the top. On mobile the numeral becomes a 44vw watermark behind a single column.
   - Motion: when 40% of the section is visible, the numeral scales from 1.18 to 1 and the paragraph lines translate 16px with a 60ms stagger over 640ms ease-out; reduced motion shows the final state immediately.
3. **Four full-bleed rooms** — one room per color field, two artworks each.
   - Action: select an artwork plate; the room field remains behind it.
   - Proof: each room shows premise, sound note, sequence, and two materially distinct works.
   - Layout: each room is a 100vh full-bleed color field on a 12-column grid; text occupies columns 1–4 with a 32px inset, plate A occupies columns 6–8 at 3:4, plate B occupies columns 9–12 at 4:5 and bleeds 80px past the right edge; rooms alternate the text side, and every plate has a 28px caption gutter. On mobile the two plates become a horizontal snap strip under the text.
   - Motion: at 55% intersection the room field crossfades over 500ms; the two plates rise 24px and fade with a 90ms stagger over 620ms cubic-bezier(0.16, 1, 0.3, 1); the aperture ring scale follows scroll only between 0.95 and 1.04; reduced motion removes travel and crossfade delay.
4. **Viewing chamber** — selected Artwork in a full-height overlay.
   - Action: read label copy, step to the next work, and start a note.
   - Proof: title, artist, year, medium, dimensions, duration, viewing instruction, and three-color palette are all visible.
   - Layout: a fixed inset-0 overlay at z-index 80 with a 7/3 split; the object field is a 7-column 1:1 crop with 48px padding, the label sheet is 3 columns on Chalk with 40px padding, the artwork title is 8vw and overlaps the object edge by 32px, and next/previous controls sit 44px from the bottom. On mobile the overlay becomes a full-screen bottom sheet with a 52vh object and a scrollable label.
   - Motion: opening uses a 480ms clip-path inset reveal with a shared artwork title; closing reverses over 320ms; focus is trapped and restored to the source plate; reduced motion swaps the states instantly with no shared-element travel.
5. **Palette register** — six PaletteStudy records as a horizontal specimen band.
   - Action: drag or keyboard-scroll the register and inspect a three-color chip set.
   - Proof: six named studies with temperature and curatorial note.
   - Layout: a full-bleed horizontal scroll strip with a 180px sticky label column; six specimen cards vary from 280px to 420px wide, use 1:1.4 portrait ratios, 24px gaps, and the fourth card is offset downward by 42px; each card has a 3-bar color chip, 18px title, and 13px note. On mobile it becomes a two-column grid with the sixth card spanning both columns.
   - Motion: entering view fills each chip with a clip-path wipe over 520ms and a 70ms stagger; drag and keyboard scrolling use native scroll behavior with no inertia library; reduced motion shows solid chips with no wipe.
6. **Program and note ledger** — four Events beside saved VisitorNotes.
   - Action: filter events by state and save or delete a local note.
   - Proof: open, waitlist, and sold-out events are distinguishable; saved notes survive refresh.
   - Layout: a 5/7 split with 96px section padding; the event timetable is a ruled 4-row table with 64px rows and a 72px date gutter, the note stack sits on a 24px paper grid with 1px hairlines and a sticky composer at the top, and the save action is 44px tall. On mobile the two columns stack and the composer becomes a sticky bottom bar above the fixed room rail.
   - Motion: saving inserts a note with a 300ms translate-and-scale spring ease-out; deleting collapses height and opacity over 220ms; filtering events crossfades rows over 180ms; reduced motion keeps every state change instant while preserving the status announcement.

**Mobile recomposition (390×844):** the header condenses to a wordmark plus a fixed bottom room rail; the aperture becomes a 94vw semicircle behind a 19vw title; the statement uses one column with `04` as a 44vw watermark; each room stacks its text above a horizontal snap strip of two 4:5 plates; the viewing chamber becomes a full-screen bottom sheet with a 52vh object and a scrollable label; the palette register becomes a two-column specimen grid; and the program and note ledger stack with a sticky save bar. Every interactive target is at least 44px and the page must have zero document-level horizontal overflow.

## Visual System

- CSS tokens: `--ink`, `--chalk`, `--vermilion`, `--cobalt`, `--lime`, `--lilac`, `--ember`, `--oxblood`, `--ring-scale`, `--room-alpha`, `--pointer-x`, `--pointer-y`.
- Layout & grid: 12 columns, 24px gutters, max content width 1600px, 72px desktop side padding, 18px mobile gutter; room fields and aperture are full-bleed.
- Type scale: display clamp(4.2rem, 13.5vw, 13rem); body clamp(1rem, 1.2vw, 1.28rem); meta 10–12px.
- Structural break: the aperture crosses the header, title, and first room boundary; artwork 02 in every room is clipped by the right viewport edge.
- Surface and shape: 2px radius on paper surfaces, 1px hairlines, hard color offsets, octagonal clip on the aperture, no glassmorphism.
- Imagery: eight 1:1 procedural SVG plates, one Canvas pigment cloud, one SVG grain tile; all local and code-generated.
- Signature compositions: split-register title over aperture; pinned room index beside full-bleed fields; oversized artwork cropped by the viewing chamber.
- Anti-pattern: no grid of equal white cards, no ordinary centered hero, no decorative rainbow gradient without a named object.

### Motion & Animation

- Signature motion: the aperture dilates from 0.86 to 1.08 scale and rotates 18 degrees as the visitor moves from the opening into Room 01; properties are transform and clip-path, duration 900ms, easing cubic-bezier(0.16, 1, 0.3, 1).
- Entrance choreography: rings appear largest-first over 950ms, title clips into two halves at 180ms and 260ms, meta labels fade at 520ms; total under 1250ms.
- Scroll-linked behavior: a requestAnimationFrame scroll listener maps the first 90vh to `--ring-scale` and `--ring-rotation`; each room updates `--room-alpha` only when its section intersects 55% of the viewport.
- Micro-interactions: artwork hover lifts the plate 6px and reveals a registration line over 220ms; press compresses to 0.985; focus uses a 3px chalk ring with a 2px ink offset.
- State and route transitions: selecting an artwork expands its plate into the viewing chamber with a 480ms clip-path reveal and shared title; closing reverses in 320ms; saved notes enter the ledger with a 300ms spring-like translate.
- Timing and performance budget: no more than 8 concurrent animated elements, transform/opacity only for continuous motion, Canvas capped at devicePixelRatio 2, and no scroll handler work outside rAF.
- Reduced motion: `prefers-reduced-motion` removes ring rotation, parallax, and clip reveals; all rooms and the viewing chamber remain fully readable with instant transitions.

## Interaction & States

- Artwork selection: clicking a plate or title opens the chamber, updates `?work=`, traps focus inside, and returns focus to the source plate on close.
- Note composer: title and body are required; saving stores the note locally, announces “Saved a note for Red Has No Shadow.”, and renders it at the top of the ledger.
- Empty and invalid states: an empty note ledger says “No notes yet. Open a work and leave one.”; an unknown `work` query shows “That work is not in this exhibition. Showing all four rooms.”
- Event states: open shows “Reserve a place”; waitlist shows “Join the waitlist”; sold-out shows “Sold out” and a disabled action with an explanatory note.
- Hover and focus: pointer hover never changes layout; keyboard focus is always visible; disabled controls keep readable labels.
- Persistence: notes are stored under `chromatic.visitor-notes.v1`; event reservations are not simulated and must say so.
- Loading: content is synchronous; do not show fake network progress or skeleton cards.

## Responsive & Accessibility

- Desktop reference: `1440×900`.
- Mobile reference: `390×844`.
- Mobile reorder: title, aperture, room rail, curatorial statement, room fields, viewing chamber, palette strip, program, notes.
- Touch targets: at least 44px for room links, artwork plates, next/previous controls, note fields, save, delete, and event actions.
- Semantics: header, nav, main, four section landmarks with headings, figure/figcaption for artworks, ordered list for the palette register, and dialog semantics for the viewing chamber.
- Accessible names: each artwork trigger includes title, artist, and room; the aperture is decorative; palette chips include color names and hex values; saved status uses aria-live.
- Focus-visible: 3px chalk ring plus 2px ink offset on dark fields; 3px ink ring plus 2px chalk offset on light fields.
- Contrast: body copy meets 4.5:1; room labels on vermilion and lime use Gallery ink; cobalt and oxblood surfaces use Chalk; never rely on hue alone for event state.
- Error association: note validation errors use aria-describedby and aria-invalid; invalid query state is announced with role status.
- Reduced motion: all optical motion stops while selection, saved, error, and event states remain complete.

## Technical Contract

- Framework: React 18 with Vite and React Router 6.
- Styling: plain CSS modules or one scoped CSS file plus global tokens; no Tailwind dependency.
- Dependencies and licenses: React, React DOM, React Router, Vite, and self-hosted Fontsource packages for Archivo Black, Newsreader Variable, and IBM Plex Mono.
- Routes or entry files: `src/App.jsx`, `src/pages/chromatic/Chromatic.jsx`, and `src/components/Aperture.jsx`.
- Content/data files: `src/data/chromatic.js`.
- State and utility files: `src/lib/notes.js`, `src/lib/query.js`, and `src/lib/scrollMotion.js`.
- Motion implementation: CSS transitions/keyframes, a small rAF scroll controller, and the Web Animations API for the shared artwork title; no animation library.
- Build command and output: `npm run build` emits `dist/`.
- Assets: original SVG/CSS/Canvas only; fonts self-hosted; no remote images, icon fonts, video, or audio files.
- Runtime limits: no console errors, no page-level horizontal overflow hidden as a workaround, bundle under 340 KB gzip, and no more than eight concurrent animated elements.

## Assets

- `public/art/aperture-field.svg` — original procedural SVG, `viewBox="0 0 1600 1600"`, 1:1, centered crop with `object-position: 50% 50%`; four concentric pigment rings and a blurred central cloud; alt text “Four concentric pigment rings opening around a dark center”; original work released CC0 with this prompt; used as the hero aperture and the viewing-chamber frame.
- `public/art/room-plates/01-afterimage.svg` through `08-signal-bloom.svg` — eight original SVG artworks, each 1200×1200, 1:1, `object-fit: cover` with a deliberate 6% edge crop; flat pigment shapes, registration offsets, and one generated grain layer; alt text names the work, artist, medium, and dominant colors; original CC0 artwork; used in the four room sections and the viewing chamber.
- `public/art/grain.svg` — original 240×240 seamless SVG noise tile, tiled at 240px and multiplied at 12% opacity, no crop; decorative with `aria-hidden="true"`; CC0; used on paper labels and the palette register only.
- `public/art/favicon.svg` — original 64×64 four-ring mark, 1:1, no crop, alt not applicable because it is a favicon; CC0; used in the browser tab.
- Fonts: Archivo Black 400, Newsreader Variable 300–600, and IBM Plex Mono 400–500, all self-hosted from Fontsource packages under OFL-1.1; no remote font CDN. Each face is declared in `src/styles/chromatic.css` with `font-display: swap`.
- Icons: none. Arrows, close marks, and play glyphs are drawn as inline SVG paths with `currentColor`, MIT-free original geometry; alt text comes from the surrounding button label.

## Don'ts

- No backend, account, payment, ticket confirmation, email, or server save: notes stay local.
- Do not fake a ticket reservation or an audio stream.
- Do not copy any source template copy, brand, assets, palette, font, icon, code, or complete layout.
- Do not make the site a conventional gallery grid or a stack of identical colored cards.
- Do not use stock photos, remote images, generated photorealistic art, or color as the only room label.
- Do not let the aperture appear only in the hero; reuse it as the viewing-chamber frame and note-ledger marker.
- Do not animate every paragraph with the same fade.
- Do not create page-level horizontal overflow on mobile.
- Do not omit `prefers-reduced-motion`, focus states, or the local-only note explanation.
- Do not leave unfinished markers or placeholder copy.

## Acceptance

- Build: `npm run build` exits 0 and emits `dist/`.
- Task: open “Blue Until the Room Hums,” read its full label, save a note, reload, and see the note retained.
- Content: render 4 rooms, 8 artworks, 6 palette studies, 4 events, and 3 seeded notes from local data.
- States: default, empty notes, invalid work query, selected artwork, saved note, edited note, deleted note, waitlist event, and sold-out event are reachable and recoverable.
- Keyboard: room navigation, artwork selection, chamber close, palette register scroll, note save, and event filtering work without a pointer.
- Visual evidence: capture `1440×900` and `390×844` screenshots for every route, including the aperture, one full-bleed room, the viewing chamber, palette strip, program, and note ledger; on the single `/` route capture both the default state and an open artwork. Inspect every capture at 100% for clipped type, horizontal overflow, accidental one-word wrapping, fixed or sticky navigation covering content, and any touch target smaller than 44px.
- Accessibility: focus is trapped and restored in the chamber, contrast passes, colors have text names, and reduced motion preserves every action.
- Motion: a screen capture shows the ring entrance, aperture dilation, artwork shared-title expansion, save insertion, and reduced-motion fallback.
- Visual: at 1440×900 the aperture occupies at least 55% of the first viewport, the title visibly crosses it, one artwork plate breaks the viewport edge, and no section reads as an equal-card gallery template.
