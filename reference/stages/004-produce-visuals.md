# Stage 004 — Produce Visuals

## Objective

Produce one correctly-sized 16:9 clip for every scene in the approved storyboard:
render `CODE_ANIM` scenes **free** with `render_scene.py`, and generate `AI_IMAGE`
/ `AI_CLIP` scenes with fal. Present each for approval; re-render/reroll rejects in
place. `SCREEN_CAP` scenes are captured by the human (the shot list tells them
what).

Read the approved storyboard, the chosen `styles/<style>.md`,
`reference/code-animation.md`, `reference/video-specs.md`, and (for AI scenes)
`reference/fal-generation.md`.

## 0. Cost baseline (only if generating AI scenes)

If any scene is `AI_IMAGE`/`AI_CLIP`, snapshot the fal balance first (needs an
admin key — see `reference/fal-generation.md`):

```bash
uv run tools/fal_cost.py snapshot --campaign <project> --label start
```

If it 403s (no admin key), skip and note cost tracking is unavailable — don't
block on it. Projects that are all-`CODE_ANIM` spend nothing here.

## 1. Render CODE_ANIM scenes (free — do these first)

For each `CODE_ANIM` scene, write a scene spec JSON to
`work/<project>/04-visuals/specs/scene-<NN>.json` (schema in
`reference/code-animation.md`), then render:

```bash
uv run tools/render_scene.py \
  --style styles/<style>.style.json \
  --spec work/<project>/04-visuals/specs/scene-<NN>.json \
  --output work/<project>/04-visuals/scene-<NN>.mp4
```

Pass `--style` for a code-native style so the palette/type stay consistent. Set
each spec's `duration` to the storyboard timing. These cost nothing — iterate
freely.

## 2. Generate AI scenes (only where the storyboard tagged them)

For `AI_IMAGE`: write an image prompt (`reference/templates/image-prompt.md`,
include the style's fragments; **no baked heading text**) to
`work/<project>/04-visuals/prompts/scene-<NN>.md`, then:

```bash
uv run tools/generate_image.py \
  --prompt-file work/<project>/04-visuals/prompts/scene-<NN>.md \
  --output work/<project>/04-visuals/scene-<NN>.png \
  --aspect-ratio 16:9 --resolution 2K
```

Then give the still motion **for free** with a `CODE_ANIM` `image` scene (Ken
Burns) rather than paying for a clip:

```bash
# spec kind:"image", src: the .png above -> scene-<NN>.mp4
uv run tools/render_scene.py --spec .../specs/scene-<NN>.json --output .../scene-<NN>.mp4
```

For `AI_CLIP` (reserve for motion only AI can do): write a motion prompt
(`reference/templates/motion-prompt.md`) and animate the still:

```bash
uv run tools/generate_video.py \
  --image work/<project>/04-visuals/scene-<NN>.png \
  --prompt-file work/<project>/04-visuals/prompts/scene-<NN>.md \
  --output work/<project>/04-visuals/scene-<NN>.mp4 \
  --aspect-ratio 16:9 --generate-audio false
```

Start with one candidate; fan out only after the look is dialed in. Add
`--anchor` (a style sample or prior scene) to hold the style consistent.

## 3. Validate size

```bash
uv run tools/validate_visuals.py --project <project>
```

Confirm every scene MP4 (and any still) is 16:9 / 1920×1080. Fix or note caveats
before assembly. Never promote a wrong-aspect asset.

## 4. Present each for approval

Show the user each scene against its storyboard entry (extract a frame for a quick
look: `ffmpeg -ss <t> -i scene-<NN>.mp4 -frames:v 1 frame.png`). On rejection,
translate feedback into precise spec/prompt edits, re-render/reroll, and
**replace** the file (no versioned folders).

## Review gate

Every scene needs an approved clip before stage 005. If you snapshotted cost, note
spend so far.
