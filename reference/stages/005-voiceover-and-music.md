# Stage 005 — Voiceover & Music

## Objective

Produce the two audio tracks: **narration** (the spoken explanation) and
**background music fit to the final runtime**. Both are approved before assembly.

Read the approved `work/<project>/02-script/script.md` (the narration) and
`reference/fal-generation.md`.

## 1. Prepare the narration text

Write the exact spoken words (no stage directions) to
`work/<project>/05-audio/narration.txt`. This is the approved script's narration,
concatenated in play order. Keep it reconciled to the target duration.

## 2. Voiceover — generate, or use a human recording

**Option A — AI TTS (default):**

```bash
uv run tools/generate_voiceover.py \
  --text-file work/<project>/05-audio/narration.txt \
  --output work/<project>/05-audio/voiceover.mp3 \
  --voice <voice-id>
```

Pick a voice that fits the audience (see the model menu in
`reference/fal-generation.md`). Listen for pace and mispronunciations; fix by
editing the text (spell tricky terms phonetically) and regenerating.

**Option B — human VO (swap-in):** the user records narration and drops
`voiceover.mp3` into `work/<project>/05-audio/`. Skip the tool entirely.

**Timing check:** if the VO runs longer than the target, the script is too long —
tighten it (stage 002) rather than speeding the read. The final runtime follows
the assembled scenes; narration should sit comfortably within it.

## 3. Background music (fit to length)

**Generate** an instrumental bed near the runtime:

```bash
uv run tools/generate_music.py \
  --prompt "calm minimal corporate underscore, soft pads, no heavy drums" \
  --duration <target_seconds> \
  --output work/<project>/05-audio/music.mp3
```

Or **use a licensed track** the user provides — drop it in as `music.mp3`. Prefer
**instrumental, low-distraction** beds; music sits *under* narration.

Music is fit to the **exact** final length (loop/trim + fade) during assembly by
`fit_audio.sh`, which `assemble_video.sh` calls automatically — so the music
always matches the video length. You can preview the fit standalone once scene
lengths are known:

```bash
bash tools/fit_audio.sh <project> <seconds>   # -> work/<project>/05-audio/mix.m4a
```

## Review gate

Play/describe the narration and the music choice for approval. On "music too
busy / wrong mood," regenerate with a revised prompt or swap the track. Do not
assemble until narration + music are approved.

## Note

Narration + ducked music are mixed to a single track at exact length in stage 006;
you don't pre-mix here unless previewing.
