# Animation Styles

A **style** is a reusable visual look a video runs on — palette, typography,
motion feel, and how each source type should appear. Pick one when you start a
video; the whole thing stays consistent. Try new looks in the **Style Lab**
(`reference/stages/000-style-lab.md`) and save the winners here so future videos
reuse them by name.

## Library

| Style | Engine | Use when |
| --- | --- | --- |
| [clean-motion-graphics](clean-motion-graphics.md) | code-native (free) | Default. Crisp corporate/tech explainer: dark bg, white type, one accent. |
| [kinetic-bold](kinetic-bold.md) | code-native (free) | Punchy, energetic, big-type social/hook explainer. |
| [papercraft](papercraft.md) | AI-native | Warm, tactile, hand-made feel; storytelling explainers. |
| [character-flat](character-flat.md) | hybrid | Friendly mascot-led explainer: flat-vector ink-drop character (mint/navy/white), code text over anchored AI character scenes. |

## How a style is used

- **code-native** styles ship a `styles/<name>.style.json` (palette + type). Pass
  it to the renderer: `render_scene.py --style styles/<name>.style.json ...`. Every
  `CODE_ANIM` scene inherits the look; specs carry only content.
- **AI-native** styles ship **prompt fragments** the image/video tools append, so
  generated scenes match. Text still goes on as free `CODE_ANIM` overlays (colors
  pulled from the style).
- **hybrid** styles do both: `CODE_ANIM` text/diagrams over AI backdrops.

## Add a new style

Run `reference/stages/000-style-lab.md`: try the look on one sample scene, get
approval, then write `styles/<name>.md` from `_template.md`, commit its
`.style.json` (code-native) or fragments (AI-native), and add a row above.

Sample renders live in `styles/samples/` (gitignored — regenerable).
