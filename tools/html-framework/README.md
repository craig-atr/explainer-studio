# HTML render framework (the $0 web-quality engine)

Shared assets for the HTML/CSS/JS render path in `reference/code-animation.md`.
This is how "impressive $0" scenes (self-drawing charts, diagrams, live waveforms,
style morphs) are produced — web-quality motion, rendered locally, **no fal cost**.
Output is the same **1920×1080 / 30fps MP4** that `assemble_video.sh` expects, so
HTML scenes mix freely with `render_scene.py` (ffmpeg) scenes.

## Files

- **`_studio.css`** — base look: palette (CSS vars in `:root`), title-safe layout,
  typography helpers (`.h1/.h2/.kicker/.sub/.underline`), reusable components
  (`.card/.pill/.tag`), and the persistent cost `.meter`. Override the palette per
  scene by redefining the vars: `:root{ --accent:#F5A623; --bg0:#101826; }`.
- **`_anim.js`** — deterministic animation helpers on `window.A`: `seg`, `stag`,
  `fadeRise`, `fade`, `scaleIn`, `count`, easings, and `A.meter(...)`. Everything
  is a pure function of `t` (no `requestAnimationFrame`, no `Date`) so renders are
  reproducible.
- **`scene-template.html`** — copy this to start a new scene.

## Authoring a scene

1. Copy `scene-template.html` to `work/<project>/04-visuals/html/scene-NN.html`.
2. Build the DOM + CSS, then implement `window.seek(t)` positioning every element
   as a pure function of `t` (seconds). Set `window.DURATION` (seconds).
3. Render (the framework files are auto-copied next to your scene if missing):

   ```bash
   node tools/render_html.mjs --html work/<project>/04-visuals/html/scene-NN.html \
     --out work/<project>/04-visuals/scene-NN.mp4 --duration 8
   ```

   Flags: `--fps 30 --width 1920 --height 1080`, `--transparent` (alpha PNGs +
   qtrle `.mov` for overlays composited over an AI clip), `--keep-frames`.

## When to use which engine

- **ffmpeg (`render_scene.py`)** — quick title/bullets/kinetic/lower-third/
  Ken-Burns scenes. Zero setup.
- **HTML (`render_html.mjs`, this framework)** — hero scenes needing bezier easing,
  self-drawing SVG, real charts/waveforms, particles, or web fonts. Needs Node +
  Playwright Chromium (`npm install` at repo root, then `npx playwright install
  chromium`) — one-time.

Both are **$0**. Graduate specific hero scenes to HTML; keep the rest on ffmpeg.
