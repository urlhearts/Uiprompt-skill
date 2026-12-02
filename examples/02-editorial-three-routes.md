# Build Prompt: Serein — A Coastal Architecture Practice Drawn Through Weather

Implement a complete, runnable three-route architecture-practice website organized as a set of coastal survey drawings rather than a portfolio grid.
Use React 18, Vite, React Router 6, plain CSS, inline SVG, and self-hosted Fontsource fonts. All interface copy is in English.
This is a front-end demo: projects, drawings, field notes, and inquiries are local; shortlisted projects and inquiry drafts live in localStorage and nothing is sent to a server.
Do not substitute a masonry architecture gallery, a dark luxury-studio template, or any copied source asset.

## Mission

- Deliverable: three runnable routes at `/`, `/projects`, and `/studio`, plus local data modules, an SVG section-drawing system, a project shortlist, and a local inquiry composer.
- Primary job: understand the practice’s coastal design approach, inspect a project through its site section, and add it to a shortlist before drafting an inquiry.
- Audience: cultural institutions, private clients, and competition juries looking for a small architecture practice that works with tide, wind, and erosion.
- Interface language: English.
- Demo boundary: no server, file upload, email delivery, CRM, or real project availability. Shortlists and inquiry drafts are stored under `serein.shortlist.v1` and `serein.inquiry.v1`.
- Must preserve: every project must be represented by a drawn site section, not by a photograph or a generic card image.
- Must avoid: beige minimalism without a visual anchor, a full-width image carousel, or vague “sustainability” claims without a measurable site response.

## Brief

- One-sentence concept: architecture presented as a weather instrument, where each project is read through a sectional window cut into the coastline.
- Problem: architecture sites often show polished buildings while hiding the terrain, climate, and constraints that produced them.
- Success: a visitor can explain how one project responds to tide or wind, compare two projects by site condition, and save a shortlist locally.
- Tone: precise, calm, and material; survey notes, section labels, and short project narratives rather than manifesto language.
- Content inventory: 8 projects, 8 site-section drawings, 4 studio principles, 6 field notes, and 3 inquiry prompts.
- Assumptions: practice, people, projects, and locations are fictional; all drawings and copy are original.

## Stack

- Framework: React 18.3.1 with Vite 5.4.10 and `@vitejs/plugin-react` 4.3.4.
- Routing: `react-router-dom` 6.30.1; routes are `/`, `/projects`, and `/studio`, with `?project=<slug>` on the Projects route as the only deep-link state.
- Styling: `src/styles/serein.css` for tokens, typography, and shared drafting primitives, plus `src/styles/serein-responsive.css`; no Tailwind, no CSS-in-JS, no component library, no icon package.
- Dependencies and licenses: react and react-dom (MIT), react-router-dom (MIT), vite and @vitejs/plugin-react (MIT), `@fontsource/instrument-serif` (OFL-1.1), `@fontsource-variable/bricolage-grotesque` (OFL-1.1), and `@fontsource/ibm-plex-mono` (OFL-1.1).
- Setup: scaffold with `npm create vite@5 serein -- --template react`, install `react-router-dom` and the three Fontsource packages, then import their CSS once from `src/main.jsx`. Scripts stay `dev: vite`, `build: vite build`, and `preview: vite preview`.
- Build: `npm run build` emits static files to `dist/`; `npm run preview` serves them. No backend, CMS, map tile service, file upload, or email API.
- Runtime limits: no console errors or warnings, zero document-level horizontal overflow, initial JavaScript under 200 KB gzip, SVG sections generated locally at runtime, and no remote image, tile, or font request.

## Art Direction

### Visual Thesis

A large architectural section cut functions as the site’s recurring window: contour lines, sea level, and building masses are drawn in ink across warm drafting paper, while each route opens a different aperture onto the coast.

### Hero Money Shot

At 1440×900, an edge-to-edge coastal section drawing fills the viewport from x=0 to x=1440 and from the navigation line to the lower edge. A pale sky field occupies the upper 38%, a deep teal sea wedge cuts diagonally across the lower half, and a black ink building section sits at 64% width. Serein is set in Instrument Serif at 11.5vw across the horizon line, with the final letter cropped by the right edge. A narrow vellum panel on the left carries coordinates and tide time. One rust-red survey marker pulses at the building footing. On load, the 1.5px contour path draws from left to right over 1500ms with cubic-bezier(0.65, 0, 0.35, 1), then the sea wedge rises 18px as the pointer moves.

### Composition System

- Full-bleed / edge-breaking opening: the site section spans the entire viewport and the display title crosses both sky and water without a containing card.
- Asymmetric drafting spread: project metadata occupies columns 1–4, the section drawing occupies columns 5–12, and one annotation extends beyond the right edge.
- Sticky vertical register: the project index remains pinned as a narrow left column while project rows scroll at unequal heights.
- Diagonal split: the studio route divides purpose from process with a rising tide line and a vellum note column.
- Mobile recomposition: the section drawing becomes a portrait slice, the sticky index becomes a horizontal project ruler, and annotations stack directly beneath their leader lines.

### Palette

- Drafting paper `#EFE9D8` — default surface and body background; 12.6:1 with Deep ink.
- Deep ink `#17252A` — typography, section lines, and navigation; 12.6:1 on Drafting paper.
- Sea teal `#315F66` — section water and primary field; Chalk text reaches 6.4:1.
- Shallow water `#87AAA5` — secondary water bands and chart fills; pair with Deep ink.
- Moss `#5B6B4A` — landscape and success state; Chalk text meets 5.2:1.
- Survey rust `#C4573B` — active markers, shortlist state, and annotation leaders; use a 2px ink outline behind small text.
- Vellum `#F8F2E4` — overlays, project notes, and inquiry sheet; 13.2:1 with Deep ink.
- Storm `#0B1719` — footer, selected project state, and night-mode panels; 14.8:1 with Vellum.

### Typography

- Display: Instrument Serif, weight 400 and italic 400; clamp(4.8rem, 11.5vw, 10.8rem), line-height 0.82, tracking -0.035em, sentence case with occasional italic emphasis.
- Body: Bricolage Grotesque Variable, weights 380–600; 1rem–1.2rem, line-height 1.45, max measure 38ch, slight negative tracking only above 1.5rem.
- Meta: IBM Plex Mono, weights 400–500; 0.62–0.75rem, line-height 1.4, tracking 0.1em, uppercase for coordinates, drawing numbers, and dates; tabular numerals for areas and levels.
- Do not use condensed industrial type or faux blueprint fonts.

### Material & Lighting

- Radius: 0px on all drafting sheets and project plates; only circular survey markers and the tide gauge may be round.
- Border: 1px ink rules at 42% opacity, with 2px rules marking coordinate axes; vellum panels get a 1px chalk inner edge.
- Shadow: one hard 12px offset in sea teal behind selected project sheets; no blurry drop shadows.
- Texture: 6% paper fiber noise across the page and a faint 24px drafting grid visible only inside drawing fields.
- Opacity / blend: vellum panels use 92% opacity; contour layers use multiply blending; live text never sits in a multiply layer.
- Lighting rule: the section is treated like an architectural print under diffuse daylight, not a glossy render.

### Image & Art Plan

- Draw all eight project visuals as original inline SVG site sections with unique terrain, water, building mass, and annotation geometry; no photography or map tiles.
- Create one reusable SVG contour-field generator and one paper-fiber texture tile; vary seed, coastline profile, and building silhouette per project.
- Use self-hosted Fontsource packages for Instrument Serif, Bricolage Grotesque Variable, and IBM Plex Mono.
- If raster imagery is added later, it must be a consistent generated aerial model at 3:2 with no people, but the default build must not depend on it.
- Write `ASSETS.md` with every drawing, generated texture, font, source, license, aspect ratio, and alt text; forbid hotlinked images and copied plans.

## Content Model

- Content inventory: 8 projects, 8 site-section drawings, 4 studio principles, 6 field notes, and 3 inquiry prompts.

- Object: Project
  - id: stable slug such as `tidal-reading-room`
  - type: built or competition project
  - fields: title, location, year, typology, status, area_sqm, client, climate_condition, summary, section_id, palette_role
  - states: built, in-development, competition
  - relations: owns one SiteSection; referenced by FieldNote and ShortlistItem
  - samples:
    - `tidal-reading-room, Tidal Reading Room, Aldeburgh, 2025, cultural, built, 420 sqm, The Shore Library, North Sea surge, "A reading room raised on four fins so the highest tide passes beneath the archive.", section-tidal, sea`
    - `wind-cut-house, Wind-Cut House, Isle of Lewis, 2024, residential, in-development, 185 sqm, private client, Atlantic gale, "A low house folded around a sheltered court and a wind-shadow garden.", section-wind, moss`

- Object: SiteSection
  - id: stable slug such as `section-tidal`
  - type: original architectural section drawing
  - fields: project_id, drawing_number, scale, datum_level, tide_level, wind_vector, terrain_profile, annotation_ids, revision
  - states: concept, issued, revised
  - relations: belongs to one Project; cites FieldNote observations
  - samples:
    - `section-tidal, Section A–A, scale 1:200, datum +4.20 m, tide +5.80 m, wind southwest 14 m/s, four-fin terrain profile, five annotations, revision C`
    - `section-wind, Section B–B, scale 1:250, datum +18.00 m, tide not applicable, wind northwest 28 m/s, folded dune profile, four annotations, revision B`

- Object: StudioPrinciple
  - id: stable slug such as `measure-the-weather`
  - type: design principle
  - fields: number, title, statement, evidence, project_ids, drawing_symbol
  - states: current, archived
  - relations: references two Projects
  - samples:
    - `measure-the-weather, Measure the weather first, "Wind and tide are design clients with fixed briefs.", two sectional studies, tidal-reading-room and wind-cut-house, contour circle`
    - `build-a-shelter-not-a-screen, Build a shelter, not a screen, "Every view is shaped by the need to stand against something.", one section and one courtyard plan, wind-cut-house and salt-garden, half arc`

- Object: FieldNote
  - id: stable slug such as `surge-mark`
  - type: site observation
  - fields: title, project_id, date, observer, weather, body, measurement, drawing_ref
  - states: draft, published
  - relations: belongs to one Project and may support a StudioPrinciple
  - samples:
    - `surge-mark, The mark above the door, tidal-reading-room, 12 November 2025, Mara Venn, northeast gale, "The surge left a salt line 180 mm above the lower fin.", 5.92 m tide, section-tidal`
    - `wind-shadow, Where the garden stops, wind-cut-house, 03 March 2026, Ivo Lenz, northwest 26 m/s, "The court stays planted while the exposed dune loses its grass.", 3.8 m wind shadow, section-wind`

- Object: ShortlistItem
  - id: local project id plus timestamp
  - type: device-local project shortlist entry
  - fields: project_id, added_at, note, source_route
  - states: saved, removed
  - relations: references one Project
  - samples:
    - `tidal-reading-room-1720, tidal-reading-room, 02 December 2026, "Compare the four-fin foundation with the wind house.", projects`
    - `salt-garden-1845, salt-garden, 02 December 2026, "Useful precedent for the courtyard inquiry.", studio`

## Routes

1. Home — `/` — introduce the practice through one full coastal section and three selected projects — primary object: Project — primary action: enter the project index.
2. Projects — `/projects` — compare eight projects by climate condition and section — primary object: Project and SiteSection — primary action: filter, open a project sheet, and add it to the shortlist.
3. Studio — `/studio` — explain the practice’s four principles, people, field notes, and inquiry process — primary object: StudioPrinciple and FieldNote — primary action: draft a local inquiry.

Shared objects: Project, SiteSection, StudioPrinciple, FieldNote, ShortlistItem.
Navigation: persistent wordmark, Projects, Studio, and a shortlist count; project rows link to `?project=slug` on the Projects route.
Deep-link behavior: `?project=tidal-reading-room` opens that sheet; unknown slugs show a visible fallback and preserve the valid index.

## Page Contract

### Home (`/`)

1. **Coastal section opening** — the practice name, thesis, and one SiteSection.
   - Action: move the pointer to shift the sea layer and scroll into the practice statement.
   - Proof: the visitor sees a building section embedded in a real coastline profile.
   - Layout: a 100vh full-bleed section with a 72px navigation line; sky occupies the upper 38%, the sea wedge cuts diagonally through the lower half, and the section drawing spans the full width. Serein is set at 11.5vw Instrument Serif across the horizon with its last letter cropped by the right edge; a 280px vellum panel sits 64px from the left and 72px from the bottom, and one 14px rust marker sits at the building footing. On mobile the drawing becomes a 58vh portrait slice and the title drops to 18vw.
   - Motion: on load the 1.5px contour path draws left to right over 1500ms with cubic-bezier(0.65, 0, 0.35, 1); pointer movement lifts the sea wedge by 18px through one rAF loop; reduced motion draws the final section with no parallax.
2. **Practice statement** — one paragraph and three measured facts.
   - Action: follow the contour line into selected work.
   - Proof: the site names its working conditions and project count.
   - Layout: an asymmetric 4/8 split inside a 1640px container with 160px top and bottom padding; a 2px rust tide line runs behind the text from column 2 to column 12, the statement is 30px/1.42 with a 44ch measure, and three facts sit on a ruled row with 1px top borders, 12px labels, and 36px numerals. On mobile everything stacks into one column with the tide line behind the paragraph.
   - Motion: when 30% visible, the tide line scales from 0 to 1 over 900ms ease-out and the three facts rise 12px with an 80ms stagger over 500ms; reduced motion shows the final rule and facts immediately.
3. **Selected projects** — three Project rows with unequal section windows.
   - Action: open any project sheet.
   - Proof: each row shows location, year, typology, climate condition, and a distinct section silhouette.
   - Layout: three staggered rows at 4/8, 5/7, and 3/9 column ratios, each at least 260px tall with a 28px gap; the drawing uses an 8:5 viewBox and `object-fit: cover`, the text block occupies a 160px metadata column with four ruled facts, and the second drawing bleeds 72px past the right viewport edge. On mobile each row stacks title, metadata, then a 4:3 drawing.
   - Motion: the drawing reveals with a 520ms clip-path inset wipe from the left; hovering a row translates its drawing 8px and draws the project rule over 240ms; reduced motion reveals the full drawing instantly.
4. **Principles strip** — four StudioPrinciples as drawing annotations.
   - Action: hover a principle to highlight its leader line to a project.
   - Proof: each principle points to concrete built evidence.
   - Layout: a sticky band 120px below the navigation, 120px tall, with four unequal callouts at 22%, 26%, 24%, and 28% width; 64px numbered circles sit above the band, and hairline SVG leaders cross the gutter to a project name. On mobile the band becomes a horizontal scroll strip with scroll snap and 280px callouts.
   - Motion: entering view staggers the four callouts 70ms apart over 480ms; hovering draws the leader with stroke-dashoffset over 240ms; reduced motion shows all leaders fully drawn.
5. **Field-note excerpt and studio invitation** — two FieldNotes beside the studio story.
   - Action: read a note or go to Studio.
   - Proof: observations include date, weather, observer, and measurement.
   - Layout: a 6/6 split with 96px padding; two vellum note sheets overlap by 24px on a 320px stack, each with a 2px ink top rule, 13px meta, 18px body, and a rust measurement tag; a storm-ink footer panel rises 64px into the section behind the notes and holds the Studio link at 44px height. On mobile the notes stack in one column above the footer.
   - Motion: notes fan into place with a 24px rise and 4-degree rotation settle over 620ms; the storm panel translates up 64px over 700ms when 35% visible; reduced motion removes rotation and rise.

**Mobile recomposition (390×844):** the opening becomes a 58vh portrait drawing with an 18vw title and a compact vellum panel; the practice statement is one column; project rows stack title, four facts, then drawing; the sticky project index becomes a horizontal snap ruler; the principles strip becomes a horizontal scroll region; and field notes stack above a shallower footer. Every link, filter, drawing trigger, and sheet control stays at least 44px, and no section may create horizontal page scroll.

### Projects (`/projects`)

1. **Project index header** — eight projects and the current filter.
   - Action: filter by built, in-development, and competition.
   - Proof: count updates and each result retains its section drawing.
   - Layout: a 12-column header with a 220px sticky index at column 1, a 8vw Instrument Serif title across columns 3–9, and a 72px project count at the upper right; 96px vertical padding, 28px gutters, and a 1px rule under the count. On mobile the index collapses into a sticky top filter bar with 44px chips.
   - Motion: the count swaps with a 180ms vertical mask when a filter changes; the title enters with a 16px rise over 420ms; reduced motion swaps numbers and title instantly.
2. **Climate ledger** — four climate conditions with project counts.
   - Action: filter by surge, gale, salt, or drought.
   - Proof: the same project can be compared by its primary site stress.
   - Layout: a full-width ruled table with four 88px rows, a 220px condition column, a 72px oversized count, and a 1px hairline between rows; a 3px rust rule marks the active condition. On mobile the table becomes a horizontally scrollable local region with the condition column pinned.
   - Motion: the active row gains a 240ms rust rule draw; counts roll from 0 to value over 600ms on first view; reduced motion shows final counts and a static rule.
3. **Section rows** — eight projects as drafting sheets.
   - Action: open a project by title or drawing.
   - Proof: each row contains a unique SVG section and a four-field fact block.
   - Layout: eight rows alternating 5/7 and 7/5 column ratios, each at least 280px tall; drawings use a 16:10 crop, the fact block is a 200px ruled column, and every third row lets the drawing bleed 80px past the right edge. On mobile every row stacks title, drawing, then four facts, with 24px gaps.
   - Motion: each drawing clips in from its outer edge over 520ms when 25% visible; row hover moves the title 6px and reveals a survey leader over 200ms; reduced motion shows the drawing without a wipe.
4. **Project sheet** — selected Project in an expanded vellum overlay.
   - Action: read the full narrative, inspect annotations, save to the shortlist, and close.
   - Proof: drawing number, scale, datum, tide, wind, area, and status are visible.
   - Layout: a fixed inset-0 overlay at z-index 80 with an 8/4 split; the drawing field is an 8-column 16:10 crop with 48px padding, the vellum label sheet is 4 columns with 48px padding and overlaps the drawing by 48px, and the close control is a 44px square at the upper right. On mobile it becomes a full-screen sheet with the drawing at 46vh and the label below.
   - Motion: opening uses a 420ms clip-path wipe from the drawing edge and a shared title; closing reverses over 280ms; focus is trapped and restored; reduced motion opens and closes instantly.
5. **Shortlist tray** — saved projects.
   - Action: remove a saved project or open it again.
   - Proof: the tray count and entries persist after refresh.
   - Layout: a fixed drafting slip 420px wide at 32px from the bottom-right, collapsed to 64px and expanded to 360px, with a 1px ink border, hard 8px offset shadow, 16px rows, and 44px remove buttons. On mobile it becomes a bottom sheet with a drag handle and a 70vh maximum height.
   - Motion: the tray expands upward over 320ms with a spring-like easing; adding an item inserts it with a 240ms translate; reduced motion snaps the tray open and inserts rows instantly.

**Mobile recomposition (390×844):** the sticky left index becomes a top filter bar, the climate ledger scrolls horizontally with a pinned condition column, all project rows stack drawing-first, the project sheet becomes a full-screen bottom sheet, and the shortlist tray becomes a 70vh bottom sheet. The mobile route must not shrink the desktop ledger into unreadable columns; it may scroll locally but never widen the document.

### Studio (`/studio`)

1. **Studio opening** — practice story and a portrait-scale section detail.
   - Action: scroll from the story into the working method.
   - Proof: the page states where the practice works and how weather shapes the process.
   - Layout: a 7/5 split at 100vh; the story occupies columns 1–7 with 32px body text and a 740px measure, the image field occupies columns 8–12 as a 4:5 crop with an ink overlay, and a single 18px rust survey marker sits at 62% height. On mobile the image becomes a 46vh banner above the story.
   - Motion: the image mask opens from 0 to 1 over 600ms with cubic-bezier(0.65, 0, 0.35, 1); the rust marker drops 16px and settles over 420ms; reduced motion shows the final crop and marker.
2. **Four principles** — StudioPrinciple records with evidence links.
   - Action: select a principle to highlight its project references.
   - Proof: each principle includes a statement and two named projects.
   - Layout: a diagonal stack with four 72px numbered nodes stepping 48px to the right, each with a 240px statement block and a 1px leader that crosses the gutter to two project names; the stack spans 8 columns with 120px vertical gaps. On mobile the diagonal becomes a vertical ordered list with leaders removed.
   - Motion: selecting a principle draws its leader over 260ms and dims the other three to 45% over 180ms; entering view staggers nodes 80ms; reduced motion changes only text weight and keeps all leaders visible.
3. **People and roles** — six practice members as drafting initials.
   - Action: read role, focus, and years with the practice.
   - Proof: names, roles, and project responsibilities are specific.
   - Layout: a ruled register of six rows at 96px height with a 64px initials column, a 240px name column, a 200px role column, and a flexible focus column; 1px hairlines separate rows and no portraits are used. On mobile each row becomes a two-line block with initials at 40px.
   - Motion: rows reveal with a 40ms stagger and no translate, only opacity over 360ms; hover shifts the name 4px over 160ms; reduced motion removes both.
4. **Field notes** — six observations with measurements.
   - Action: filter by project and expand one note.
   - Proof: date, observer, weather, measurement, and drawing reference remain visible.
   - Layout: a vertical 2px ink spine at column 4 with six vellum sheets alternating 40px left and right offsets; each sheet is 420px wide, 1px bordered, with a 13px meta row and 18px body; expansion adds 120px of measurement detail. On mobile the spine moves to the left edge and all sheets become full width.
   - Motion: expanding a note grows its sheet over 280ms and draws a rust measurement underline over 220ms; reduced motion expands instantly with no underline draw.
5. **Inquiry desk** — name, organization, project type, site condition, and message.
   - Action: complete required fields, review the local confirmation, and reset the draft.
   - Proof: the UI says the inquiry was saved locally and was not sent.
   - Layout: a 5/7 split with 96px padding; the instruction column is 32px text with a 40ch measure, the form is a 1px ruled sheet with 44px fields, 16px labels, and a full-width 48px submit; success rotates a 120px stamped receipt 4 degrees over the form corner. On mobile the split stacks and the form fields stay full width.
   - Motion: invalid fields shake 4px over 180ms ease-in-out; success stamps the receipt with a scale from 1.2 to 1 over 320ms; reduced motion replaces the shake and stamp with an instant border and status message.

**Mobile recomposition (390×844):** the opening stacks as image then story, the diagonal principles become a vertical list, the people register becomes two-line rows, field notes move to a left spine with full-width sheets, and the inquiry desk becomes a single column with a sticky local-save notice. Filters, sheet controls, and form actions remain at least 44px, and no note sheet may overflow the viewport.

## Visual System

- CSS tokens: `--paper`, `--ink`, `--sea`, `--shallow`, `--moss`, `--rust`, `--vellum`, `--storm`, `--tide-progress`, `--draw-progress`.
- Layout & grid: 12 columns, 28px gutters, 1640px max width, 64px desktop gutter, 18px mobile gutter; drawing fields are full-bleed.
- Type scale: display clamp(4.5rem, 11.5vw, 10.8rem), body clamp(0.98rem, 1.14vw, 1.2rem), meta 10–12px.
- Structural break: contours and leader lines cross section boundaries; the hero water wedge extends under the navigation; one project drawing exits the viewport edge on every wide composition.
- Surface and shape: square drafting sheets, 1px rules, vellum overlays, hard-offset shadows, paper noise, no rounded cards or glass surfaces.
- Imagery: eight original inline SVG sections, one contour generator, one paper texture, no photographs.
- Signature compositions: horizon title over section; asymmetric project ledger; vellum label sheet overlapping a drawing.
- Anti-pattern: no equal three-column project cards, no full-screen photo carousel, no beige page with a single rust accent and no drawn content.

### Motion & Animation

- Signature motion: the site-section contour path draws from left to right as the drawing enters view; stroke-dashoffset animates over 1400ms with cubic-bezier(0.65, 0, 0.35, 1), while the water polygon rises 22px with an 1800ms ease-out.
- Entrance choreography: paper field appears first, contour draws at 120ms, title reveals by 400ms, metadata staggers by 80ms, and the rust marker pulses once at 1000ms.
- Scroll-linked behavior: `--tide-progress` maps the first two viewports to the height of an ink tide line; section drawings start when 30% visible and never scrub continuously.
- Micro-interactions: project rows shift their drawing 8px on hover and reveal a survey leader over 240ms; filter chips use a 160ms underline draw.
- State and route transitions: project sheets expand from the selected drawing with a 420ms clip-path wipe; the shortlist tray uses a 320ms spring-like translate; route changes use a 240ms paper wipe with a CSS fallback.
- Timing and performance budget: at most six simultaneous animated elements, no continuous SVG path recalculation, transform/stroke/animation only, and Canvas is not required.
- Reduced motion: contour paths render fully, water is static, parallax and route wipes are removed, and all project sheets open instantly.

## Interaction & States

- Filtering: project type and climate filters combine; zero results show “No projects match those site conditions. Clear one filter.” with an action.
- Project sheet: opens from a title or drawing, updates `?project=`, traps focus, and restores it to the source row.
- Shortlist: save and remove actions update the count, announce “Saved Tidal Reading Room to your shortlist.”, and persist under `serein.shortlist.v1`.
- Inquiry form: requires name, email, project type, and message; success says “Inquiry draft saved on this device. Nothing was sent.” and offers a reset.
- Error association: invalid fields receive aria-invalid and linked descriptions; unknown query values preserve a route-level fallback.
- Loading: no fake network states; content is synchronous and local.

## Responsive & Accessibility

- Desktop reference: `1440×900`.
- Mobile reference: `390×844`.
- Mobile reorder: title, portrait section, practice statement, selected projects, principles, field note, studio link; project index becomes a horizontal ruler.
- Touch targets: at least 44px for filters, project rows, sheet close, shortlist controls, note expanders, and form actions.
- Semantics: header, nav, main, section headings, figure/figcaption for drawings, table semantics for the climate ledger, dialog semantics for project sheets.
- Accessible names: each drawing has a descriptive figure caption naming project and view; save controls include project title; filters announce result counts.
- Focus-visible: 3px moss ring with 2px paper offset; selected project rows also gain a 2px ink underline.
- Contrast: body copy meets 4.5:1; rust labels include an ink backing or outline; state is never communicated by color alone.
- Error and status: inquiry errors use aria-describedby; shortlist and filter updates use role status without stealing focus.
- Reduced motion: contour, tide, hover travel, route wipe, and tray transitions all have static equivalents.

## Technical Contract

- File map (use these exact paths): `src/main.jsx` bootstraps React and imports the Fontsource CSS; `src/App.jsx` owns the router and persistent header; `src/pages/serein/Home.jsx`, `src/pages/serein/Projects.jsx`, and `src/pages/serein/Studio.jsx` are one file per route.
- Components: `src/components/SiteHeader.jsx`, `SectionDrawing.jsx`, `ProjectRow.jsx`, `ClimateLedger.jsx`, `ProjectSheet.jsx`, `ShortlistTray.jsx`, `PrincipleStack.jsx`, `FieldNoteSpine.jsx`, and `InquirySheet.jsx`; no page may inline a component that another route reuses.
- Data and state: `src/data/serein.js` holds every visible record and sample string; `src/lib/sereinStorage.js` owns `serein.shortlist.v1` and `serein.inquiry.v1`; `src/lib/contours.js` generates section geometry; `src/lib/sereinMotion.js` owns observers and path-draw helpers.
- Styles and assets: `src/styles/serein.css` for tokens and shared drafting primitives, `src/styles/serein-responsive.css` for breakpoints, and `public/art/` for the section SVGs, contour field, grain, optional aerial, and favicon. No CSS or asset lives outside these paths.
- Stack and licenses: React 18.3.1, React DOM 18.3.1, React Router 6.30.1, Vite 5.4.10 (all MIT), `@fontsource/instrument-serif`, `@fontsource-variable/bricolage-grotesque`, and `@fontsource/ibm-plex-mono` (all OFL-1.1).
- Motion implementation: CSS transitions, one IntersectionObserver, one rAF scroll controller, and the Web Animations API for SVG stroke-dashoffset; no animation library.
- Build command and output: `npm run build` emits `dist/`; `npm run preview` serves it. No backend or external API.
- Runtime limits: no console errors, no page-level horizontal overflow, bundle under 360 KB gzip, and no more than six concurrent animated elements.

## Assets

- `public/art/sections/section-tidal.svg` through `section-salt.svg` — eight original architectural section drawings, each `viewBox="0 0 1600 1000"`, 8:5, `object-fit: cover` with `object-position: 50% 62%` so the ground line stays visible; ink contours, sea polygons, building masses, and leader annotations; alt text names the project, drawing number, scale, and primary climate condition; original CC0 artwork; used in the home opening, project rows, and project sheets.
- `public/art/contour-field.svg` — original 2000×1200 contour generator output, 5:3, edge-to-edge crop with `object-position: 50% 50%`; 1.5px ink paths at four elevations; decorative with `aria-hidden="true"`; CC0; used behind the practice statement and the footer tide rise.
- `public/art/paper-grain.svg` — original 512×512 seamless paper-fibre tile, tiled at 512px and multiplied at 9% opacity, no crop; decorative with `aria-hidden="true"`; CC0; used on drafting-paper surfaces only.
- `public/art/optional-aerial.webp` — optional generated aerial study, 1536×1024, 3:2, `object-fit: cover` with `object-position: 50% 55%`, no people and consistent coastal geometry; alt text describes the site and tide line; generated for this prompt and released CC0; used only on the Studio opening when the local file exists, with the SVG section as the committed fallback.
- `public/art/favicon.svg` — original 64×64 survey-marker mark, 1:1, no crop, alt not applicable; CC0; used in the browser tab.
- Fonts: Instrument Serif 400, Bricolage Grotesque Variable 400–700, and IBM Plex Mono 400–500, self-hosted from Fontsource under OFL-1.1; no remote font CDN. Declare each face in `src/styles/serein.css` with `font-display: swap`.
- Icons: 14px inline SVG arrows, plus/minus marks, and survey crosses drawn from original geometry with `currentColor`; adjacent text supplies the accessible name.

## Don'ts

- No backend, file upload, email sending, CRM, or project availability API: all inquiries are local drafts.
- Do not fake a sent inquiry, a booked consultation, or a planning approval.
- Do not copy any source template copy, brand, assets, palette, font, icon, code, or complete layout.
- Do not turn the site into an equal-card architecture portfolio or a full-screen photo carousel.
- Do not use stock coastal photography, Google Maps, or a generic blueprint background.
- Do not state sustainability outcomes without a visible site measurement.
- Do not animate every section with the same fade or float.
- Do not create page-level horizontal overflow on mobile.
- Do not omit `prefers-reduced-motion`, focus states, or the local-only inquiry explanation.
- Do not leave unfinished markers or placeholder copy.

## Acceptance

- Build: `npm run build` exits 0 and emits `dist/`.
- Task: open Projects, filter to built work, open “Tidal Reading Room,” save it to the shortlist, go to Studio, and save an inquiry draft.
- Content: render 8 projects, 8 sections, 4 principles, 6 field notes, and 3 inquiry prompts from local data.
- Routes: Home, Projects, and Studio each render 5 substantive sections and keep the same drawing language.
- States: empty filter, unknown project, selected sheet, saved shortlist, removed shortlist, valid inquiry draft, and invalid form are reachable and recoverable.
- Keyboard: navigation, filters, project selection, sheet close, shortlist, field-note expansion, and inquiry submission work without a pointer.
- Visual evidence: capture `1440×900` and `390×844` screenshots for every route, plus the project sheet and shortlist tray; inspect every capture at 100% for clipped drawings, horizontal overflow, accidental one-word wrapping, fixed or sticky navigation covering content, and touch targets under 44px.
- Accessibility: drawings have complete alt descriptions, the climate ledger has table semantics, focus is trapped and restored, and reduced motion preserves all actions.
- Motion: a screen capture shows the contour draw, water rise, project clip reveal, shortlist insertion, route paper wipe, and reduced-motion fallback.
- Visual: verify the opening section fills the viewport, the title crosses the horizon, at least one drawing bleeds off-screen, and no route reads as a rounded-card portfolio.
