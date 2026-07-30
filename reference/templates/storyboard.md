# Storyboard — <project>

**Format:** 16:9, 1920×1080, 30 fps  ·  **Style:** styles/<name>  ·  **Target:**
<duration>  ·  **Source:** approved script

## Scene table

| # | Time | Source | Style | Visual | Text overlay | Motion / capture |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | 0:00–0:0X | CODE_ANIM | <style> | <shot> | <words / none> | title, fade in |
| 02 | … | CODE_ANIM | <style> | <shot> | <words> | bullets build |
| 03 | … | AI_IMAGE | <style> | <shot> | <words> | Ken Burns (image) |
| 04 | … | AI_CLIP | <style> | <shot> | <words> | <what moves> |
| 05 | … | SCREEN_CAP | — | <what to capture> | <words> | <capture note> |
| 06 | … | CODE_ANIM | <style> | <brand close> | <CTA/summary> | kinetic |

## Scene detail

### Scene 01 — <name>  (CODE_ANIM · kind: title)
- **Narration:** <words spoken over this scene>
- **Spec fields:** title=<…>, subtitle=<…>, bg/accent from the style
- **Text overlay:** <words>
- **Duration:** <s>

### Scene 04 — <name>  (AI_CLIP)
- **Visual:** <concrete subject, composition, lighting + the style's fragments>
- **Anchor:** <style sample / prior scene / none>
- **Motion:** <what moves in the clip>
- **Text overlay:** <words — added as a CODE_ANIM overlay, never baked into gen>

<!-- Repeat per scene. -->

## Capture list (SCREEN_CAP scenes)

- **Scene 05:** <what app/screen to record, 16:9, ~film 1.5–2× the beat length>

## Cost summary

<paid> AI scene(s) → est. <$>. The rest are CODE_ANIM (free).

## Size check

All scenes target 16:9 / 1920×1080. See `reference/video-specs.md` title-safe area
before placing any text.
