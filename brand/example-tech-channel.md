# Topic Brief — Example Tech Channel

An optional **channel/brand brief**: reusable defaults (voice, audience, style,
assets) so you don't re-specify them each video. Copy this file to
`brand/<your-channel>.md` and edit, or skip it entirely and give Claude the
details per video. The two required per-video inputs — **topic** and **target
duration** — are always supplied when you start a video, not here.

## Channel

- **Name:** Example Tech Channel
- **What it makes:** short explainer videos about software/tech concepts.
- **Platforms:** YouTube (16:9) + embedded in slide decks.
- **Website / links:** _<add>_ — repeat the video's core claim on the page it links to.

## Audience

- Curious generalists and junior engineers; assume light background, define jargon.
- They watch on YouTube (sound on) and in muted autoplay — on-screen text must
  carry the point too.

## Goal (default)

- Teach one concept clearly per video; soft CTA to subscribe / read more. Not a
  hard-sell.

## Voice

- Friendly, precise, a little witty. Plain language over buzzwords.
- Confident but honest — flag nuance, don't oversimplify to the point of being wrong.

## Creative defaults

- **Format:** 16:9, 1920×1080, 30 fps (see `reference/video-specs.md`).
- **Default style:** `styles/clean-motion-graphics` (free, code-native).
- **Default length:** 90 s (override per video).
- **Structure:** hook → context → 2–4 explanation steps → payoff → subscribe close.
- **Cost posture:** code-first. Most scenes `CODE_ANIM`; reach for AI only for a
  hero metaphor shot.

## Narration

- **Default voice:** AI TTS (pick a warm, clear voice), swappable for a human
  recording. Pace ~150 wpm.

## Music

- Instrumental, low-key underscore that sits under narration; always fit to the
  final runtime.

## Assets

Place in `brand/assets/` and reference by path:

- `brand/assets/logo.png` — _<add>_ (for the end card / lower-thirds)
- `brand/assets/` — _<optional intro/outro stings, brand fonts>_

## Accuracy

- Explainers teach — **facts must be correct.** If a claim is uncertain, flag it
  for review rather than asserting it. Cite the source in the script notes when it
  matters.
