# fal.ai Generation Setup

Four generation surfaces call fal.ai: **images** (stage 004), **video** (stage
004), **voiceover/TTS** (stage 005), and **music** (stage 005). All tools live in
`tools/` and share the same auth. **Code-animation scenes never touch fal** — they
render for free locally (see `reference/code-animation.md`). Spend fal budget only
where AI earns it (the code-vs-AI heuristic in `reference/methodology.md`).

## One-time setup

1. Get a fal.ai API key: https://fal.ai/dashboard/keys (add billing — models are
   pay-per-call).
2. Provide the key one of two ways. Tools check `FAL_KEY` first, then a `.fal_key`
   file at the repo root:

   ```powershell
   $env:FAL_KEY = "your-key-here"        # PowerShell, per session
   ```

   ```text
   C:\explainer-studio\.fal_key          # or a local file (gitignored)
   ```

3. No system Python needed. Tools run under `uv`:

   ```bash
   uv run tools/generate_image.py --help
   ```

   Any Python 3.9+ also works (tools use only the standard library).

## Image generation (stage 004 — `AI_IMAGE`)

`tools/generate_image.py` posts a prompt plus optional reference/anchor images to
a fal image model and saves the result. Synchronous (`https://fal.run`). **Default
aspect is 16:9.**

```bash
uv run tools/generate_image.py \
  --prompt-file work/how-dns-works/04-visuals/prompts/scene-03.md \
  --output work/how-dns-works/04-visuals/scene-03.png \
  --aspect-ratio 16:9 \
  --resolution 2K
```

Optional `--anchor path.png` (repeatable) passes reference images — a brand logo,
a prior scene, or a style sample to hold identity/look. `--num-images N` returns
multiple candidates; `--seed N` for reproducibility.

**Two endpoints — pick by whether you have an anchor:**

- **No anchor (new image from scratch):** text-to-image model
  `--model fal-ai/nano-banana-pro` (no `/edit`). Accepts `--aspect-ratio 16:9`,
  `--resolution 2K`.
- **With anchor(s) (hold a look, reuse a prior frame, or edit a still):** default
  `fal-ai/nano-banana-pro/edit` — best identity/style consistency across
  references. This is how you keep an AI-native style consistent scene to scene:
  pass a style sample as `--anchor`.

| Model id | Notes |
| --- | --- |
| `fal-ai/nano-banana-pro/edit` | **Default.** Best consistency across references. `--aspect-ratio`, `--resolution`. |
| `fal-ai/bytedance/seedream/v4.5/edit` | Strong high-res + layout adherence. |
| `fal-ai/flux-pro/kontext` | Cheaper context editing for targeted iteration. |

**Never bake heading/narration text into an image** — models render text
unreliably. Generate a clean plate; add text with `CODE_ANIM` where it's crisp.

Editing models don't always honor an exact pixel canvas — `--aspect-ratio 16:9`
gets the proportions; validate the saved file is 1920×1080 (or close, then let the
assembler normalize) before handoff. See `reference/video-specs.md`.

## Video generation (stage 004 — `AI_CLIP`)

`tools/generate_video.py` is **model-agnostic**: it sends `prompt` + `image_url`
plus only the OPTIONAL params you pass, so any fal video model works via
`--model`. Video is slow (minutes) and the **most expensive** step — reserve it
for motion only AI can do. It uses fal's **queue API**.

### Video model menu (verify the exact endpoint/schema before first use — fal changes them)

| Model (`--model`) | Best for | Notes / params |
| --- | --- | --- |
| `fal-ai/veo3.1/image-to-video` | **Premium hero motion, detail/text retention** | `--duration 4s/6s/8s`, `--resolution 1080p`, `--aspect-ratio 16:9`, `--generate-audio false`. ~$1.25 / 4s. Exact 1920×1080. |
| `fal-ai/bytedance/seedance/v1.5/pro/image-to-video` | **Detail stability, controlled motion, start+end frames** | `--end-image end.png --end-image-field end_image_url`. **Confirm aspect — pass `--aspect-ratio 16:9`.** ~$0.45 / 5s. |
| `fal-ai/minimax/hailuo-02/...` | **Human body / gesture motion** | Fast, natural limbs. |
| `fal-ai/kling-video/v2.5-turbo/pro/image-to-video` | **Cheap volume motion** | `--duration 5/10`, `--cfg-scale 0.5`, `--negative-prompt "..."`. ~$0.40 / 5s. |

```bash
# Veo 3.1 (default): premium, audio off (music is added in assembly)
uv run tools/generate_video.py --image scene-05.png --prompt-file p.md \
  --output scene-05.mp4 --duration 4s --resolution 1080p --aspect-ratio 16:9 --generate-audio false

# Kling: cheaper motion
uv run tools/generate_video.py --model fal-ai/kling-video/v2.5-turbo/pro/image-to-video \
  --image scene-05.png --prompt-file p.md --output scene-05.mp4 --duration 5 --cfg-scale 0.5
```

- Only params you pass are sent — a model that lacks `cfg_scale` won't get it.
- `--generate-audio false` for Veo (narration + music are added in assembly).
- `--param key=value` is an escape hatch for any model-specific field.

`ffmpeg`/`ffprobe` spot-check clips. Extract a late frame to audit drift:
`ffmpeg -ss 4 -i clip.mp4 -frames:v 1 frame.png`.

## Voiceover / narration (stage 005 — TTS)

`tools/generate_voiceover.py` is **model-agnostic** TTS: sends the narration text
plus only the params you pass. **Swappable for a human recording** — drop a
`voiceover.mp3` into `work/<project>/05-audio/` and skip this tool.

### TTS model menu (verify endpoint/voice ids before first use)

| Model (`--model`) | Notes |
| --- | --- |
| `fal-ai/elevenlabs/tts/multilingual-v2` | Natural, expressive; many voices (`--voice`). |
| `fal-ai/playai/tts/v3` | Fast, good default narration voices. |
| `fal-ai/kokoro` | Cheap/open voices. |

```bash
uv run tools/generate_voiceover.py \
  --text-file work/how-dns-works/05-audio/narration.txt \
  --output work/how-dns-works/05-audio/voiceover.mp3 \
  --voice <voice-id>
```

Match the narration pace to the target (~150 wpm). If the generated VO is longer
than the target, tighten the script (don't speed up the read).

## Music generation (stage 005)

`tools/generate_music.py` is **model-agnostic** and takes a **`--duration`** so
the track is generated near the final runtime (then `fit_audio.sh` trims it to the
exact length with a fade). You can also skip generation and pass any licensed
track straight to `fit_audio.sh`.

### Music model menu (verify endpoints before first use)

| Model (`--model`) | Notes |
| --- | --- |
| `cassetteai/music-generator` | Fast text-to-music; length control. |
| `fal-ai/stable-audio` | Text-to-audio, good for beds/ambience. |
| `fal-ai/minimax-music` | Song/structured music from a prompt. |

```bash
uv run tools/generate_music.py \
  --prompt "calm minimal corporate underscore, soft synth pads, no drums build" \
  --duration 60 \
  --output work/how-dns-works/05-audio/music.mp3
```

Prefer **instrumental, low-distraction** beds that sit under narration. The
assembler ducks music beneath speech automatically.

## Cost tracking + balance (`tools/fal_cost.py`)

fal doesn't return per-call cost, so cost is measured as the balance drop across a
project's generations.

**Setup (one-time):** the billing endpoint needs a **billing-scoped admin key**
(your normal generation key returns 403). Create one at
https://fal.ai/dashboard/keys and save it to `.fal_admin_key` (gitignored), or set
`FAL_ADMIN_KEY`. The tool prefers the admin key and falls back to `.fal_key`.

```bash
uv run tools/fal_cost.py balance                                  # current balance
uv run tools/fal_cost.py snapshot --campaign <p> --label start    # stage 004, pre-gen
uv run tools/fal_cost.py snapshot --campaign <p> --label end      # stage 006
uv run tools/fal_cost.py report   --campaign <p>                  # spend + balance
```

Snapshots log to `work/<project>/cost-log.jsonl`. Because most scenes are
`CODE_ANIM` (free), a well-built explainer often spends only on a few AI scenes +
TTS + music. Without an admin key the tool 403s gracefully; point to the
dashboard.

## Cost discipline

- **Default to `CODE_ANIM`.** Every scene you can render in code is $0.
- Never generate a full storyboard before it's approved (gate 4).
- Generate one candidate first; fan out `--num-images` only after the look is set.
- Reroll rejects in place; don't accumulate versioned folders.
