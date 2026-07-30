# Workflow Contract

## Pipeline

```text
000 style lab (optional, any time)
    try an animation style on a sample -> USER GATE: approve -> save to styles/
001 generate ideas
    -> USER GATE: confirm topic + target duration; pick one concept
002 promote idea to script (narration + timed beat sheet, sized to duration)
    -> USER GATE: approve the script
003 script to storyboard (scene-by-scene, source-tagged, style assigned)
    -> USER GATE: approve the storyboard  (BUDGET GATE)
004 produce visuals (CODE_ANIM rendered free; AI scenes via fal)
    -> USER GATE: approve each scene (reroll/re-render rejects)
005 voiceover + music (TTS or human VO; music fit to final length)
    -> USER GATE: approve the narration + music
006 assemble video (stitch scenes + captions + VO + ducked music)
    -> deliver output/<project>/: final MP4 + shot list + assets
```

## Review gates (hard stops)

1. **Topic + duration confirmation** at the start of `001`. Both are required
   per-video inputs; if the user didn't supply them, ask before generating
   concepts.
2. **Idea selection** after `001`. The user picks the concept (and style) to build.
3. **Script approval** after `002`. Narration + beat sheet locked, reconciled to
   the target duration, before storyboarding.
4. **Storyboard approval** after `003`. Scenes, timings, source tags, and per-scene
   style locked before spending any generation budget. **This is the budget gate.**
5. **Asset approval** during `004` and `005`. Each scene, the narration, and the
   music are reviewed; rejects are re-rendered/rerolled in place, not versioned
   into new folders.

Never spend fal generation budget (stage 004 AI scenes, stage 005 TTS/music)
before gate 4. `CODE_ANIM` scenes render for free but are still shown for approval.

## Working files

```text
work/<project>/
├── 01-ideas/ideas.md
├── 02-script/script.md
├── 03-storyboard/storyboard.md
├── 04-visuals/
│   ├── specs/scene-<NN>.json      code-anim scene specs (CODE_ANIM)
│   ├── prompts/scene-<NN>.md      image/motion prompts (AI scenes)
│   └── scene-<NN>.mp4|png         rendered/generated assets
├── 05-audio/
│   ├── narration.txt              the VO script (plain, timed)
│   ├── voiceover.mp3              generated or human narration
│   └── music.mp3                  chosen/generated track (pre-fit)
└── 06-assemble/
    ├── timeline.txt               ordered beats + durations (assembly input)
    └── captions.srt               generated captions (optional)
```

`<project>` is a filesystem-safe name like `how-dns-works`.
`<NN>` is the zero-padded scene number from the storyboard.

## Deliverables

```text
output/<project>/
├── <project>.mp4        FINAL 1920×1080 render (VO + ducked music + captions)
├── scenes/scene-<NN>.mp4   approved per-scene clips (for re-editing)
├── audio/voiceover.mp3     final narration
├── audio/music.mp3         music fit to runtime
├── captions.srt            sidecar caption file
├── shot-list.md            editor handoff: order, timings, sources, on-screen text
└── script.md               final narration + copy
```

The final MP4 is watchable as-is. The `scenes/`, `audio/`, `captions.srt`, and
`shot-list.md` let a human reopen it in any editor (Premiere, Resolve, CapCut,
PowerPoint) to refine.

## Changing an approved artifact

Edit in place and re-run downstream only for what changed. If the storyboard
changes after visuals exist, re-render/regenerate only the affected scenes, then
re-assemble. Re-assembly is cheap (code + ffmpeg) — re-run it freely.
