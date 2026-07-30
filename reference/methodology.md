# Methodology

The explainer-building method this project automates, structured with the
Interpretable Context Methodology (ICM): staged instructions, inspectable
intermediate artifacts, human review gates, and generation delegated to small
deterministic tools.

## Core beliefs

- **Clarity is the product.** A great explainer makes one idea click. Correctness
  and a clean through-line beat production polish. If the viewer can't restate the
  point afterward, the video failed no matter how it looks.
- **Script first.** The explanation lives in the **narration script**. Write and
  lock the words before touching visuals — the visuals illustrate the script, not
  the other way around.
- **One idea per scene.** Each scene advances exactly one beat of the argument.
  If a scene is doing two jobs, split it.
- **Show, don't just tell.** Pair each narration beat with a visual that *adds*
  information — a diagram, a metaphor, a data point, a before/after — not a
  decorative background.
- **Pace to the length.** The user's target duration sets a word budget; the word
  budget sets the scene count. Don't overstuff a 60-second video with 3 minutes of
  script.
- **Code before cost.** Most explainer visuals are text, diagrams, data, and
  motion graphics — all renderable **for free** with code. Reserve paid AI
  generation for what only AI does well.
- **Reusable style.** Pick or build a visual style once, save it, and reuse it so
  a channel/brand looks consistent across videos.

## Structure (the explainer arc)

A reliable shape, scaled to the target length:

```text
HOOK        Open with the question, tension, or surprising fact. Earn the next
            10 seconds. (~10–15% of runtime)
CONTEXT     Frame the problem / why it matters / the starting point. (~15–20%)
THE         The core explanation — the "how it works" / "what it is." Broken into
EXPLANATION 2–5 clear steps, each its own scene(s). This is the bulk. (~50–60%)
PAYOFF      The "so what": the benefit, the result, the aha. (~10–15%)
CTA/CLOSE   What to do or remember next; brand close. (~5–10%)
```

Not every video needs a hard CTA; a training or concept explainer may close on a
summary. Product explainers close on a clear next step.

## Duration → word budget → scene count

1. **Duration is a required input.** The user picks it (30 s / 60 s / 90 s /
   2–3 min — see `reference/video-specs.md`).
2. **Words = minutes × ~150.** 60 s ≈ ~150 narration words. Adjust to ~130 for
   dense technical content, ~165 for light/energetic.
3. **Scenes = words ÷ ~20–25.** Roughly one scene per 3–5 seconds of narration,
   more for fast-cut styles, fewer for calm ones.
4. **Reconcile before storyboarding.** If the drafted script is 240 words for a
   60 s target, cut it — don't speed up the read past comfort.

## Scene source types (stage 003+)

Every storyboard scene is tagged with how it's produced:

- `CODE_ANIM` — rendered locally by `tools/render_scene.py` (**free**). Titles,
  kinetic text, bullet builds, lower-thirds, callouts, diagrams, data/charts,
  animated backgrounds, and Ken-Burns motion over a still. **The default.**
- `AI_IMAGE` — a generated still (fal image), usually then given code motion
  (Ken Burns) — cheaper than a clip. For rich illustration or photoreal frames.
- `AI_CLIP` — a generated moving clip (fal image→video). For organic motion,
  characters, environments, or illustration a still can't carry. **The most
  expensive; use sparingly.**
- `SCREEN_CAP` — real screen recording or real footage the human supplies
  (software demo, product shot, talking head). The shot list says exactly what to
  capture. Never AI-fake a real product UI.

### Code-vs-AI decision (the money question)

Ask, in order:

1. **Is it words, numbers, shapes, lists, arrows, or motion over a still?**
   → `CODE_ANIM`. Free, crisp, perfectly legible, instantly editable.
2. **Is it a real product/UI/person?** → `SCREEN_CAP`. Capture it; don't fake it.
3. **Does it need rich illustration or a photoreal frame, but no motion?**
   → `AI_IMAGE` (then Ken Burns in code).
4. **Does it need organic/complex motion only AI can do (a character gesture, a
   liquid, a camera fly-through)?** → `AI_CLIP`. Worth the cost here.

Text models render lettering unreliably, so **never bake narration/heading text
into an AI generation** — put the text on with `CODE_ANIM` where it's crisp and
editable. Generate clean plates; add words in code.

## Animation styles (the reusable look)

A **style** (`styles/<name>.md`) captures a coherent visual language — palette,
type, motion feel, and how each source type should look in it — so every scene
matches and future videos can reuse it. Styles are one of:

- **code-native** (e.g. clean motion graphics, kinetic typography) — rendered by
  `render_scene.py` with the style's palette/type baked into a style config;
- **AI-native** (e.g. papercraft, 3D, watercolor) — a set of prompt fragments the
  image/video tools apply consistently;
- **hybrid** — code text/diagrams over AI-generated backdrops.

Experiment in the **Style Lab** (`reference/stages/000-style-lab.md`): try a
style on a sample scene, and when the user approves, **promote it into
`styles/`** for reuse.

## Audio

- **Narration** carries the explanation. Generate it (model-agnostic TTS,
  `tools/generate_voiceover.py`) or drop in a human recording. Pace ~150 wpm.
- **Background music** is **always fit to the final runtime** (`tools/fit_audio.sh`)
  with a clean fade-out, and **ducked** under narration so speech stays clear.
- Optional **captions** from the script lift retention and accessibility.

## ICM structure (why this is a folder, not an app)

Each stage is a markdown instruction file; intermediate artifacts are plain
markdown/JSON; humans review between stages; rendering and generation are
delegated to small deterministic tools. Every step stays inspectable and
editable, and a human can intervene at any gate.
