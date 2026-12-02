# Build Prompt: Signal Room — Independent Podcast Production Desk

Implement a complete, runnable five-route podcast production workspace that moves an episode from idea to scheduled release.
Use React 18, Vite, React Router, and Tailwind CSS. All interface copy is in English.
This is a front-end demo: episodes, tasks, guests, show notes, assets, and releases are local data; workspace changes live in localStorage and nothing is sent to a server or publishing platform.
Do not turn the product into a generic admin dashboard, an equal-card KPI wall, or a copy of any source template.

## Mission

- Deliverable: five runnable routes at `/`, `/episodes`, `/episodes/:id`, `/guests`, and `/calendar`, plus local data, a workspace store, a readiness engine, and a motion layer.
- Primary job: move one episode from “Editing” to “Ready,” then schedule its release on the calendar.
- Audience: a two-to-four-person independent podcast team with no dedicated project manager and no enterprise tooling.
- Demo boundary: no account, upload, transcription, calendar sync, platform API, payment, or email; every change stays in localStorage.
- Must preserve: every episode shows its next unfinished step and owner.
- Must avoid: empty sidebar modules, identical metrics, a fake publish button, or a board that hides episode content.

## Brief

- One-sentence concept: a studio signal rail that shows where each episode is stuck and what must happen next before release.
- Problem: small podcast teams coordinate through chat threads, so guest confirmations, edit notes, and release checks fall out of sequence.
- Success: a producer completes a blocked episode’s readiness tasks, marks it Ready, and schedules it with a platform checklist.
- Tone: a control-room run sheet — short labels, precise verbs, timecodes, and no motivational filler.
- Content inventory: 8 episodes, 24 tasks, 5 guests, 8 releases, 6 show-note chapters, and 10 assets.
- Assumptions: all shows, people, episodes, and dates are fictional.

## Stack

- Framework: React 18.3.1 with Vite 5.4.10, `@vitejs/plugin-react` 4.3.4, and `react-router-dom` 6.30.1.
- Styling: Tailwind CSS 3.4.17 with PostCSS 8.4.49 and Autoprefixer 10.4.20, plus CSS custom properties for the palette, dial geometry, and motion tokens.
- Dependencies and licenses: react and react-dom (MIT), react-router-dom (MIT), vite and @vitejs/plugin-react (MIT), tailwindcss, postcss, and autoprefixer (MIT), `@fontsource-variable/bricolage-grotesque` (OFL-1.1), `@fontsource-variable/dm-sans` (OFL-1.1), and `@fontsource/ibm-plex-mono` (OFL-1.1).
- Setup: scaffold with `npm create vite@5 signal-room -- --template react`; add React Router, Tailwind 3.4, and the Fontsource packages; import their CSS and `src/styles/index.css` in `src/main.jsx`.
- Build: `npm run build` emits static files to `dist/`; `npm run preview` serves them.
- Runtime: no console errors, zero document-level overflow, JavaScript under 220 KB gzip, and max six concurrent animations.

## Art Direction

### Visual Thesis

A physical broadcast-tuning console drives the interface: an oversized analog dial, calibrated scale, phosphor waveform, and moving needle turn production status into a frequency the team can tune, so the workspace feels like a working radio studio rather than a software admin panel.

### Hero Money Shot

At 1440×900, a 690px circular tuning dial fills 64% of the viewport and is cropped 48px by the lower edge. Its Storm-black face carries 180 engraved ticks, amber station labels, a phosphor arc for the current production band, and a vermilion needle at EP 08. SIGNAL ROOM spans the dial at 12vw in Bricolage Grotesque, the final M vanishing behind the needle housing. Eight episode tabs orbit the rim; the next task and owner sit on a mono readout below; a tape ruler lists the routes. On load, the needle sweeps to EP 08 over 1100ms with cubic-bezier(0.22, 1, 0.36, 1) as the waveform draws.

### Composition System

- Full-bleed, edge-breaking opening: the dial exceeds its grid cell and crops at the bottom and right while route labels sit outside it.
- Asymmetric desk: a narrow signal rail uses columns 1–3, the dial or current episode uses 4–12, and the readiness readout overlaps the boundary.
- Ruled tape strip: states move across unequal blocks, never six equal kanban columns.
- Sticky split: episode detail pins the waveform and next-task panel while notes and assets scroll.
- Mobile recomposition: the dial becomes a half-circle tuner, routes become a bottom console bar, and the tape strip becomes a vertical run sheet.

### Palette

- Studio black `#080B0F` — primary background and dial face; 17.4:1 with Paper.
- Paper `#E9E4D7` — reading surface and primary text on dark; 15.6:1 with Studio black.
- Phosphor `#E8FF6A` — ready state, waveform, and active tuning arc; pair with Studio black for 16.2:1.
- Amber `#FFB000` — in-progress and warning states; use black text on amber, never white.
- Signal red `#FF5A44` — blocked state and recording light; pair with Paper or Studio black and always add a text label.
- Meter blue `#5777FF` — informational links and scheduled state; 5.4:1 with Paper.
- Steel `#6D7A80` — secondary lines and inactive controls; do not use for body text below 18px.
- Tape cream `#F5D99A` — guest call sheets and calendar paper; 12.8:1 with Studio black.

### Typography

- Display: Bricolage Grotesque Variable, weights 600–800; clamp(3.8rem, 11.5vw, 10rem), line-height 0.82, tracking -0.045em, uppercase for SIGNAL ROOM and episode numbers only.
- Body: DM Sans Variable, weights 400–600; 0.96–1.15rem, line-height 1.42, max measure 42ch; labels remain sentence case for readability.
- Meta: IBM Plex Mono, weights 400–600; 0.62–0.78rem, line-height 1.35, tracking 0.1em, uppercase for station labels, timecodes, owners, and tabular status values.
- Do not use a rounded SaaS sans for metadata or place long copy inside the dial.

### Material & Lighting

- Radius: circular dial and meters, 3px episode tickets, 0–2px panels; never a 16px card radius.
- Border: 1px steel rules at 40%; active controls add a 2px phosphor line and 1px black inner rim.
- Shadow: hard 8px black offsets on paper call sheets; amber bloom only inside the active dial arc.
- Texture: 4% scanlines on dark surfaces, punched tape holes, paper grain on cream sheets; no overlay behind text.
- Lighting: a backlit dark studio console with one amber task lamp and phosphor indicators as the only glows.

### Image & Art Plan

- Use inline SVG for the tuning dial, tick marks, waveforms, tape rulers, and status glyphs; use CSS for scanlines and paper grain.
- Generate guest portraits as original geometric broadcast silhouettes inside circular call cards; do not use photographs.
- Self-host Fontsource packages for Bricolage Grotesque Variable, DM Sans Variable, and IBM Plex Mono; no remote font requests.
- Keep every asset local and code-generated; no audio files, stock studio photography, platform logos, or copied icon sets.
- Write `ASSETS.md` with each SVG, texture, font family, source, license, alt text, and intended route; forbid remote image hotlinks.

## Content Model

- Content inventory: 8 episodes, 24 tasks, 5 guests, 8 releases, 6 show-note chapters, and 10 assets.
- Object: Episode
  - id: stable slug such as `ep-08-night-radio`
  - type: podcast episode
  - fields: number, title, status, host, duration_minutes, record_date, publish_target, guest_ids, summary
  - states: idea, recording, editing, ready, scheduled, published
  - relations: owns many Task, ShowNote, and Asset records; references Guest and Release
  - samples:
    - `ep-08-night-radio, 08, "Night Radio in a Sleeping City", editing, Lena Ortiz, 42 minutes, 28 August 2026, 19 September 2026, guest-03, "A late-night walk through the sounds that keep a city awake."`
    - `ep-09-second-shift, 09, "The Second Shift", recording, Lena Ortiz, 38 minutes, 04 September 2026, 03 October 2026, guest-05, "What work sounds like after everyone else goes home."`
- Object: Task
  - id: stable task slug
  - type: production checklist item
  - fields: episode_id, title, category, owner, due_date, priority, completed, blocker_note
  - states: queued, in-progress, done, blocked
  - relations: belongs to one Episode; may reference an Asset
  - samples:
    - `ep-08-cut-cold-open, "Cut the cold open to 35 seconds", edit, Mina, 12 September 2026, high, false, "Waiting on the clean guest track."`
    - `ep-08-confirm-guest, "Confirm guest arrival time", guest, Ivo, 10 September 2026, medium, true, ""`
- Object: Guest
  - id: stable slug such as `guest-03`
  - type: interview guest
  - fields: name, role, short_bio, timezone, confirmation_state, episode_ids, contact_note
  - states: invited, confirmed, recorded, declined
  - relations: appears in one or more Episode records
  - samples:
    - `guest-03, Nia Calder, urban sound researcher, "Maps the sounds of late-night transit.", Europe/London, confirmed, ep-08, "Prefers a 20-minute tech check."`
    - `guest-05, Theo Marsh, shift-work sociologist, "Studies how schedules reshape belonging.", America/New_York, invited, ep-09, "Best reached after 14:00 local time."`
- Object: Release
  - id: episode id plus platform
  - type: scheduled distribution record
  - fields: episode_id, platform, release_at, status, canonical_url, checklist_complete, owner
  - states: draft, scheduled, live, pulled
  - relations: belongs to one Episode; each Episode may have multiple Release records
  - samples:
    - `ep-08-spotify, Spotify, 19 September 2026 06:00, draft, "https://example.test/signal-room/ep-08", false, Mina`
    - `ep-08-apple, Apple Podcasts, 19 September 2026 06:00, draft, "https://example.test/signal-room/ep-08", false, Ivo`
- Object: ShowNote
  - id: episode id plus chapter index
  - type: timed chapter and source note
  - fields: episode_id, chapter_title, start_seconds, summary, source_links, status, owner
  - states: draft, reviewed, approved
  - relations: belongs to one Episode; may cite a Guest
  - samples:
    - `ep-08-chapter-02, "The 2 a.m. bus", 412, "Nia explains why an empty bus still carries a social rhythm.", two source links, reviewed, Mina`
    - `ep-08-chapter-05, "What the city hears", 2210, "A montage of crossing signals, vents, and late deliveries.", one source link, draft, Ivo`
- Object: Asset
  - id: stable file slug
  - type: production file record
  - fields: episode_id, kind, filename, duration_seconds, size_mb, license, status, owner
  - states: missing, uploaded-local, approved
  - relations: belongs to one Episode and may support a Task or ShowNote
  - samples:
    - `ep-08-cold-open, audio, night-radio-cold-open-v3.wav, 35 seconds, 18.4 MB, original recording, approved, Mina`
    - `ep-08-cover, image, night-radio-cover.png, 0 seconds, 1.8 MB, original illustration, uploaded-local, Ivo`

## Routes

1. `/` Studio Overview — current production signal, blocked work, guest confirmations, and next release; select the most urgent episode.
2. `/episodes` Episode Board — compare all eight episodes by state; filter and move one to its next legitimate state.
3. `/episodes/:id` Episode Detail — readiness checklist, show notes, guest handoff, assets, and publish gate for one episode.
4. `/guests` Guest Desk — profiles, linked episodes, confirmations, and local contact notes; confirm a guest across every reference.
5. `/calendar` Release Calendar — schedule or reschedule releases across platforms with a keyboard alternative.

Shared objects: Episode, Task, Guest, Release, ShowNote, and Asset. A slim signal rail links all routes.
Deep links: `/episodes?status=editing&owner=Mina`, `/episodes/:id?tab=notes`, `/calendar?release=ep-08-spotify`; invalid ids show recoverable not-found panels.

## Page Contract

### Studio Overview (`/`)

1. **Studio pulse** — a weekly statement built from the eight Episode records, not generic metrics.
   - Action: open the most urgent episode or jump to blocked work.
   - Proof: the page names the current bottleneck and its owner.
   - Layout: a 12-column header with 120px top padding; a 64px sentence spans columns 1–9 at a 24ch measure, three counts hang from a 2px full-bleed signal rail 96px below, and the rail crosses the section edge. On mobile the sentence drops to 28px above a vertical rail.
   - Motion: at 35% visible, the sentence mask-reveals over 480ms and the rail draws over 520ms ease-out; reduced motion shows both final states.
2. **Production rail** — all eight episodes arranged by state along the rail.
   - Action: select an episode node or use arrow keys.
   - Proof: each node shows number, title, owner, and the next unfinished task.
   - Layout: eight 152px node cards on a 2px rail with 72px gaps; state labels stick 96px below the header, and the active node is 8px taller. On mobile it becomes a vertical 88px row list with sticky state labels.
   - Motion: selecting a node scales it to 1.05 over 180ms and moves the amber ring 240ms; reduced motion changes border only.
3. **Blocked queue** — Task records marked blocked or overdue, sorted by due date.
   - Action: open the task's episode or resolve the blocker.
   - Proof: each row states owner, blocker note, and next action.
   - Layout: a 7/5 split with 64px run-sheet rows, a 3px signal-red cue line, variable blocker heights, and 28px owner tags; the right column is a 240px legend. On mobile the legend becomes a filter row.
   - Motion: resolving a blocker draws a 260ms phosphor strike, then collapses the row over 180ms; reduced motion swaps state instantly.
4. **Guest handoff** — guests invited or confirmed for the next three episodes.
   - Action: open a Guest record or confirm locally.
   - Proof: the strip shows timezone, state, and linked episode.
   - Layout: a 12-column call sheet with three four-column guest blocks, 24px gaps, 128px height, a 48px avatar, and 1px steel rules. On mobile the blocks stack as 96px call slips.
   - Motion: confirming sweeps amber across the block over 420ms; hovering lifts the state label 2px over 140ms; reduced motion removes both.
5. **Next release** — the nearest Release with platform checklist and canonical-link readiness.
   - Action: open the calendar entry or complete a checklist item.
   - Proof: the slip states date, time, platforms, and readiness.
   - Layout: an 8-column date slip at least 240px tall, clipped 24px into the rail; date numerals are 72px, platform checks form a three-column row, and the footer holds a 44px action. On mobile the platform row scrolls locally.
   - Motion: incomplete checks pulse once for 500ms on entry; completion fills the box over 180ms; reduced motion uses a static warning icon.
6. **Recent handoffs** — the last five completed Task records and status changes.
   - Action: filter by owner or open the source episode.
   - Proof: each entry shows what changed, who changed it, and when.
   - Layout: a 5/7 ledger with 56px rows and an 88px timecode gutter; action text fills five columns and owner plus episode fill seven, separated by hairlines. On mobile the timecode moves above each 64px row.
   - Motion: new entries slide 12px over 240ms and timecodes fade over 180ms; reduced motion inserts rows without movement.

**Mobile recomposition (390×844):** the dial becomes a half-circle tuner, routes become a fixed bottom bar, rails run vertically, rows stack, and release platforms scroll locally; controls stay 44px and charts never widen the document.

### Episode Board (`/episodes`)

1. **Board header** — total episode count, active filters, and production week.
   - Action: clear filters or switch between all episodes and my tasks.
   - Proof: the visible count updates with the active filter.
   - Layout: a 12-column header with 96px padding; an 8vw count spans columns 1–5, the week sits in 6–8, and 44px filter chips fill 9–12. On mobile the count becomes 18vw and chips scroll horizontally.
   - Motion: the count swaps with a 180ms vertical mask; selected chips slide 6px over 140ms; reduced motion swaps instantly.
2. **Filter bar** — status, owner, guest, and due-window filters.
   - Action: combine filters or reset them.
   - Proof: result count and board columns update immediately.
   - Layout: a sticky 64px bar below the header with a 44px reset control, 32px removable tokens, 12px gaps, and a 1px bottom rule. On mobile reset stays pinned while tokens scroll horizontally.
   - Motion: adding a token expands it over 160ms; reset fades tokens over 120ms; reduced motion removes both.
3. **State lanes** — six lanes from Idea through Published, containing Episode objects.
   - Action: select an episode or drag it to the next legitimate state.
   - Proof: invalid moves state a reason; valid moves update status and history.
   - Layout: six 280–320px lanes with 20px gaps and 40px headers; episode strips vary from 96px to 168px with a 3px state edge, and the lane region scrolls horizontally. On mobile lanes become a vertical run sheet with sticky state headers.
   - Motion: valid moves use a 380ms FLIP; invalid moves spring back over 220ms with a red edge flash; reduced motion reorders instantly.
4. **Episode strip** — selected episode number, title, owner, due date, guest, and readiness.
   - Action: open detail, advance state, or assign the next task.
   - Proof: readiness changes when a task is completed.
   - Layout: a 520px inline drawer below the lanes; the strip is 96px tall with a 72px number, 240px title column, and a readiness meter at the right. On mobile it becomes a bottom sheet above the fixed route bar.
   - Motion: the drawer slides 24px and fades its content over 240ms; the meter updates over 320ms; reduced motion opens instantly.
5. **Filtered empty state** — shown when no episode matches the current filters.
   - Action: clear one filter or reset all.
   - Proof: the panel names the filters that produced zero results.
   - Layout: a centered 480px panel with a 2px top rule, 32px explanation, and two stacked 44px buttons with 12px gaps. On mobile it becomes full width with 24px side padding.
   - Motion: the panel fades and rises 12px over 220ms on filter change; reduced motion fades only.

**Mobile recomposition (390×844):** the header stacks above a scrolling filter row, lanes become a vertical run sheet with sticky labels, the selection becomes a bottom sheet, and empty states fill the width.

### Episode Detail (`/episodes/:id`)

1. **Episode masthead** — number, title, summary, host, guest, duration, and current status.
   - Action: move to readiness, notes, guest, assets, or publish gate.
   - Proof: the page states the next unfinished task and owner.
   - Layout: a 7/5 split with 120px padding; a 12vw number occupies columns 1–3, title and summary span 4–7, and an 88px status spine holds the next task in a 240px mono readout. On mobile the number becomes 28vw and the spine becomes a top strip.
   - Motion: the number wipes in over 420ms and the spine fills over 520ms; reduced motion shows final states.
2. **Readiness checklist** — Task records grouped by edit, guest, notes, assets, and publish.
   - Action: complete, reopen, or block a task.
   - Proof: the readiness meter and next-step sentence update.
   - Layout: a 7/5 split with 56px checklist rows and a 240px right gutter for owner and due date; five groups use 32px headings, and the meter sticks 96px below the header. On mobile the gutter moves under each row.
   - Motion: completing a task draws its check over 180ms and advances the meter over 240ms; reduced motion changes state without drawing.
3. **Show-note timeline** — ShowNote chapters ordered by `start_seconds`.
   - Action: edit a chapter title, summary, or review state.
   - Proof: chapters stay in timecode order and need a summary to approve.
   - Layout: a 72px timecode rail in column 1, summary blocks across columns 4–9 at variable heights, and review controls in 10–12; a 2px vertical rule connects chapters. On mobile timecodes sit above summaries.
   - Motion: expanding a chapter grows its summary over 240ms and draws the rule over 180ms; reduced motion expands instantly.
4. **Guest handoff** — the linked Guest record and confirmation state.
   - Action: mark invited, confirmed, or recorded; edit the local note.
   - Proof: the guest state and every linked episode update together.
   - Layout: a 320px call-sheet panel with a 96px avatar, 24px name, 13px timezone row, 44px state control, and a ruled 120px contact note. On mobile it becomes a full-width card.
   - Motion: state changes sweep an amber underline over 220ms; reduced motion changes label and underline instantly.
5. **Asset ledger** — Asset records with kind, duration, size, license, owner, and status.
   - Action: mark local upload, approve, or flag missing.
   - Proof: the publish gate stays blocked until required assets are approved.
   - Layout: a six-column table with a 64px type gutter, 72px name, 88px duration and size, and 120px status; rows are 56px with 1px rules. On mobile assets become stacked 80px cards.
   - Motion: approving fills the status chip over 180ms; missing assets pulse once for 400ms; reduced motion uses a static icon.
6. **Publish gate** — the combined readiness result for the episode.
   - Action: mark ready when tasks, notes, guest, and assets all pass.
   - Proof: the gate lists every unmet condition and never fakes a live publish.
   - Layout: a full-width gate under a 4px cue line with 64px padding, a two-column unmet-condition list, and a 48px primary action at the right; minimum height is 280px. On mobile conditions stack and the action fills the width.
   - Motion: the final condition draws the cue line green over 700ms and lifts the gate 4px; reduced motion shows the green line.

**Mobile recomposition (390×844):** the number reaches 28vw, the spine becomes a top strip, checklist gutters drop below rows, timecodes precede summaries, the guest card fills the width, assets stack, and the publish gate uses a full-width action.

### Guest Desk (`/guests`)

1. **Guest roster** — all five Guest records with state and next linked episode.
   - Action: select a guest or filter by confirmation state.
   - Proof: the roster shows timezone, role, and next recording date.
   - Layout: a 320px sticky roster rail with five 88px rows, 40px initials avatars, 1px rules, and a 3px phosphor edge on the active row. On mobile it becomes a horizontal chip rail.
   - Motion: selection moves the edge over 180ms and crossfades the profile over 240ms; reduced motion swaps instantly.
2. **Guest profile** — selected guest's bio, timezone, contact note, and state.
   - Action: edit the local note or change confirmation state.
   - Proof: changes appear in linked episodes immediately.
   - Layout: a 7/5 split with 64px padding; the bio is 32px/1.45 across seven columns, and a 240px state column holds timezone, state, and a 44px control. On mobile the state column becomes a ruled strip below.
   - Motion: the profile title wipes in over 320ms on guest change; the state control nudges 2px over 120ms; reduced motion removes both.
3. **Linked episodes** — every Episode that references the guest.
   - Action: open an episode, change its status, or inspect its guest task.
   - Proof: guest and episode views agree on confirmation and recording.
   - Layout: 72px dated rows with a 120px date column, 320px title, inline guest task, and 88px state cell across all 12 columns. On mobile each row becomes a two-line card.
   - Motion: rows fade in with a 40ms stagger over 280ms on guest change; reduced motion shows them immediately.
4. **Confirmation path** — three local states: invited, confirmed, recorded.
   - Action: advance or roll back with a reason.
   - Proof: each transition writes a timestamp and appears in episode history.
   - Layout: three 64px nodes on a 2px rule across eight columns; the active node expands to a 240px detail panel with 44px advance and rollback actions. On mobile nodes stack vertically.
   - Motion: advancing fills the rule over 360ms and scales the node to 1.06; rolling back drains it over 240ms; reduced motion changes fills instantly.
5. **Contact boundary** — a clear note that no message is sent from the app.
   - Action: copy the guest timezone and contact note.
   - Proof: the UI says “Copied locally; no email sent.”
   - Layout: a 480px notice with a 2px amber top rule, 16px text, and a 44px copy button; it never resembles a message composer. On mobile it fills the width.
   - Motion: copying swaps the button label for 1.2s with a 120ms fade; reduced motion swaps text instantly.

**Mobile recomposition (390×844):** the roster becomes a horizontal chip rail, profile and state stack, linked episodes become two-line cards, confirmation turns vertical, and the contact notice fills the width.

### Release Calendar (`/calendar`)

1. **Month ribbon** — September and October 2026 with release density by date.
   - Action: change month or jump to today.
   - Proof: dates show release counts and platform marks.
   - Layout: a 120px full-width strip with 44px month tabs, per-date density bars, and the active month at 160% scale. On mobile the ribbon scrolls horizontally with snap and today stays pinned.
   - Motion: changing month slides density bars 12px and fades them over 240ms; reduced motion swaps instantly.
2. **Release grid** — a month grid of Release records and unscheduled ready episodes.
   - Action: select a release, move it, or open its episode.
   - Proof: date, platform, and checklist state move together.
   - Layout: seven columns with 132px-minimum cells, 1px rules, 8px padding, and 40px stacked release slips; today gets a 2px amber outline. On mobile the grid becomes a vertical agenda with a 44px date picker.
   - Motion: selecting a day lifts its cell 2px over 140ms; a valid drop slides the slip over 420ms with spring easing; reduced motion drops instantly.
3. **Selected release** — Episode, platform, time, owner, canonical URL, and checklist.
   - Action: edit date/time, complete a check, or pull the release.
   - Proof: the slip and episode publish gate update together.
   - Layout: a 360px right rail with 32px padding, a 72px date block, four 56px checklist rows, and a 44px pull action. On mobile it becomes a 72vh bottom sheet.
   - Motion: the rail slides 24px over 260ms; checks fill over 160ms; reduced motion opens instantly.
4. **Reschedule control** — drag a release slip or use a keyboard-accessible form.
   - Action: move a release and confirm the new timestamp.
   - Proof: both paths produce the same result and announce the date.
   - Layout: a 16px drag handle on every slip, plus a 44px Reschedule button opening a 320px form with 44px date, time, and platform fields. On mobile the form becomes a full-width sheet.
   - Motion: dragging shows a 2px dashed drop line and a 120ms ghost; confirming slides the slip over 420ms; reduced motion moves instantly.
5. **Platform readiness** — a matrix of platforms and checklist conditions.
   - Action: complete a platform check or flag a blocking issue.
   - Proof: scheduling stays blocked until required rows pass.
   - Layout: a table with a 160px platform column, four 120px condition columns, and a 96px status column; 56px rows and 44px actions. On mobile each platform becomes a stacked block.
   - Motion: a passed row fills its cell over 180ms and footer counts rise over 320ms; reduced motion shows final counts.
6. **Conflict and empty states** — duplicate platform/time releases, or a month with no releases.
   - Action: resolve the conflict or move to the next month.
   - Proof: the conflict names both episodes and offers reschedule; the empty month links to ready episodes.
   - Layout: a 72px inline warning band with a 3px red edge, both titles, and a 44px action; the empty state is a 420px quiet panel with two actions. On mobile both become full-width blocks.
   - Motion: the conflict edge flashes once for 360ms; the empty panel fades over 220ms; reduced motion uses static color.

**Mobile recomposition (390×844):** the ribbon scrolls with snap, the grid becomes an agenda with a date picker, selected release and reschedule become sheets, platform checks stack, and conflicts become inline blocks above the fixed route bar.

## Visual System

- Thesis: a public-radio control room in paper and signal lights, organized around one production rail rather than a dark admin shell.
- Palette: charcoal `#242522` shell, paper `#f0eadc` surfaces, green `#69b58a` ready, amber `#d99a3d` waiting, red `#c65345` blocked or pulled, dust `#9b998f` secondary labels.
- Typography: compact grotesk display with strong numerals, humanist sans body, monospaced tabular timecodes.
- Layout signature: one horizontal signal rail crosses every route; episode nodes, release dates, and status changes attach to it.
- Structural break: the rail leaves the overview header and continues into Episode Detail as the readiness spine.
- Surface: warm square paper panels inside the charcoal shell, thin cue lines, small lamps; no glassmorphism or floating rounded cards.
- Imagery: typographic guest initials and metadata-driven SVG waveforms; no stock photography.
- Anti-pattern: no generic sidebar, six equal KPI cards, rainbow chips, fake audio player, or real publish connection.

### Motion & Animation

- Signature motion: a "signal pulse" travels along the production rail when an Episode changes state. The active node scales to 1.08 and the connecting SVG path draws with stroke-dashoffset over 700ms using cubic-bezier(0.22, 1, 0.36, 1); the destination node receives a 120ms signal-green glow that settles to its normal state.
- Entrance choreography: on the Studio Overview, the signal rail draws over 520ms, then the six overview sections enter with a 60ms stagger and 12px translate; blocked tasks appear before guest handoffs so urgency is established first. Episode Detail checklist groups enter with a 40ms stagger over 320ms.
- Scroll-linked behavior: on Episode Detail, the readiness spine fills from 0 to 1 as the producer scrolls through checklist, notes, guest, assets, and publish gate. The spine uses transform scaleY and a sticky next-step label; it stops updating when the publish gate is reached.
- Micro-interactions: task checkboxes draw their check mark with stroke-dashoffset over 180ms; owner tags lift 1px on hover over 140ms; drag handles expand from 8px to 12px on pointer-down over 120ms; calendar release slips show a 2px amber outline on focus-visible.
- State and route transitions: completing a task updates the readiness meter over 240ms and reorders the board lane with a FLIP animation over 380ms. Moving an episode to Ready sends a single signal pulse over 700ms. Rescheduling a release slides its calendar slip to the new date over 420ms; route changes preserve the selected episode through a 360ms shared-element title transition.
- Timing and easing: use 120ms for press feedback, 180–240ms for micro-interactions, 320–420ms for layout and route transitions, 520ms for entrance rails, and 700ms for the signature signal pulse. Use cubic-bezier(0.22, 1, 0.36, 1) for rail and title motion; use ease-in-out for conflict warnings.
- Motion budget: animate at most six elements concurrently, animate transform, opacity, clip-path, and stroke-dashoffset only, never animate grid dimensions directly, target 60fps on a mid-range laptop, and pause rail motion when the route is hidden.
- Reduced motion: under `prefers-reduced-motion: reduce`, replace the signal pulse with a static node state plus a 120ms background tint, remove the entrance stagger and readiness spine fill, and make board reorder and calendar reschedule instantaneous while preserving focus and status text.
- Motion proof: record a screen capture showing one task completion, one board reorder, one episode state change, one calendar reschedule, and the same flow with reduced motion enabled.

## Interaction & States

| State | Trigger | Visible result | Recovery |
| --- | --- | --- | --- |
| default | first load | eight episodes, blocked queue, guest handoffs, and next release are visible | open an episode |
| empty | filters match no episodes | filter-specific empty panel with clear actions | remove a filter |
| error | an episode or release id is missing | not-found panel with links to the board and calendar | choose a valid route |
| success | all readiness conditions pass | episode status becomes Ready and the next action is “Schedule release” | open calendar |
| blocked | a required task or asset is missing | publish gate names each unmet condition and its owner | resolve condition |
| conflict | two releases share platform and minute | conflict band names both episodes and offers reschedule | change one release |
| scheduled | a release checklist passes | release shows Scheduled on the calendar with no live-publish claim | edit or pull locally |

- Keyboard path: Tab reaches the signal rail, filters, episode strips, checklist items, guest state control, calendar cells, release slips, and reschedule form; arrow keys move along the rail and month grid; Enter opens, Space toggles a task, and Escape closes detail drawers.
- Focus management: opening an episode moves focus to the masthead; advancing state returns focus to the status control; closing a calendar sheet returns focus to the release slip; every async-looking local change is announced through aria-live.
- Persistence: statuses, task completion, guest confirmation, show-note edits, asset approvals, release dates, and checklist state live under `signalroom.workspace.v1`; refresh preserves them, and resetting the demo requires an explicit local action.
- Selection and disabled behavior: published episodes expose no destructive rollback without a confirmation step; pulled releases remain readable but cannot be scheduled again until re-approved.
- Copy must stay honest: “Marked ready on this device.” “Scheduled locally; no platform was contacted.” “This demo cannot publish audio.”

## Responsive & Accessibility

- Desktop reference: `1440×900`.
- Mobile reference: `390×844`.
- Mobile reorder: the rail stacks vertically, board lanes scroll locally under sticky labels, detail sections collapse, and the calendar becomes an agenda with a date picker.
- Touch targets: at least 44px for rail nodes, task rows, controls, calendar cells, slips, and drawer close.
- Semantics: nav, main, section, form, table for the platform matrix, ordered list for the rail, and dialog semantics for calendar and release sheets.
- Accessible names: each rail node includes episode number, title, status, and next task; status lamps always have text; drag actions have a keyboard-equivalent named control.
- Focus-visible: 2px signal-green ring with a 2px charcoal offset; blocked and conflict states also add a text label and icon.
- Contrast: paper text on charcoal and charcoal text on paper both meet 4.5:1; amber and red are not used as the only status signal.
- Error association: publish-gate conditions link to their task, note, guest, or asset; reschedule errors are tied to the date and time fields.
- Reduced motion: rail pulse, board FLIP, route title morph, and calendar slide all have instant or opacity-only equivalents.

## Technical Contract

- Bootstrap: `src/main.jsx` mounts React, imports Fontsource CSS, `src/styles/index.css`, and the router; `src/App.jsx` owns the router and persistent shell.
- Routes: `src/routes/Overview.jsx`, `EpisodeBoard.jsx`, `EpisodeDetail.jsx`, `Guests.jsx`, and `Calendar.jsx`.
- Components: `src/components/SignalRail.jsx`, `TuningDial.jsx`, `Waveform.jsx`, `ReadinessMeter.jsx`, `EpisodeStrip.jsx`, `ReleaseSlip.jsx`, and `ConflictBand.jsx`.
- Data: `src/data/episodes.js`, `tasks.js`, `guests.js`, `releases.js`, `showNotes.js`, and `assets.js`, read by every screen.
- State: `src/lib/workspace.js` composes preferences and mutations, `storage.js` owns `signalroom.workspace.v1`, and `readiness.js` derives gates; `dates.js` formats times.
- Styles: `src/styles/index.css` holds Tailwind layers, tokens, dial geometry, and responsive rules; `motion.js` holds durations, easings, and reduced-motion helpers.
- Assets: inline SVG in components plus `public/art/guest-*.svg`, `scanlines.svg`, `tape-grain.svg`, and `favicon.svg`.
- Motion implementation: CSS transitions for checks and focus, Web Animations API for the signal pulse, FLIP for board reorder, and View Transitions for the shared title with a CSS fallback.
- Build: `npm run build` emits `dist/`; no backend or external integrations.
- Runtime: no console errors, zero document-level horizontal overflow, initial JavaScript under 220 KB gzip, and no more than six concurrent animated elements.

## Assets

- `src/components/TuningDial.jsx` — original inline SVG dial, `viewBox="0 0 1600 1600"`, 1:1 circular crop with `overflow: visible` on the rim; 180 engraved ticks, five band arcs, and a 14px needle; alt text “Production tuning dial with eight episode stations and the needle at episode eight”; original CC0 geometry; used in the overview hero and as the empty-state mark.
- `src/components/Waveform.jsx` — original inline SVG waveform, `viewBox="0 0 1200 300"`, 4:1, no crop, 96 bars derived from episode duration metadata; `aria-hidden="true"` when repeated beside a labeled episode; CC0; used in the detail masthead and release slips.
- `public/art/guest-*.svg` — five original geometric broadcast silhouettes, 600×600, 1:1, `object-fit: cover` with a 6% center crop inside circular call cards; alt text names the guest and role; CC0; used in the guest roster and handoff panels.
- `public/art/scanlines.svg` and `public/art/tape-grain.svg` — original 512×512 seamless textures, tiled at 512px, no crop, used at 4% and 8% opacity respectively; decorative and `aria-hidden="true"`; CC0; scanlines on dark console surfaces, paper grain on call sheets.
- `public/art/favicon.svg` — original 64×64 needle-and-lamp mark, 1:1, no crop; CC0; used in the browser tab.
- Fonts: Bricolage Grotesque Variable 400–700, DM Sans Variable 400–600, and IBM Plex Mono 400–500, self-hosted from Fontsource under OFL-1.1; no remote font CDN. Declare every face in `src/styles/index.css` with `font-display: swap`.
- Icons and audio: no icon font, platform logo, stock photograph, or audio file. Play, check, drag, and warning glyphs are original inline SVG paths with `currentColor`; visible text or `aria-label` supplies each accessible name.

## Don'ts

- No backend, audio upload, transcription service, calendar sync, publishing API, payment, or email: all changes are local.
- Do not fake a live publish, a sent invitation, or a platform connection.
- Do not copy any source template copy, brand, assets, palette, font, icon, code, or complete layout.
- Do not make the product a generic sidebar dashboard or a row of equal KPI cards.
- Do not turn the episode board into six identical kanban columns with no content differences.
- Do not use color as the only status signal.
- Do not hide the next unfinished task behind a detail modal.
- Do not create page-level horizontal overflow on mobile.
- Do not animate every status with the same fade or pulse.
- Do not omit `prefers-reduced-motion`.
- Do not leave TODO, TBD, lorem ipsum, or unfilled placeholders.

## Acceptance

- Build: `npm run build` exits 0 and emits `dist/`.
- Task: open “Night Radio in a Sleeping City,” complete its remaining readiness tasks, mark it Ready, schedule both releases, and see the calendar update.
- Content: render 8 episodes, 24 tasks, 5 guests, 8 releases, 6 show-note chapters, and 10 assets from local data.
- Routes: all five routes have 5–6 substantive sections and distinct jobs.
- States: default, filtered empty, unknown id, blocked, ready, scheduled, conflict, and pulled states are reachable and recoverable.
- Board: valid state moves update the rail and history; invalid moves show a reason without changing data.
- Calendar: drag reschedule and keyboard reschedule produce the same timestamp and both announce the result.
- Keyboard: board selection, task completion, guest confirmation, detail navigation, and rescheduling work without a pointer; focus is visible and restored.
- Responsive: fresh `1440×900` and `390×844` screenshots cover every route, the mobile board, and the calendar agenda.
- Visual checks: at both viewports inspect clipped type, horizontal overflow, accidental one-word wrapping, fixed or sticky navigation covering content, and touch targets under 44px.
- Accessibility: the platform matrix has table semantics, status lamps have text, dialogs restore focus, and reduced motion preserves every action.
- Motion: a screen capture shows the signal pulse, entrance stagger, check draw, board FLIP, calendar slide, shared title transition, and reduced-motion fallback.
- Art direction: the production rail crosses from overview into episode detail, the readiness spine remains readable, and no route reads as a generic admin template.
