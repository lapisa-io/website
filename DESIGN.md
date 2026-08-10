# Lapisa Website Design System

## 0. Research Log

- Embedded references: shortlisted `linear.app`, `notion`, and `claude`; picked
  `soft-skill` + `linear.app` because Lapisa needs Linear's precision and
  luminance hierarchy without inheriting its cold dark-mode personality.
- Lazyweb: 3 searches (`developer tools dependency management`, `software
  archive version history`, `calm trustworthy infrastructure`) and 4 usable
  screens viewed (GitHub, Trigger.dev, Checkmarx, Qwilr). We kept their clear
  product hierarchy and rejected their dominant dark-dashboard/alarm grammar.
- UI/UX DB: recommended minimal documentation structure and serif/sans calm
  typography. Its dark OLED recommendation was rejected because Lapisa should
  absorb anxiety rather than resemble another monitoring surface.
- Imagen section references: `.omo/frontend-design/references/01-hero.png`
  through `06-closing.png`. All six are section-level reference-fidelity
  contracts; none will be shipped as a substitute for real HTML, CSS, or SVG.
- Direction: quiet premium neutral; archive/living-system narrative; editorial
  offset composition; an addressable surface artifact is the signature object.

## 1. Atmosphere & Identity

Lapisa feels like a careful archivist and an unhurried technical reviewer: warm,
exact, and quietly confident. The canvas is tactile bone paper rather than a
developer-tool black void. Ink typography supplies authority; mineral green
signals continuity and action; amber marks a trace worth noticing. The signature
is a dimensional stack of versioned interface surfaces whose fine paths continue
across releases like contour lines, roots, and archaeological strata.

The visitor should remember one object and one feeling: software history is no
longer lost, and safe change does not need to be loud.

## 2. Color

### Palette

| Role | Token | Value | Usage |
| --- | --- | --- | --- |
| Canvas | `--canvas` | `#f3efe6` | Page background |
| Canvas light | `--canvas-light` | `#faf7f0` | Lit regions, paper cores |
| Paper | `--paper` | `#eee8dc` | Receipts and surface artifacts |
| Paper deep | `--paper-deep` | `#d8d0c1` | Artifact edges and depth |
| Ink | `--ink` | `#151713` | Headlines and primary copy |
| Ink soft | `--ink-soft` | `#41453f` | Body copy |
| Ink muted | `--ink-muted` | `#73776f` | Metadata and secondary copy |
| Hairline | `--hairline` | `#c9c1b3` | Dividers and contour lines |
| Hairline soft | `--hairline-soft` | `#ded7ca` | Recessive structure |
| Mineral | `--mineral` | `#214c39` | Primary action and active trace |
| Mineral bright | `--mineral-bright` | `#326a50` | Hover and focus reinforcement |
| Amber | `--amber` | `#bb7816` | Caution and historical trace |
| Slate | `--slate` | `#6d726e` | Unknown and neutral evidence gap |
| Breaking | `--breaking` | `#9c4d3d` | Restrained stop signal |
| Focus | `--focus` | `#0c5f94` | Keyboard focus only |

### Rules

- The warm canvas carries the brand; status colors are evidence annotations,
  never full-screen atmospheres.
- Mineral is the only primary interactive color.
- Color never carries a verdict alone; label, action, and explanation remain.
- Raw color values appear only in this file and the CSS token declaration.

## 3. Typography

### Font stacks

- Display: `Iowan Old Style`, `Palatino Linotype`, `Book Antiqua`, `Palatino`,
  serif. The broad editorial forms convey archival memory without a webfont
  request or layout shift.
- Body: `Avenir Next`, `Avenir`, `Segoe UI`, system-ui, sans-serif. It stays
  humane, legible, and precise.
- Mono: `SFMono-Regular`, `Cascadia Code`, `Roboto Mono`, monospace. Used only
  for versions, paths, and receipt metadata.

### Scale

| Level | Size | Weight | Line height | Tracking | Usage |
| --- | --- | --- | --- | --- | --- |
| Display | `clamp(3.5rem, 7.4vw, 7.6rem)` | 400 | 0.91 | `-0.045em` | Hero |
| H1 | `clamp(2.8rem, 5.6vw, 5.8rem)` | 400 | 0.96 | `-0.04em` | Major statements |
| H2 | `clamp(2.1rem, 3.8vw, 4rem)` | 400 | 1 | `-0.035em` | Section headings |
| H3 | `clamp(1.35rem, 2vw, 2rem)` | 400 | 1.12 | `-0.02em` | Surface labels |
| Lead | `clamp(1.1rem, 1.6vw, 1.35rem)` | 400 | 1.55 | `-0.01em` | Introductory copy |
| Body | `1rem` | 400 | 1.65 | 0 | Default copy |
| Small | `0.875rem` | 500 | 1.5 | `0.01em` | Supporting copy |
| Label | `0.75rem` | 600 | 1.35 | `0.14em` | Eyebrows and actions |
| Mono | `0.75rem` | 400 | 1.55 | `0.04em` | Version and provenance |

Body measures stay between 45 and 70 characters. Headings never create a
one-word orphan where a phrase can remain intact.

## 4. Spacing & Layout

### Base unit

All intentional spacing uses a 4px base.

| Token | Value |
| --- | --- |
| `--space-1` | `0.25rem` |
| `--space-2` | `0.5rem` |
| `--space-3` | `0.75rem` |
| `--space-4` | `1rem` |
| `--space-6` | `1.5rem` |
| `--space-8` | `2rem` |
| `--space-10` | `2.5rem` |
| `--space-12` | `3rem` |
| `--space-16` | `4rem` |
| `--space-20` | `5rem` |
| `--space-24` | `6rem` |
| `--space-32` | `8rem` |

- Content width: `min(90rem, calc(100% - 2 * var(--gutter)))`.
- Gutter: `clamp(1.25rem, 5vw, 5rem)`.
- Main breakpoints: 375px, 768px, 1024px, 1440px.
- Desktop sections may be asymmetric; below 768px they become one readable
  column, with decorative traces clipped rather than causing horizontal scroll.
- Each section has one job: hook, explain, establish the archive, reveal the
  horizon, recruit partners, close.

## 5. Components

### Wordmark

- **Structure**: text link `Lapisa`, display serif, not an invented logo glyph.
- **States**: default, hover underline, focus ring, active ink shift.
- **Accessibility**: link name is the company name; minimum 44px hit area.

### Action Link

- **Structure**: semantic anchor, label, fine directional SVG line.
- **Variants**: mineral filled primary; ink underlined secondary; email text.
- **States**: default, hover, active, focus-visible. No disabled state is needed.
- **Motion**: only the directional line translates by 3px on hover; reduced
  motion removes translation.

### Surface Artifact

- **Structure**: live DOM/SVG stack with layers, contour paths, version labels,
  and addressable nodes.
- **Variants**: hero stack, archive specimen, closing edge.
- **States**: static information object; no decorative hover.
- **Accessibility**: decorative instances are hidden; explanatory text remains
  in the adjacent copy.

### Decision Receipt

- **Structure**: paper surface with verdict rows and one evidence disclosure.
- **Variants**: safe, caution, unknown, breaking rows.
- **States**: `<details>` default and expanded; summary supports keyboard.
- **Accessibility**: verdict name and action are always text; colors are
  supplemental.

### Release Lineage

- **Structure**: ordered release specimens connected by one SVG trace.
- **States**: no hover-only information; all change verbs remain visible.
- **Responsive**: horizontal desktop lineage becomes vertical ordered history.

### Rhiza Map

- **Structure**: one source artifact, four branching paths, four numbered
  destinations in a semantic ordered list.
- **Accessibility**: SVG is decorative; list provides the full content.

### Partner Receipt

- **Structure**: three paper notes representing partner-fit criteria, not fake
  customer proof or fabricated analysis results.
- **Responsive**: offset worktable collapses to a straight ordered stack.

### Primitive Showcase

- `showcase.html` presents all primitives and required interactive states before
  they are composed into the landing page.

## 6. Motion & Interaction

| Type | Duration | Easing | Usage |
| --- | --- | --- | --- |
| Micro | `160ms` | `cubic-bezier(.22,.75,.2,1)` | Link and summary response |
| Standard | `280ms` | `cubic-bezier(.22,.75,.2,1)` | Receipt disclosure |
| Emphasis | `560ms` | `cubic-bezier(.16,1,.3,1)` | Initial artifact settling only |

- Motion explains direction or state; nothing loops.
- Only `transform` and `opacity` animate.
- `prefers-reduced-motion: reduce` removes all transforms and transitions.
- Page content remains complete and usable with CSS or JavaScript unavailable.

## 7. Depth & Surface

Strategy: mixed tonal shift plus physically plausible paper edges.

- The page uses no generic card shadow system.
- Receipts use a warm paper tonal shift and one broad, low-opacity ambient
  shadow to imply a sheet on a worktable.
- Surface artifacts use stacked edge luminance and 3D transforms, never a pasted
  screenshot.
- Fine hairlines structure information; there are no rounded boxes around every
  section.

## 8. Accessibility Constraints & Accepted Debt

### Constraints

- WCAG 2.2 AA minimum; body contrast 4.5:1 and large text 3:1.
- Skip link, semantic landmarks, sequential headings, visible focus, keyboard
  reachability, 44px targets, zoom to 200%, and reduced-motion support.
- No information relies solely on color, hover, animation, or the SVG artwork.
- Text remains selectable and reflows without horizontal scrolling at 375px.
- The page supports light color scheme only for launch; this is an intentional
  brand canvas, not an unimplemented preference toggle.

### Inclusive personas

- A busy maintainer scanning in under 20 seconds must find the decision promise
  and design-partner action without reading the archive explanation.
- A skeptical staff engineer must find the evidence ontology and coverage
  language without marketing exaggeration.
- A low-vision keyboard user at 200% zoom must reach navigation, evidence
  disclosure, and email action in a coherent order.
- A motion-sensitive visitor receives the same hierarchy with no movement.

### Accepted debt

| Item | Location | Why accepted | Owner / Exit |
| --- | --- | --- | --- |
| No dark theme | Whole site | Warm archival canvas is the launch identity; all contrast is verified | Revisit only after user demand |
| No webfont | Typography | Zero third-party request and zero font CLS outweigh exact cross-platform glyph matching | Revisit with a licensed, self-hosted brand font |

