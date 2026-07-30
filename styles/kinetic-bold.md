# Style — kinetic-bold

- **Engine:** code-native (free — rendered by `render_scene.py`)
- **Use when:** punchy, high-energy explainers, hooks, and short social cuts where
  big kinetic type carries the message.
- **Sample:** styles/samples/kinetic-bold-sample.mp4
- **Config:** `styles/kinetic-bold.style.json`

## Palette

| Role | Hex |
| --- | --- |
| Background | `#101826` (deep navy) |
| Foreground | `#FFFFFF` |
| Muted | `#8A94A6` |
| Accent | `#F5A623` (amber) |

## Typography & motion

- **Type feel:** oversized bold sans; short lines; frequent accent words.
- **Motion feel:** fast — quick fades (0.25 s), tight staggers, a cut/change every
  2–3 s. Favor the `kinetic` and `title` kinds.
- **Signature device:** amber emphasis words (prefix a kinetic line with `*`).

## code-native config

Pass with `--style styles/kinetic-bold.style.json`. Lean on `kinetic` scenes with
1–3 short lines each; keep bullets to ≤ 3 items so the big type fits.

## Per source type

- **CODE_ANIM:** kinetic stacks with amber emphasis; punchy titles; minimal
  lower-thirds.
- **AI_IMAGE / AI_CLIP:** high-contrast, saturated, motion-friendly; text stays a
  CODE_ANIM overlay in white/amber.
