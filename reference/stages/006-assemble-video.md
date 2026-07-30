# Stage 006 — Assemble Video (final render + handoff)

## Objective

Assemble the approved scenes + narration + music (+ captions) into the finished
**1920×1080 MP4**, and package the re-editable assets and a shot list so a human
can refine it in any editor. This stage produces the **deliverable**.

Read the approved storyboard, the approved scenes (stage 004), the approved audio
(stage 005), and `reference/video-specs.md`. Use `reference/templates/shot-list.md`.

## 1. Set the scene order

By default `assemble_video.sh` plays all `work/<project>/04-visuals/scene-*.mp4`
in sorted order. To override order (or exclude a scene), write bare scene
filenames, one per line, to `work/<project>/06-assemble/timeline.txt`:

```text
scene-01.mp4
scene-02.mp4
scene-03.mp4
```

## 2. Author captions (recommended)

Write `work/<project>/06-assemble/captions.srt` from the storyboard's **exact
scene timings** and narration (they're already timed — just transcribe each
scene's narration into its time window; ≤ 2 lines, ≤ ~42 chars/line). The
assembler burns them in. Skip with `CAPTIONS=0` if not wanted.

## 3. Assemble

```bash
bash tools/assemble_video.sh <project>
```

This: normalizes + concatenates the scenes to a silent 1920×1080/30fps master;
measures its exact length; calls `fit_audio.sh` to fit **narration + ducked music
to that length** with a clean fade; burns captions if present; muxes; and stages
deliverables into `output/<project>/`.

Confirm the final runtime lands within ±10% of the target duration. If it's off,
the fix is usually in the script/scene durations (stage 002/003), then re-run
assembly (it's free and fast — re-run freely).

## 4. Write the shot list + copy

Author `output/<project>/shot-list.md` (`reference/templates/shot-list.md`): the
ordered timeline (id, in–out, source, asset/capture, on-screen text, audio cue),
any `SCREEN_CAP` capture instructions, and export notes. Copy the final narration
+ on-screen copy to `output/<project>/script.md`.

## 5. Deliverable folder

```text
output/<project>/
├── <project>.mp4        FINAL 1920×1080 render (VO + ducked music + captions)
├── scenes/scene-<NN>.mp4   approved per-scene clips (re-editing)
├── audio/voiceover.mp3     final narration
├── audio/music.mp3         music (pre-fit source)
├── captions.srt            sidecar captions
├── shot-list.md            editor handoff
└── script.md               final narration + on-screen copy
```

`assemble_video.sh` stages the MP4, `scenes/`, `audio/`, and `captions.srt`; you
author `shot-list.md` and `script.md`.

## 6. Cost report (if any AI scenes/audio were generated)

```bash
uv run tools/fal_cost.py snapshot --campaign <project> --label end
uv run tools/fal_cost.py report   --campaign <project>
```

Report **cost to create this video** and **current fal.ai balance**. If the video
was all-`CODE_ANIM` with a human VO, generation cost is $0 — say so. If no admin
key (403), note cost tracking wasn't available and point to the dashboard.

## Done

Report: the deliverable path, the final runtime vs. target, the code-vs-AI split
(how many free vs. paid scenes), any `SCREEN_CAP` shots the human still needs, any
size caveats, and the **cost + fal.ai balance**.
