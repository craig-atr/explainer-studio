# Code Animation (the free renderer)

Most explainer scenes are text, titles, lists, diagrams, data, and motion over a
still — all of which render **for free, locally, with `tools/render_scene.py`**
(ffmpeg only, no fal.ai). This is the default producer for `CODE_ANIM` scenes and
the main reason an explainer here is cheap. Reserve paid AI generation for what
only AI does well (see the code-vs-AI heuristic in `reference/methodology.md`).

Every scene renders to a **1920×1080 / 30 fps silent MP4** (audio is added in
stage 006 assembly). Scenes drop straight into `assemble_video.sh`.

## Usage

```bash
uv run tools/render_scene.py \
  --spec work/<project>/04-visuals/specs/scene-01.json \
  --output work/<project>/04-visuals/scene-01.mp4
```

Optional flags: `--style styles/<name>.style.json` (merge a code-native style's
palette/fonts under the spec), `--width/--height/--fps`, `--font PATH`,
`--dry-run` (print the ffmpeg command without running).

## Scene spec (JSON)

One JSON file per scene. Common fields (all optional except `kind`):

| Field | Meaning |
| --- | --- |
| `kind` | `title` \| `bullets` \| `kinetic` \| `lower_third` \| `image` \| `background` |
| `duration` | seconds (default 4.0) |
| `bg` | `"#RRGGBB"` **or** `{"gradient": ["#0E1116", "#1B2A4A"], "speed": 0.05}` |
| `fg` | primary text color (default `#FFFFFF`) |
| `muted` | secondary text color (default `#9AA4B2`) |
| `accent` | accent color for underlines / markers / emphasis |
| `fade` | fade-in seconds (default 0.4) |
| `margin` | title-safe margin fraction (default 0.06) |
| `*_size` | `title_size`, `subtitle_size`, `body_size`, `heading_size`, `lower_title_size`, `lower_sub_size` |

Use `|` inside any text value to force a line break.

### Kinds

**title** — big centered title with an accent underline; optional subtitle.
```json
{ "kind": "title", "duration": 3,
  "title": "How DNS Works", "subtitle": "The internet's address book, in 90 s",
  "bg": {"gradient": ["#0E1116", "#1B2A4A"]}, "accent": "#3DDC97" }
```

**bullets** — optional heading + list items that **build in one at a time**,
spread across the scene. Left-aligned inside the safe margin.
```json
{ "kind": "bullets", "duration": 6, "heading": "Three steps",
  "items": ["Browser asks a resolver", "Resolver walks the tree", "Returns the IP"],
  "accent": "#3DDC97" }
```

**kinetic** — centered lines that stagger in and stack. Prefix a line with `*`
to render it in the accent color (emphasis).
```json
{ "kind": "kinetic", "duration": 3.5,
  "lines": ["Every website", "has a number.", "*DNS finds it."],
  "bg": "#101826", "accent": "#F5A623" }
```

**lower_third** — a labeled bar in the lower band (name + role/label). Composite
it as its own scene, or over an image scene.
```json
{ "kind": "lower_third", "duration": 4,
  "title": "Recursive resolver", "subtitle": "the middleman that does the asking" }
```

**image** — Ken-Burns pan/zoom over a still (`src` path required), optional
caption bar. This is how an `AI_IMAGE` still becomes motion **without** paying for
a video clip. `motion`: `in` (default) | `out` | `left` | `right`.
```json
{ "kind": "image", "duration": 5, "src": "work/<project>/04-visuals/scene-03.png",
  "motion": "in", "caption": "The root, TLD, and authoritative servers" }
```

**background** — a solid or animated-gradient plate (use as a base or filler).
```json
{ "kind": "background", "duration": 4, "bg": {"gradient": ["#0E1116", "#20304F"]} }
```

## Code-native styles

A code-native style (e.g. `styles/clean-motion-graphics.md`) ships a small
`styles/<name>.style.json` holding its palette and type sizes. Pass it with
`--style` and every scene inherits the look; the per-scene spec only carries
content and overrides. This keeps a whole video visually consistent and lets a
future video reuse the style by pointing at the same file.

```bash
uv run tools/render_scene.py --style styles/clean-motion-graphics.style.json \
  --spec .../scene-01.json --output .../scene-01.mp4
```

## Extending the renderer

New scene kinds are added in `render_scene.py`'s `render()` dispatch as ffmpeg
`drawtext`/`drawbox`/`zoompan` filters. Keep additions deterministic and
title-safe. Candidate additions: `callout` (label + pointer over an image),
`chart` (animated bars from data), `code` (syntax-tinted code reveal),
`compare` (before/after wipe).

## HTML/CSS/JS engine (richer motion, still $0)

The ffmpeg engine covers most scenes with zero setup. For **web-quality motion**
(bezier easing, SVG morphs, self-drawing charts, live waveforms, particles, custom
web fonts), use the **HTML renderer `tools/render_html.mjs`** — it drives a
headless Chromium to screenshot each frame deterministically and encodes the
**same 1920×1080 / 30fps MP4** assembly expects, so you can mix engines per scene.
Cost stays **$0** (local render); the tradeoff is a one-time Node + Chromium
install and a slower per-scene render.

**Setup (one-time):** `npm install` at the repo root, then
`npx playwright install chromium`.

**Shared framework:** `tools/html-framework/` holds the reusable look + helpers —
`_studio.css` (palette CSS-vars, title-safe layout, typography, cost meter),
`_anim.js` (`window.A` deterministic helpers), and `scene-template.html` to copy.
See `tools/html-framework/README.md`. Each scene is a self-contained HTML page that
sets `window.DURATION` and implements `window.seek(t)` positioning every element as
a pure function of `t` (no rAF/Date, so renders are reproducible). The framework
files are auto-provisioned next to your scene the first time you render it.

```bash
# copy the template, edit, then render (framework auto-copied if missing):
node tools/render_html.mjs \
  --html work/<project>/04-visuals/html/scene-NN.html \
  --out work/<project>/04-visuals/scene-NN.mp4 --duration 8
# --transparent -> alpha PNGs + qtrle .mov, for overlays composited over an AI clip
```

Override the palette per style by redefining the CSS vars in a scene's `<style>`
(e.g. `:root{ --accent:#F5A623; --bg0:#101826; }`). Graduate specific hero scenes
to this engine; keep quick title/bullet scenes on `render_scene.py`.
