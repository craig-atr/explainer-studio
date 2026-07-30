# Shot List — <project>  (Editor Handoff)

**Export target:** 16:9, 1920×1080, H.264 MP4, 30 fps, yuv420p, AAC 192k, total
<duration>. Title-safe: no text in the outer 5%. Final render:
`output/<project>/<project>.mp4` (already assembled — this is for re-editing).

## Timeline

| # | In–Out | Run | Source | Asset / capture | On-screen text | Narration / audio |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | 0:00–0:0X | 0:0X | CODE_ANIM | scenes/scene-01.mp4 | "<hook>" | VO: "<line>" · music in |
| 02 | … | … | CODE_ANIM | scenes/scene-02.mp4 | "<text>" | VO: "<line>" |
| 03 | … | … | AI_IMAGE | scenes/scene-03.mp4 | "<text>" | VO: "<line>" |
| 04 | … | … | SCREEN_CAP | *record:* <what> | "<text>" | VO: "<line>" |
| 05 | … | … | CODE_ANIM | scenes/scene-05.mp4 | "<CTA/summary>" | VO: "<line>" · resolve |

## Screen/real captures needed (if any)

- **Scene 04 — <what to record>:** 16:9 1920×1080, ~<length>. Avoid <…>.

## Audio

- **Narration:** `audio/voiceover.mp3` (<TTS voice / human>).
- **Music:** `audio/music.mp3`, fit to <duration> with a fade, ducked under VO.
- **Captions:** `captions.srt` (burned into the final; sidecar included).

## Assets in this folder

- `<project>.mp4` — the finished video
- `scenes/` — per-scene clips (CODE_ANIM + AI), 1920×1080
- `audio/` — narration + music
- `script.md` — final narration + on-screen copy

## Notes / size caveats

<any per-asset notes, e.g. an AI still that came back slightly off 1920×1080>
