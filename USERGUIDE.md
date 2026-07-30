# explainer-studio — User Guide

A step-by-step guide to making explainer videos with this project — written for
someone who has **never heard of "ICM"** and just wants to get a video made.

---

## 1. What this actually is

`explainer-studio` is an **assistant you talk to** that turns a topic into a
finished explainer video. You chat with **Claude Code** inside this folder and it
walks a fixed pipeline with you:

```
idea  →  script  →  storyboard  →  visuals  →  narration + music  →  finished video
```

At each step it stops and asks for your approval before spending money or moving
on. The result is a **1920×1080 MP4** (the standard size for YouTube and slide
decks) at the length you chose — plus all the source pieces so you (or an editor)
can refine it.

Unlike a pure AI-video tool, **most scenes here are drawn by code, for free** —
only the parts that truly need AI cost anything.

---

## 2. "ICM" in plain English (skip the theory)

- Instead of an app with buttons, the "program" is a **folder of plain-English
  instruction files** (`reference/stages/000…006`), a few **small tools**
  (`tools/`), and **human review gates**.
- You run it by **chatting with Claude Code**. Claude reads the instruction file
  for the current step, does the creative work, renders or generates when needed,
  and **stops to ask for your OK**.
- **Everything is a readable text file you can open and edit.** Want it to behave
  differently? Edit the instructions — in English.

Inspectable, editable, human-in-the-loop. That's the whole idea.

---

## 3. The two things you always provide

1. **The topic** — what you're explaining ("how DNS works," "what our app does").
2. **The target length** — how long the finished video should be. Pick from:

   | Length | Narration | Good for |
   | --- | --- | --- |
   | 30 s | ~75 words | teaser, single idea, social |
   | 60 s | ~150 words | product explainer, "what is X" |
   | 90 s | ~225 words | "how X works," feature walkthrough |
   | 2–3 min | ~300–450 words | deep explainer, tutorial, training |

If you forget the length, Claude asks — it drives everything (how many words, how
many scenes).

---

## 4. Why most of it is free (and when it costs)

Explainer visuals are mostly **text, titles, lists, diagrams, and motion over an
image** — all of which this project renders **locally with ffmpeg, for $0**
(`CODE_ANIM` scenes). You only pay for:

- **AI image/video scenes** (`AI_IMAGE` / `AI_CLIP`) — used only where AI earns it
  (rich illustration, organic motion). Via **fal.ai**, pay-per-use.
- **AI narration (TTS)** and **AI music** — optional; you can record your own voice
  and bring your own track instead.

A tidy 90-second explainer in `clean-motion-graphics` style with a human voiceover
can cost **nothing**. Add a couple of AI hero shots + TTS + generated music and
it's usually a few dollars. `tools/fal_cost.py` reports the exact spend.

---

## 5. One-time setup

1. **Claude Code** — this workflow runs by chatting with it inside this folder.
2. **ffmpeg** — required for the free renderer and assembly. On Windows:
   `scoop install ffmpeg`. Check with `ffmpeg -version`.
3. **(Optional) a fal.ai key** — only for AI scenes / TTS / music. Put it in a file
   named **`.fal_key`** at the repo root. For cost reporting, also a billing-scoped
   **`.fal_admin_key`**. Both are gitignored. Details:
   [`reference/fal-generation.md`](reference/fal-generation.md).

---

## 6. Make your first video — step by step

**You don't run commands. You talk to Claude.** Start with the topic and length:

> "Make a 90-second explainer about how DNS works, for a general-tech audience.
> Use the clean-motion-graphics style."

Claude walks the pipeline, pausing at each **gate** (⏸ = it waits for you):

| # | Stage | What happens | ⏸ Your gate |
| --- | --- | --- | --- |
| 1 | **Ideas** | 3–5 concepts, scoped to your length | Pick one + a style |
| 2 | **Script** | Narration + timed beats, sized to the length | Approve |
| 3 | **Storyboard** | Scene-by-scene plan, source-tagged | Approve — **nothing paid before this** |
| 4 | **Visuals** | Free code scenes + any AI scenes | Approve each / re-render |
| 5 | **Audio** | Narration (TTS or your voice) + music fit to length | Approve |
| 6 | **Assemble** | Final MP4 + captions + shot list | — |

Everything lands in **`output/<project>/`**: the finished `<project>.mp4`, the
per-scene clips, the audio, `captions.srt`, and `shot-list.md`.

---

## 7. Trying and saving animation styles

A **style** is a reusable look (colors, type, motion). You can experiment any time:

> "Try a bold amber-on-navy kinetic style on a sample title."

Claude renders **one** sample scene so you can judge it. If you like it:

> "Save that as a style called `kinetic-amber`."

It's written to `styles/kinetic-amber.md` (+ a small config file). From then on:

> "Make a 60-second explainer about caching — use the `kinetic-amber` style."

Two styles ship ready to use: **`clean-motion-graphics`** (calm, corporate/tech —
the default) and **`kinetic-bold`** (punchy, big type). There's also an AI-native
**`papercraft`** style. See [`styles/README.md`](styles/README.md).

---

## 8. Make it your own — cheat sheet

| To change… | Edit… |
| --- | --- |
| Reusable channel voice / audience / default style | `brand/<your-channel>.md` (optional) |
| The topic & length for a specific video | (just say it when you start) |
| An animation style (colors, type, motion) | `styles/<name>.md` + `styles/<name>.style.json` |
| Add a new style | run the Style Lab (`reference/stages/000-style-lab.md`) |
| Video size / safe zones / duration menu | `reference/video-specs.md` |
| Which AI model a scene/voice/track uses | `--model` flag / menus in `reference/fal-generation.md` |
| How a pipeline step behaves | `reference/stages/000…006-*.md` |
| Standing rules / non-negotiables | `rules.md`, `identity.md` |
| Add a new code-animation scene type | `tools/render_scene.py` + `reference/code-animation.md` |

You never need to touch the tool code for normal use.

---

## 9. The tools (what each is for)

| Tool | Purpose | Cost |
| --- | --- | --- |
| `render_scene.py` | Render a code-animation scene (titles, text, diagrams, Ken Burns) | **free** |
| `generate_image.py` | Make an AI still via fal (nano-banana etc.) | paid |
| `generate_video.py` | Animate a still via fal (Veo / Kling / Seedance) — model-agnostic | paid |
| `generate_voiceover.py` | AI narration (TTS) — model-agnostic, swappable for human | paid |
| `generate_music.py` | Generate a music bed to a target length — model-agnostic | paid |
| `fit_audio.sh` | Fit narration + music to the exact runtime, ducked + faded | free |
| `assemble_video.sh` | Stitch scenes + audio + captions into the final MP4 | free |
| `validate_visuals.py` | Check every scene is 16:9 / 1920×1080 | free |
| `fal_cost.py` | Show fal.ai balance and per-video spend | free |

---

## 10. Good-to-know

- **Most scenes cost nothing.** Default to code animation; reach for AI only for a
  hero shot. Claude does this by default.
- **Length is king.** If a video comes out too long, the fix is a shorter script,
  not a faster voice.
- **Music always fits.** It's trimmed/looped to the exact runtime with a fade and
  ducked under narration — automatically.
- **Bring your own voice/music** any time — drop `voiceover.mp3` / `music.mp3` into
  `work/<project>/05-audio/` and skip the paid generators.
- **A model rejects a prompt?** Switch models — the generators are model-agnostic.

---

*New to the pipeline internals? Start with [`AGENTS.md`](AGENTS.md), then
[`reference/workflow.md`](reference/workflow.md),
[`reference/methodology.md`](reference/methodology.md), and
[`reference/code-animation.md`](reference/code-animation.md).*
