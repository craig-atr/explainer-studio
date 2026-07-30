# Video Specs (Presentations & YouTube)

Canonical sizes and limits every stage must honor. Default target is **16:9
landscape, 1920×1080** — the standard for YouTube and for slide decks
(PowerPoint / Keynote / Google Slides are 16:9 at 1920×1080).

## Aspect ratios and pixel sizes

| Target | Aspect | Pixel size | Use |
| --- | --- | --- | --- |
| **YouTube / Slides (default)** | **16:9** | **1920 × 1080** | Primary. Full-HD landscape. |
| YouTube 4K | 16:9 | 3840 × 2160 | Optional higher-res master. |
| Square (social) | 1:1 | 1080 × 1080 | Optional repurpose. |
| Vertical (Shorts/Reels) | 9:16 | 1080 × 1920 | Optional repurpose (use fb-ad-studio for ad-style vertical). |

This project produces **16:9 / 1920 × 1080** unless the user asks for another
target. When generating/rendering:

- Code animation (`tools/render_scene.py`): renders 1920×1080/30fps directly.
- Image tool: pass `--aspect-ratio 16:9` and `--resolution 2K`.
- Video tool: aspect ratio is inherited from the input image, so a 1920×1080
  still yields a 16:9 clip. Some models default to another ratio — pass
  `--aspect-ratio 16:9` to be safe.

## Video encoding

| Field | Value |
| --- | --- |
| Container | MP4 |
| Video codec | H.264, high profile, progressive scan |
| Audio codec | AAC, 192 kbps+ |
| Frame rate | 30 fps (accepts 24 / 60) |
| Resolution | 1920 × 1080 (16:9) |
| Pixel format | yuv420p (universal playback) |
| Ad/clip length | scene clips 3–8 s; final = the user's target duration |

The final render is exported at these settings by `tools/assemble_video.sh`.

## Duration targets (user picks one)

The user chooses the **final length**; everything else is sized to it. Common
targets and what fits (see `reference/methodology.md` for the word-budget math):

| Target | Narration words (~150 wpm) | Typical scenes | Good for |
| --- | --- | --- | --- |
| **30 s** | ~70–80 | 4–6 | teaser, single concept, social |
| **60 s** | ~145–155 | 6–9 | product explainer, "what is X" |
| **90 s** | ~215–230 | 8–12 | "how X works," feature walkthrough |
| **2–3 min** | ~300–450 | 12–20 | deep explainer, tutorial, training |

Narration pace ~**150 words/minute** (measured, comfortable). Slower for
technical content (~130), faster for energetic (~165). Always reconcile the
script word count to the target before storyboarding.

## Title-safe area (design for projection + TV)

Slides get projected and YouTube plays on TVs that overscan. Keep **text and
critical elements** inside the title-safe margin:

```text
Canvas: 1920 × 1080

  ├─ Keep a 5% margin on all sides ..... 96 px left/right, 54 px top/bottom
  ├─ Title-safe box: 1728 × 972 (centered) — all headline text inside this
  └─ Lower-third band: y ≈ 840–1000 ..... captions / speaker labels live here
```

Practical rule: **no text in the outer 5%**. Lower-thirds and burned-in captions
sit in the lower band but above the very bottom edge. Big idea text centers in
the upper-middle third so a lower-third can coexist.

## On-screen text

- Explainers are usually watched **with sound**, but design so the **on-screen
  text still carries the key point** (autoplay-muted feeds, sound-off offices).
- Keep headline text **big and high-contrast**; ≤ ~8 words per beat.
- Reinforce the narration, don't transcribe it word-for-word (except intentional
  captions/subtitles).
- Change something on screen **every 3–5 seconds** so it never feels static.

## Captions / subtitles (recommended)

Burned-in or sidecar `.srt` captions lift retention and accessibility. Author
`captions.srt` from the storyboard's exact scene timings (they're already timed),
and `assemble_video.sh` burns it in. Keep caption lines ≤ 2 lines, ≤ ~42
chars/line.

## Validation checklist (run before any handoff)

1. Aspect ratio is exactly 16:9 (or the requested target).
2. Pixel dimensions are exactly 1920 × 1080 (or the requested size).
3. No critical text in the outer 5% margin.
4. Video is H.264 MP4, yuv420p, ~30 fps, AAC audio.
5. Final runtime lands within ±10% of the user's target duration.
6. Music is fit to the runtime with a clean fade; narration is clear over it.
