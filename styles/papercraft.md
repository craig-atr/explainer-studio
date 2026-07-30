# Style — papercraft

- **Engine:** AI-native (image/video via fal) + CODE_ANIM text overlays
- **Use when:** warm, tactile, human storytelling explainers; nonprofit, education,
  "the story of…" pieces where a hand-made feel builds trust.
- **Sample:** styles/samples/papercraft-sample.png
- **Cost note:** AI-native — each scene backdrop is a paid generation. Use fewer,
  longer scenes and Ken-Burns the stills (free motion) instead of paying for clips.

## Palette

| Role | Hex |
| --- | --- |
| Background | warm paper `#F3EDE2` (or the generated scene) |
| Foreground (overlay text) | `#2B2A26` |
| Muted | `#7A756B` |
| Accent | `#E07A5F` (terracotta) |

## AI-native fragments

Append to every image/video prompt so generations match:

> Hand-torn papercraft / cut-paper collage, layered construction paper with visible
> fiber edges and subtle drop shadows between layers, soft even studio light, warm
> paper palette, tactile and handmade, flat lay, no text, no photorealism.

Generate one still per scene (`generate_image.py`), anchor later scenes to the
approved sample (`--anchor styles/samples/papercraft-sample.png`) to hold the look,
then animate for free with a `CODE_ANIM` `image` (Ken Burns). Only reach for
`AI_CLIP` when layered paper motion is essential.

## Per source type

- **AI_IMAGE:** the papercraft backdrop/subject (the money look).
- **CODE_ANIM:** all headings/labels/lower-thirds as overlays in `#2B2A26` /
  terracotta over the paper — crisp text the AI can't render reliably.
- **AI_CLIP:** sparingly, for essential paper motion (gears meshing, a fold).
