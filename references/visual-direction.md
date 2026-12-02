# Visual Direction

This reference turns a vague aesthetic into decisions a builder can implement without taste arbitration.

## The order that prevents generic sites

1. Name the thing the visitor should remember after three seconds.
2. Design the one frame that proves it: the hero money shot.
3. Choose the anchor object that carries that frame into later sections.
4. Lock the palette, typography, composition, and material rules.
5. Only then decide where content lives.

If the content model is written first, the page usually becomes a document with decoration. If the hero is written first as a slogan, it usually becomes a generic landing page. The money shot and anchor object must be designed together.

## Art Direction worksheet

### Visual thesis

Use one sentence with a subject, a visual mechanism, and a consequence.

Weak: "A premium, immersive experience."

Strong: "The exhibition behaves like a printing press: flat ink fields slide over one another, and every text block sits on a solid registration plate."

Strong: "The coastline is treated as a measured drawing: contour lines and tide heights become the page's navigation system."

### Hero money shot

Write the first frame as a shot list:

- what occupies 50–70% of the viewport;
- what object sits in front, middle, and back;
- where the type breaks the object;
- what is cropped by the viewport edge;
- what changes when the pointer or scroll enters;
- what a screenshot at 1440×900 must show.

### Anchor object

Choose a single visual object that can reappear at different scales:

- a circular aperture;
- a topographic section;
- a broadcast dial;
- a garment pattern;
- a specimen plate;
- a waveform;
- a floor plan;
- a modular letterform.

The anchor object should be recognizable as a silhouette even when it is small. It must carry the signature motion.

### Composition system

Specify at least three compositions, for example:

1. Full-bleed opening with type crossing the image.
2. Asymmetric editorial spread: 7/5 columns, one object bleeding off the right edge.
3. Horizontal band with an oversized centered phrase interrupted by a meta column.
4. Stacked full-width strip where color fields change at each content object.
5. Side-by-side comparison with a sticky diagram.

Do not use one composition repeatedly with different copy.

### Palette

Write 6–8 tokens with exact hex values and roles. Separate surfaces, ink, accents, and semantic states. Include at least two text/background pairs and state their contrast target. A palette with only "cream, black, one accent" is usually a fallback, not an art direction.

### Typography

Specify:

- display family, weight, size range, line height, tracking, case;
- body family, weight, size range, line height, max measure;
- meta family, weight, size, tracking, case;
- where italic, tabular numerals, or mono treatment is allowed;
- what not to use.

The three roles must be visibly different in the first viewport. Do not rely on "serif + sans" alone; name families and choose a relationship: contrast, tension, or kinship.

### Material rules

Define the physical metaphor:

- paper and ink;
- glass and light;
- brushed metal and rubber;
- clay and pigment;
- phosphor and broadcast signal;
- architectural drafting.

Then translate it into radius, border, shadow, opacity, texture, blend mode, and layering. Keep one material rule for content surfaces and one for the anchor object. Do not mix five unrelated materials.

### Image and art plan

State the source, style, crop, and role of every visual asset class:

- original inline SVG;
- procedural Canvas;
- CSS-only gradient and pattern;
- generated raster art;
- self-hosted Fontsource fonts.

If photography or raster art is allowed, specify a consistent shoot: lighting, background, crop, color grade, aspect ratios, number of images, and where each is used. If it is not allowed, say so and give the code-native alternative. The plan must include an `ASSETS.md` requirement for fonts, generated artwork, licenses, and alt text.

## Anti-generic checks

Reject the prompt before delivery if any of these are true:

- the hero is only a headline, subhead, and two buttons;
- the page has no visual object larger than a card;
- every section is a centered container on the same background;
- the palette contains fewer than six exact tokens;
- the display and body fonts are unnamed or generic fallbacks;
- all visual interest comes from a CSS gradient;
- the anchor object appears only in the hero;
- the page has a card grid where a narrative, map, schedule, or object study would be stronger;
- motion is only fade-up on scroll;
- the same rounded card is used for content, filters, stats, and calls to action;
- the design could be relabeled as a fintech, SaaS, or agency template without changing anything else.

## Route-level visual continuity

A multi-route site should preserve:

- the palette roles, not necessarily the same background;
- the anchor object at different scales;
- one shared type behavior;
- one transition grammar;
- one material rule.

Routes may change composition and pace, but should not look like separate templates.

## Motion signatures

A signature motion should be a physical consequence of the anchor object:

- the aperture opens as the visitor enters the work index;
- the tide line rises when a project layer is selected;
- the radio needle snaps to the tuned show;
- the specimen plate rotates as a new organism is selected;
- the survey line draws across the site plan as the page is read.

Do not add a signature motion that could be pasted onto any site.

## Acceptance language

Use evidence, not adjectives:

```text
- At 1440×900, the opening frame shows <anchor object> occupying at least 45% of the viewport, with <display line> crossing its edge.
- The same anchor object reappears in sections <n> and <m> at a different scale.
- The palette in computed styles matches the six named tokens; text/background pairs meet <ratio>.
- The signature motion is visible in a screen recording and has a static reduced-motion state.
- No route contains a row of three equal feature cards or a full-width admin sidebar.
```
