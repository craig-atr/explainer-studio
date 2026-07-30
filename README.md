# explainer-studio

An agent-driven pipeline for producing **explainer videos** — for presentations
and YouTube — one stage at a time, with a human review gate between every stage.

> **📖 New here? Start with the [User Guide](USERGUIDE.md).** A step-by-step,
> no-jargon walkthrough: what this is, how to make a video, how to pick a length,
> how to try and save animation styles, why most of it costs nothing, and which
> files to edit.

It follows the **Interpretable Context Methodology (ICM)**: the "program" is this
folder of staged markdown instructions plus a few deterministic tools. Claude Code
reads the applicable stage file, does the creative work, renders or generates when
needed, and stops at each review gate. It is a sibling of the `fb-ad-studio`
project and reuses the same fal.ai calling pattern.

## The pipeline

```text
000 style lab    try an animation style on a sample -> save it for reuse (any time)
001 ideas        topic + target length -> concepts       -> user picks
002 script       concept -> narration + timed beat sheet  -> user approves
003 storyboard   beat sheet -> scenes, source-tagged      -> user approves (budget gate)
004 visuals      CODE_ANIM rendered free; AI scenes via fal -> user approves each
005 audio        narration (TTS or human) + music fit to length -> user approves
006 assemble     stitch scenes + captions + VO + music -> final MP4 + handoff
```

Scenes are tagged by source: **`CODE_ANIM`** (rendered locally, **free**),
`AI_IMAGE`, `AI_CLIP` (fal, paid), or `SCREEN_CAP` (the human records real
UI/product/footage).

## Why this workflow

**Code before cost.** Most explainer visuals — titles, kinetic text, bullet
builds, lower-thirds, diagrams, Ken-Burns over stills — are rendered **for free**
by `tools/render_scene.py` (ffmpeg, no GPU, no API). Paid AI generation is reserved
for what only AI does well. A well-built explainer here often spends only on a
couple of scenes plus narration and music — sometimes **$0**.

**Pick your length.** You choose the final duration (30 s / 60 s / 90 s / 2–3
min); the narration word budget and scene count are sized to land on it.

**Reusable animation styles.** Try different looks in the **Style Lab**, and save
the ones you like to `styles/` so every future video can reuse them by name — a
consistent channel look with zero re-work.

**Background music that fits.** Music is always trimmed/looped to the exact final
runtime with a clean fade and ducked under the narration.

**Finished video + handoff.** Because explainer scenes are deterministic, the
pipeline **auto-assembles a real 1920×1080 MP4** (narration + music + captions) —
and still hands off every scene, the audio, captions, and a shot list so you can
refine it in any editor.

**Also:**
- **Human-in-the-loop and fully inspectable** — every step is a review gate, and
  the whole "program" is plain-English files you can open and edit.
- **The right AI model per shot** — image/video/TTS/music tools are model-agnostic
  (`--model`), no lock-in.
- **Cost transparency** — per-video spend and remaining balance (`tools/fal_cost.py`).
- **Correct sizing baked in** — every asset is validated against 16:9 / 1920×1080.

## Layout

```text
brand/            optional channel briefs (voice, audience, default style, assets)
styles/           reusable animation styles (code-native + AI-native) + samples
reference/        specs + methodology + fal setup + code-animation + stages
  video-specs.md      canonical 16:9 sizes, safe zones, duration budgets
  methodology.md      the explainer method + the code-vs-AI cost decision
  workflow.md         pipeline contract + review gates
  code-animation.md   the free local renderer + scene-spec schema
  fal-generation.md   fal.ai setup for image / video / TTS / music
  stages/             one file per stage, 000..006
  templates/          artifact templates the stages fill in
tools/            render_scene.py (free) + generate_* (fal) + fit_audio / assemble
work/             per-project working files (one folder per video)
output/           finished per-project deliverables (final MP4 + assets + shot list)
```

## Working directories

Each video gets one folder under `work/<project>/` with numbered subfolders
matching the stages (`01-ideas` … `06-assemble`). Finished deliverables are
assembled into `output/<project>/`.

## Quick start

1. (Optional) Set your fal.ai key for AI scenes / TTS / music — put it in a
   `.fal_key` file at the repo root, or `export FAL_KEY=...` (see
   `reference/fal-generation.md`). **All-code videos with a human voiceover need no
   key.**
2. Have `ffmpeg` on PATH (`scoop install ffmpeg` on Windows).
3. Tell Claude what you want, **including the topic and the length**, e.g.
   *"Make a 90-second explainer about how DNS works, clean-motion-graphics style."*
   Claude starts at stage 001 and walks the pipeline, pausing at each gate. If you
   don't state a length, Claude asks — it drives the whole build.

## Agent entry point

Agents: read `AGENTS.md` first. It defines the bootstrap order and stage routing.
