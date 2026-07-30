# Style — character-flat

- **Engine:** hybrid (AI-native character scenes + code-native text/diagrams/overlays)
- **Use when:** friendly, approachable, mascot-led explainers — "how X works" for a general
  audience, especially warm/reassuring topics that benefit from a character guide.
- **Sample:** styles/samples/character-flat-sheet.png (approved 2026-07-28)

## Palette

| Role | Hex |
| --- | --- |
| Background | `#0E1116` (deep navy) |
| Foreground (text) | `#FFFFFF` |
| Muted (secondary) | `#9AA4B2` (slate) |
| Accent | `#3DDC97` (mint) |

## Typography & motion

- **Type feel:** clean geometric sans, bold headings, generous weight; sentence case; ≤ ~8 words per beat.
- **Motion feel:** calm and friendly — gentle Ken-Burns on character stills, soft fades/rises on text,
  light staggered builds. Nothing frantic.
- **Signature device:** the ink-drop mascot + tiny "cleanup crew" cells; soft long shadows; glossy mint
  fills with a small white highlight.

## The mascot (identity lock)

A cute **drop of ink**: glossy mint teardrop body (rounded bottom, tapered top), small soft white
highlight near the top, short stub arms, two little feet, simple **navy two-dot eyes**, tiny smile. It is
the friendly **host/guide** — it is made of ink, so it does **not** wear the tattoo itself. Tattoos are
shown on a **separate stylized arm / skin patch** the mascot points to.

## code-native config

Committed at `styles/character-flat.style.json` (palette + type sizes) — pass with `--style` to
`render_scene.py` for any CODE_ANIM overlay/scene. HTML-engine scenes redefine the same CSS vars
(`--bg0:#0E1116; --accent:#3DDC97; --fg:#FFFFFF; --muted:#9AA4B2;`).

## AI-native fragments (append to every image/video prompt)

> Friendly flat-vector mascot, rounded geometric shapes, thick clean outlines, simple two-dot eyes,
> minimal features, flat studio lighting, limited palette (mint #3DDC97 + deep navy #0E1116 + white),
> soft long shadows, clean dark background, no text, no photorealism.

## Per source type

- **CODE_ANIM:** navy bg, white headings, mint accent underlines/markers, slate secondary text. Titles,
  diagrams (skin cross-section), factor chips, and all captions/labels render here — crisp and editable.
- **AI_IMAGE / AI_CLIP:** append the fragments above and **always** generate with
  `--anchor styles/samples/character-flat-sheet.png` (nano-banana-pro/edit) so it's the same ink-drop
  mascot and the same crew every scene. Chain prior scene stills as extra anchors for continuity.
