# Style — <name>

- **Engine:** code-native | AI-native | hybrid
- **Use when:** <the kind of explainer / mood this fits>
- **Sample:** styles/samples/<name>-sample.mp4 (approved <date>)

## Palette

| Role | Hex |
| --- | --- |
| Background | `#______` (or gradient `#______ → #______`) |
| Foreground (text) | `#FFFFFF` |
| Muted (secondary) | `#______` |
| Accent | `#______` |

## Typography & motion

- **Type feel:** <weights, sizes, all-caps?>
- **Motion feel:** <calm fades / punchy staggers / etc.>
- **Signature device:** <halftone / grain / hand-drawn / none>

## code-native config

Committed at `styles/<name>.style.json` (palette + type sizes) — pass with
`--style`. Fields: `bg`, `fg`, `muted`, `accent`, `title_size`, `subtitle_size`,
`body_size`, `heading_size`, `lower_title_size`, `lower_sub_size`.

## AI-native fragments (if AI-native / hybrid)

Append to every image/video prompt so generations match:

> <e.g. "flat vector, limited palette, geometric shapes, soft long shadows, no
> gradients, no text">

## Per source type

- **CODE_ANIM:** <how titles/bullets/kinetic look in this style>
- **AI_IMAGE / AI_CLIP:** <the fragments above; anchor to the sample for consistency>
