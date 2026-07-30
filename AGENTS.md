# AGENTS.md

## Agent bootstrap

Before running any stage, read these in order:

1. `identity.md` — what this project is and its non-negotiables
2. `rules.md` — standing rules for every stage
3. `styles/<style>.md` — the animation style for this video (run
   `reference/stages/000-style-lab.md` if none is chosen yet)
4. `reference/video-specs.md` — sizes, safe zones, encoding, duration budgets
5. The applicable stage file under `reference/stages/`

`reference/methodology.md` is the distilled explainer-building method (structure,
pacing, and the code-vs-AI cost decision); read it once so the creative choices in
every stage make sense. `reference/code-animation.md` documents the free local
renderer that most explainer scenes use.

## Stage routing

| Request | Start at |
| --- | --- |
| A full explainer from scratch | `reference/stages/001-generate-ideas.md` |
| "Try / save an animation style" | `reference/stages/000-style-lab.md` |
| "I have the idea, write the script" | `002-promote-idea-to-script.md` |
| "Turn this script into a storyboard" | `003-script-to-storyboard.md` |
| "Produce the visuals for the storyboard" | `004-produce-visuals.md` |
| "Add narration and music" | `005-voiceover-and-music.md` |
| "Assemble the final video" | `006-assemble-video.md` |

For a complete explainer request, start at `001` and continue through the
pipeline in `reference/workflow.md`. Do not treat each stage as an unrelated
standalone task unless the user explicitly asks for only that operation.

## Review gates

Stop and get explicit user approval at each gate defined in
`reference/workflow.md`. Never promote an artifact to the next stage without it.
Generation stages (fal image / video / music / TTS in `004` and `005`) cost money
per call — never batch-generate a whole storyboard without the storyboard being
approved first. **Code-animation scenes render for free**, but still show them for
approval.

## Local tooling

Rendering and generation run through tools under `tools/`. The Python tools run
under `uv` (no system Python install required); the shell/render tools need
`ffmpeg`.

```bash
# free, local code animation (most explainer scenes)
uv run tools/render_scene.py --help

# fal.ai generation (only where AI earns the cost)
uv run tools/generate_image.py --help
uv run tools/generate_video.py --help
uv run tools/generate_music.py --help
uv run tools/generate_voiceover.py --help

# audio fit + final assembly (ffmpeg)
bash tools/fit_audio.sh
bash tools/assemble_video.sh <project>
```

Setup, API key, and models are in `reference/fal-generation.md`. The ffmpeg tools
(`render_scene.py`, `fit_audio.sh`, `assemble_video.sh`) need `ffmpeg`/`ffprobe`;
check with `ffmpeg -version` and ask before installing.

If no generation path is available (no fal key), **code-animation scenes still
render**; stop only at the AI scenes and explain the missing capability rather
than faking assets.

## Documentation changes

When you change the workflow contract, update every affected document so paths,
handoffs, review gates, and templates stay consistent.
