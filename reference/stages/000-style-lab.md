# Stage 000 — Style Lab (try & save animation styles)

## Objective

Let the user **experiment with an animation style** on a small sample and, when
they like it, **promote it into `styles/`** so every future video can reuse it by
name. Run this any time — before a video to pick its look, or standalone to grow
the style library.

Read `identity.md`, `rules.md`, `styles/README.md`, `reference/code-animation.md`,
and (for AI-native styles) `reference/fal-generation.md`.

## 1. Frame the style

Determine with the user:

- `STYLE_NAME`: filesystem-safe, e.g. `clean-motion-graphics`, `papercraft`.
- **Engine class:** `code-native` (rendered by `render_scene.py` — free),
  `AI-native` (prompt fragments for the image/video tools), or `hybrid` (code
  text/diagrams over AI backdrops). Prefer code-native when the look allows — it's
  free, crisp, and instantly editable.
- **Look:** palette (bg / fg / muted / accent hexes), typography feel, motion feel
  (calm vs. punchy), and any signature device (halftone, grain, hand-drawn).

## 2. Build a sample scene (one, cheap)

Produce **one** representative sample so the user can judge the look — usually a
title or a bullets scene.

- **code-native:** write a `styles/samples/<style>.style.json` (palette + sizes)
  and a throwaway scene spec, then:

  ```bash
  uv run tools/render_scene.py --style styles/samples/<style>.style.json \
    --spec styles/samples/<style>-sample.json \
    --output styles/samples/<style>-sample.mp4
  ```

- **AI-native / hybrid:** write the candidate prompt fragments and generate **one**
  still (stage-004 image tool) as the sample. Don't fan out; one candidate settles
  the look. This spends a little fal budget — confirm first.

Show the sample (extract a frame for stills, or describe the motion).

## Review gate

Present the sample and ask: **approve, tweak, or discard.** Iterate in place on
"tweak" (adjust palette/prompt, re-render the one sample). Do not save a style the
user hasn't approved.

## 3. Promote to the library

On approval, write `styles/<style>.md` from `styles/_template.md` capturing:

- the engine class and when to use the style;
- the exact **palette + type** (and, for code-native, the committed
  `styles/<style>.style.json`);
- for AI-native/hybrid, the **prompt fragments** to append for image/video so the
  look stays consistent scene to scene;
- how each source type (`CODE_ANIM` / `AI_IMAGE` / `AI_CLIP`) should look in this
  style;
- the approved sample path.

Add a one-line entry to `styles/README.md`. The style is now selectable by name in
stage 003 (`--style styles/<style>.style.json` for code-native; prompt fragments
for AI-native).

## Done

Report the saved style path and remind the user they can now say "use the
`<style>` style" on any future video.
