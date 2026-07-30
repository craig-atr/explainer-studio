# Stage 002 — Promote Idea to Script

## Objective

Turn the approved concept into a locked **script**: the **narration** (the words
the viewer hears) plus a timed **beat sheet**, both sized to the target duration.
This is the blueprint the storyboard expands.

Read the chosen concept from `work/<project>/01-ideas/ideas.md`, the topic brief,
and `reference/methodology.md`. Use `reference/templates/script.md`.

## 1. Write the narration

Write the spoken narration in the explainer arc (hook → context → the explanation
→ payoff → close). Rules:

- **One idea per beat.** Short, plain sentences a voice can say cleanly.
- **Correct.** If a fact is uncertain, flag it for the user rather than asserting
  it. Define a term the first time it appears.
- **Conversational**, not read-aloud-essay. Contractions are good.

## 2. Reconcile to the target duration (do not skip)

Count the narration words and check against the budget
(`target_seconds ÷ 60 × ~150`). If over, **cut** — tighten sentences, drop a
tangent — don't plan to speed up the read. If well under, add a clarifying beat or
an example. State the final word count and the implied runtime.

## 3. Write the beat sheet

Lay out the video as timed beats totaling the target length. For each beat:

- time range (must chain with no gaps)
- **narration** for that beat (the exact words)
- **on-screen text** (big, ≤ ~8 words; reinforces, doesn't transcribe)
- what's happening **visually** (one line)
- **source type**: `CODE_ANIM` (default) / `AI_IMAGE` / `AI_CLIP` / `SCREEN_CAP`
  — apply the code-vs-AI heuristic; keep AI beats few
- **audio** note (music energy; any SFX)

Keep something changing on screen every 3–5 seconds.

## 4. Note the style and the CTA/close

State which `styles/<name>` this runs on and, if the goal implies it, the closing
CTA (product explainers) or summary (concept/training explainers).

## 5. Write and present

Save to `work/<project>/02-script/script.md`. Summarize the narration, the word
count vs. target, the beat sheet, and the code-vs-AI split (how many paid scenes).

## Review gate

Get explicit approval of the script (narration + beats + word-count reconciliation
+ source tags) before stage 003. Revise in place on feedback. Do not storyboard an
unapproved script.
