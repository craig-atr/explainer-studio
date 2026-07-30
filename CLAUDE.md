# CLAUDE.md — explainer-studio

This is an **ICM workspace** for **explainer videos** (presentations and
YouTube). The agent bootstrap and stage routing live in `AGENTS.md`, imported
below so it loads automatically each session.

@AGENTS.md

## Notes for Claude Code

- Follow `AGENTS.md` for the pipeline; `identity.md`, `rules.md`, the chosen
  animation style under `styles/`, the topic brief under `brand/`,
  `reference/video-specs.md`, `reference/methodology.md`, and
  `reference/code-animation.md` are the contract.
- **Honor the review gates** in `reference/workflow.md` — stop for approval before
  promoting an artifact or spending fal.ai budget (stages 004/005).
- **Code before cost.** Default text/diagram/data/title scenes to `CODE_ANIM`
  (free, via `tools/render_scene.py`). Only reach for fal image/video when AI
  genuinely earns it. See the code-vs-AI heuristic in `reference/methodology.md`.
- **Two required per-video inputs:** the **topic** (what we're explaining) and the
  **target duration**. If either is missing, ask before generating concepts.
- Generation tools run under `uv` (e.g. `uv run tools/generate_image.py --help`)
  and need a fal.ai key (`FAL_KEY` env or `.fal_key`). If no key is available,
  render the code scenes and stop at the AI scenes — never fake assets.
- ffmpeg tools need `ffmpeg`/`ffprobe` on PATH (or scoop shims). Check
  `ffmpeg -version` first; ask before installing anything.
- One video, one folder under `work/<project>/`; edit in place, don't fork `-v2`.
- A style the user likes gets saved to `styles/<name>.md` so future videos can
  reuse it by name.
