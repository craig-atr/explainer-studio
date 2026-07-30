<!-- CODE_ANIM scene spec reference (stage 004). Save the JSON (not this comment)
     to work/<project>/04-visuals/specs/scene-<NN>.json and render with
     tools/render_scene.py. Full schema: reference/code-animation.md.
     Colors/type usually come from the style's --style file; the spec carries
     content + the duration + any overrides. `|` = line break in any text. -->

title:
{ "kind": "title", "duration": 3.0,
  "title": "How <thing> Works", "subtitle": "<one-line promise>" }

bullets (items build in one at a time):
{ "kind": "bullets", "duration": 6.0, "heading": "<heading>",
  "items": ["<point one>", "<point two>", "<point three>"] }

kinetic (centered lines stagger in; prefix a line with * to accent it):
{ "kind": "kinetic", "duration": 3.5,
  "lines": ["<line one>", "<line two>", "*<emphasis line>"] }

lower_third (label bar in the lower band):
{ "kind": "lower_third", "duration": 4.0,
  "title": "<term>", "subtitle": "<plain-language gloss>" }

image (Ken Burns over an AI_IMAGE still — free motion, no clip cost):
{ "kind": "image", "duration": 5.0,
  "src": "work/<project>/04-visuals/scene-<NN>.png",
  "motion": "in", "caption": "<optional caption>" }

background (solid or animated gradient plate):
{ "kind": "background", "duration": 4.0,
  "bg": {"gradient": ["#0E1116", "#20304F"]} }
