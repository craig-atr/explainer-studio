# Style — clean-motion-graphics

- **Engine:** code-native (free — rendered by `render_scene.py`)
- **Use when:** the default for corporate / tech / product explainers. Calm, crisp,
  legible, professional.
- **Sample:** styles/samples/clean-motion-graphics-sample.mp4
- **Config:** `styles/clean-motion-graphics.style.json`

## Palette

| Role | Hex |
| --- | --- |
| Background | `#0E1116 → #1B2A4A` (subtle dark gradient) |
| Foreground | `#FFFFFF` |
| Muted | `#9AA4B2` |
| Accent | `#3DDC97` (mint) |

## Typography & motion

- **Type feel:** bold sans (Arial Bold), large headings, generous spacing.
- **Motion feel:** calm — fade-and-rise titles, one-at-a-time bullet builds, gentle
  accent underlines. Nothing bounces.
- **Signature device:** a short accent underline under headings/titles.

## code-native config

Pass with `--style styles/clean-motion-graphics.style.json`. Every `CODE_ANIM`
scene inherits the palette and type; the scene spec carries only content and
`duration`.

```bash
uv run tools/render_scene.py --style styles/clean-motion-graphics.style.json \
  --spec work/<project>/04-visuals/specs/scene-01.json \
  --output work/<project>/04-visuals/scene-01.mp4
```

## Per source type

- **CODE_ANIM:** titles centered with the mint underline; bullets left-aligned with
  mint markers; kinetic lines stacked, emphasis line in mint.
- **AI_IMAGE (rare here):** if a scene needs illustration, keep it flat/vector,
  dark-friendly, mint accent — then Ken-Burns it for free. Overlays stay CODE_ANIM.
