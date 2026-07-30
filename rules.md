# Standing Rules

These apply to every stage. Stage files add specifics.

## Process

1. **Honor the review gates.** See `reference/workflow.md`. Stop and ask for
   explicit approval before promoting an artifact or spending generation budget.
2. **One video, one folder.** All working files live under `work/<project>/` in
   the numbered subfolder for the stage. Do not scatter files.
3. **Replace, don't fork.** When the user requests changes, edit the artifact in
   place and re-render. Do not create `-v2`, `-final`, `-final2` folders.
4. **Infer first, ask only for what you can't.** Pull defaults from the topic
   brief, the chosen style, and prior artifacts. Convert vague requests into
   concrete choices and show them, rather than interrogating.
5. **Topic and target duration are required per-video inputs.** When starting a
   new video, the user supplies **what we're explaining** and **how long the
   final video should be**. If either is missing, **ask before generating
   concepts** — do not silently guess a length. See
   `reference/stages/001-generate-ideas.md`.

## Creative

6. **Follow the methodology.** `reference/methodology.md` is authoritative for
   explainer structure (hook → context → the explanation → payoff/CTA), pacing,
   duration budgeting, and the code-vs-AI decision.
7. **Clarity first.** Lead with the single thing the viewer should understand.
   One idea per scene. Plain language over jargon; define a term the first time
   it appears.
8. **Match the chosen style.** Every video runs on a style from `styles/`. Keep
   color, type, and motion consistent scene to scene. If no style is chosen,
   propose one (or run the Style Lab, `000-style-lab.md`).

## Cost discipline (code before fal)

9. **Prefer code animation.** Default any text / title / bullet / diagram / data
   / lower-third / callout / Ken-Burns-over-still scene to `CODE_ANIM` (rendered
   free by `tools/render_scene.py`). Only tag a scene `AI_CLIP` / `AI_IMAGE` when
   AI motion or illustration genuinely earns the cost.
10. **Generate one candidate first.** Dial the look in on a single generation
    before fanning out. Never generate the whole storyboard before it's approved.

## Sizing (never skip)

11. **Every asset matches the placement spec.** Default **16:9, 1920×1080, 30
    fps**. Render/generate at the exact aspect ratio; validate dimensions before
    handing off. See `reference/video-specs.md`.
12. **Respect the title-safe area.** Keep text and key elements inside the safe
    margins in the specs file (important for slide projection and TV playback).

## Audio

13. **Narration and music are part of the deliverable.** Narration is generated
    (model-agnostic TTS) or supplied by the human; **background music is always
    fit to the final runtime** with a clean fade. Music sits under narration
    (ducked), never fighting it.

## Honesty

14. **Report what actually happened.** If a render failed, a size is wrong, a
    generation needs a reroll, or a fact needs checking, say so plainly with the
    evidence.
