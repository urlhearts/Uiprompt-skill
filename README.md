# Prompt Skill 0.4.0

[![Prompt Skill — Stop describing a vibe. Specify the build.](showcase/assets/social-preview.png)](https://urlhearts.github.io/Uiprompt-skill/)

[![License: CC BY-NC 4.0](https://img.shields.io/badge/license-CC%20BY--NC%204.0-111111)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.4.0-111111)](CHANGELOG.md)
[![Specimens](https://img.shields.io/badge/specimens-1%20%2F%203%20%2F%205%20routes-111111)](https://urlhearts.github.io/Uiprompt-skill/)
[![Install](https://img.shields.io/badge/install-npx%20skills%20add-111111)](#install)

Turn a rough website idea into a rich, English build prompt that another AI coding agent can execute without inventing the product, the content, or the motion system.

This is not a website generator and does not reproduce a source template. At runtime it produces one self-contained `prompt.md`: a mission, a real content model, route and section contracts, a visual direction, a concrete motion system, interaction states, technical boundaries, and acceptance checks that can be demonstrated.

The skill was distilled from the cross-cutting structure of 303 website-template prompts. No source prompt text or source assets are bundled into the runtime.

## What it fixes

Most “write me a website prompt” requests collapse into:

- adjectives such as “modern, premium, clean, immersive” with no implementation consequence;
- six to eight routes with no distinct jobs;
- a generic hero, three feature cards, and a footer repeated on every page;
- no content model, so the builder invents thin placeholder data;
- fake success states when there is no backend;
- “make it look professional” as the only acceptance criterion;
- “smooth animations” with no object, trigger, property, duration, easing, or fallback.

Prompt Skill replaces those gaps with executable decisions: four to seven real content objects, one clear job per route, five to seven substantive sections per route, a content inventory with real quantities, observably defined visual choices, an explicit motion choreography, honest demo boundaries, and acceptance that can be checked by operating or recording the result.

## When to use it

- You need a prompt, requirements document, or build brief for Codex, Claude Code, Cursor, v0, Lovable, or another implementation agent.
- You have a product idea but need routes, content objects, states, responsive rules, motion behavior, and acceptance criteria.
- You want to turn a brief into a reusable template prompt with bounded variables.

Not for: implementing the page directly, polishing copy alone, or creating a mood board.

## Install

### Cross-agent install (recommended)

```bash
npx skills add urlhearts/Uiprompt-skill --skill prompt-skill -g -y
```

Install for selected agents:

```bash
npx skills add urlhearts/Uiprompt-skill \
  --skill prompt-skill \
  --agent codex claude-code cursor gemini-cli opencode \
  -g -y
```

### Offline archive

Unpack the archive into your skills directory:

```bash
unzip prompt-skill-0.4.0.zip -d "$HOME/.codex/skills"
```

The installed directory should look like:

```text
$HOME/.codex/skills/prompt-skill/
├── SKILL.md
├── knowledge/
├── references/
├── assets/
├── scripts/
└── tests/
```

You can also install under `$CODEX_HOME/skills`. Start a new task and invoke `$prompt-skill`.

## Usage

Describe the idea in ordinary language:

> Use $prompt-skill to write a build prompt for an independent coffee roaster that needs a bean catalog, roast batches, and subscriptions.

The skill will:

1. Normalize the brief into audience, primary job, success evidence, tone, interface language, constraints, and demo boundary.
2. Choose a task-driven route model of 1–8 routes instead of defaulting to a multi-page site.
3. Select one or two experience cards from 18 structural archetypes as a diagnostic, not as a template to copy.
4. Define four to seven content objects before writing sections, including fields, states, relations, usable samples, and a numeric content inventory.
5. Write five to seven substantive sections per route, each tied to a content object, action, and visible proof.
6. Specify a visual system and a dedicated motion system with signature motion, entrance choreography, scroll behavior, micro-interactions, state transitions, timing/easing, performance budget, and reduced-motion fallback.
7. Add interaction states, responsive behavior, accessibility, technology boundaries, prohibited shortcuts, and demonstrable acceptance checks.
8. Validate the result for structure, thin content, vague motion, unresolved placeholders, and other common omissions.

The default output is an English Markdown build prompt. Interface copy language is declared separately and follows the user's request. The skill does not implement the website unless you explicitly switch to an implementation workflow.

## Motion standard

A request such as “beautiful, smooth animation” is not accepted as a specification. Every generated prompt must identify:

- one memorable signature motion tied to a real content object;
- the entrance order and stagger of the first viewport;
- whether and how scroll progress changes content;
- hover, press, focus, drag, select, and save feedback where relevant;
- state and route transitions;
- at least four concrete durations and a named easing or spring model;
- the properties allowed to animate, concurrent-motion limit, target frame rate, and low-end fallback;
- what `prefers-reduced-motion` removes or replaces while preserving meaning;
- how the motion can be proven in acceptance with a recording or reproducible steps.

## Live specimens

Three prompts, three route scales. Every card below is a live build made from the prompt linked under it — not a mockup. Open any card to operate the page.

| [![Chromatic — a one-route color museum with a concentric aperture hero](showcase/assets/cases/chromatic.webp)](https://urlhearts.github.io/Uiprompt-skill/demos/#/chromatic) | [![Serein — a three-route coastal architecture studio with a large serif wordmark](showcase/assets/cases/serein.webp)](https://urlhearts.github.io/Uiprompt-skill/demos/#/serein) | [![Signal Room — a five-route podcast production desk with an analog tuner](showcase/assets/cases/signal-room.webp)](https://urlhearts.github.io/Uiprompt-skill/demos/#/signal-room) |
| --- | --- | --- |
| **Chromatic** · 1 route<br>Aperture money shot · scroll-linked room focus · persistent notes | **Serein** · 3 routes<br>Coastal drawing system · project filtering · shortlist state | **Signal Room** · 5 routes<br>Broadcast dial hero · episode run sheet · release recovery |

Prompts: [Chromatic](examples/01-data-story-single-route.md) · [Serein](examples/02-editorial-three-routes.md) · [Signal Room](examples/03-dashboard-five-routes.md). All three pass the validator with zero errors and zero warnings.

```bash
python3 scripts/validate_prompt.py examples/01-data-story-single-route.md
python3 scripts/validate_prompt.py examples/02-editorial-three-routes.md
python3 scripts/validate_prompt.py examples/03-dashboard-five-routes.md
```

All three should report `PASS` with zero `ERROR` and zero `WARN` lines.

## Directory

```text
prompt-skill/
├── SKILL.md                      # Skill entry point and workflow
├── README.md                     # This file
├── VERSION                       # Version number
├── CHANGELOG.md                  # Release history
├── NOTICE.md                     # Provenance and license
├── LICENSE                       # CC BY-NC 4.0
├── PACKAGE_MANIFEST.json         # Packaging metadata
├── agents/openai.yaml            # Codex display and default invocation
├── showcase/                     # Public Pages showcase and three live demos
├── examples/                     # Three validator-clean English prompts
│   ├── 01-data-story-single-route.md
│   ├── 02-editorial-three-routes.md
│   └── 03-dashboard-five-routes.md
├── references/
│   ├── prompt-contract.md        # 14 required sections + conditional Variables
│   ├── implementation-exactness.md # File maps, layout, motion, and asset exactness
│   ├── visual-direction.md       # Art-direction and money-shot method
│   ├── quality-rubric.md         # 14 items / 28 points and red lines
│   └── corpus-notes.md           # Corpus observations and distillation rules
├── knowledge/
│   └── archetypes.json           # 18 independently written experience cards
├── provenance/
│   └── corpus-profile.json       # Aggregate statistics and source notes
├── assets/
│   └── prompt-skeleton.md        # English drafting skeleton
├── scripts/
│   └── validate_prompt.py        # Pre-delivery validator
└── tests/
    └── test_validate_prompt.py   # Validator test suite
```

## Validation

```bash
# Skill structure (requires PyYAML)
python3.11 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  "$HOME/.codex/skills/prompt-skill"

# Validator self-tests
python3 "$HOME/.codex/skills/prompt-skill/tests/test_validate_prompt.py" -v

# Validate a generated prompt
python3 "$HOME/.codex/skills/prompt-skill/scripts/validate_prompt.py" prompt.md
```

Delivery requires exit code 0 and no `ERROR` lines. `--json` emits machine-readable results. `--allow-placeholders` is only for reusable templates; `TODO`, `TBD`, and `lorem ipsum` still fail.

The validator checks that a prompt has at least four content objects, a numeric content inventory, five substantive sections per route with detailed `Layout:` and `Motion:` lines, a complete art direction, original-asset metadata, mobile recomposition, and a `### Motion & Animation` section with concrete properties, durations, easing, performance limits, and reduced-motion guidance.

## Requirements

- **Python 3.10+**: the skill and validator use only the standard library.
- **PyYAML**: needed only by the host `quick_validate.py` for reading `SKILL.md` frontmatter.

## License and provenance

Released under **CC BY-NC 4.0**. Development referenced `liyupi/awesome-vibe-coding-websites`, which is also CC BY-NC 4.0.

The runtime contains no source prompt bodies, design-document bodies, brands, copy, palettes, images, icons, fonts, code, or complete layouts. See `NOTICE.md` and `provenance/corpus-profile.json` for details.
