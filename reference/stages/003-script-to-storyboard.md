# Stage 003 — Script to Storyboard

## Objective

Expand the approved script's beat sheet into a concrete **scene-by-scene
storyboard**. Each scene is a fully specified shot: timing, visual, on-screen
text, narration span, source type, assigned style, and enough detail to render it
(`CODE_ANIM` scene spec) or generate it (image/motion prompt) in stage 004.

Read `work/<project>/02-script/script.md`, the chosen `styles/<style>.md`,
`reference/video-specs.md`, and `reference/code-animation.md`. Use
`reference/templates/storyboard.md`.

## 1. Break the beat sheet into scenes

Assign each scene a zero-padded id (`01`, `02`, …) in play order and define:

- `id` and `time` range (must chain with no gaps and total the target duration)
- `narration`: the words spoken over this scene (from the script)
- `source`: `CODE_ANIM` | `AI_IMAGE` | `AI_CLIP` | `SCREEN_CAP`
- `visual`: concrete description of the shot
- `text_overlay`: exact on-screen words (or `none`), inside the title-safe area
- `motion`: for `CODE_ANIM`, the scene kind + what animates; for `AI_CLIP`, what
  moves; for `AI_IMAGE`, the Ken-Burns move; for `SCREEN_CAP`, what to capture
- `style`: the `styles/<name>` this scene uses

## 2. Apply the code-vs-AI split (the budget decision)

Default every text / list / diagram / data / title / lower-third / motion-over-a-
still scene to **`CODE_ANIM`** (free). Only tag `AI_IMAGE`/`AI_CLIP` where AI
genuinely earns it (rich illustration, organic motion, photoreal). Tag real
UI/product/person scenes `SCREEN_CAP` with capture instructions. **Never bake
heading/narration text into an AI generation** — that text is a `CODE_ANIM`
overlay. Summarize the split and the implied cost.

## 3. Make each scene producible

- **`CODE_ANIM`:** pick the `render_scene.py` kind (`title` / `bullets` /
  `kinetic` / `lower_third` / `image` / `background`) and note the content fields.
  The spec JSON is written in stage 004.
- **`AI_IMAGE` / `AI_CLIP`:** make the visual description specific enough to
  become a strong prompt (subject, composition, lighting, the style's fragments).
  Note any anchor (a style sample, a prior scene) for consistency.
- **`SCREEN_CAP`:** write clear capture instructions (what app/screen, resolution
  16:9, rough length).
- Confirm every scene targets 16:9 / 1920×1080.

## 4. Write and present

Save to `work/<project>/03-storyboard/storyboard.md`. Present the scene list as a
compact table (id, time, source, style, visual, overlay) plus the capture list for
any `SCREEN_CAP` scenes and the cost summary (paid scenes only).

## Review gate

This is the **budget gate**. Get explicit storyboard approval before stage 004 —
no fal generation happens until scenes, timings, source tags, and styles are
locked. `CODE_ANIM` scenes are free but still get approved. Revise in place on
feedback.
