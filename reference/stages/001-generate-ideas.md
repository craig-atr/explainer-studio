# Stage 001 — Generate Ideas

## Objective

Turn a loose request ("an explainer about how DNS works") into a small set of
distinct, ready-to-build **explainer concepts**, each with an angle, an arc, and a
suggested visual style. The user picks one to promote to a script.

Read `identity.md`, `rules.md`, the topic brief (`brand/<brief>.md` if one
exists), `styles/README.md`, and `reference/methodology.md` first.

## 1. Establish the brief (two required inputs)

Determine (infer where you can; **ask for the two required inputs if missing**):

- `PROJECT`: filesystem-safe name, e.g. `how-dns-works`.
- `TOPIC`: **required** — what we're explaining, and any key facts/scope. If the
  user hasn't said, ask. If the topic is technical, note what must be correct.
- `TARGET_DURATION`: **required** — the final length (30 s / 60 s / 90 s / 2–3
  min). If missing, **ask before generating concepts** — length drives the whole
  build (word budget → scene count). Present the menu in
  `reference/video-specs.md`.
- `AUDIENCE`: who it's for and their assumed knowledge (shapes vocabulary/depth).
- `GOAL`: teach a concept / sell a product / onboard a user / train staff. Sets
  whether there's a hard CTA.
- `STYLE`: an existing `styles/<name>` or "propose one." If none fits, offer to
  run the Style Lab (`000-style-lab.md`).

Create `work/<project>/01-ideas/`.

## 2. Confirm topic + duration (the required gate)

Topic and target duration are the load-bearing inputs. Before generating
concepts, confirm both back to the user in one line (e.g. *"Explaining how DNS
resolves a domain, for a general-tech audience, in ~90 seconds — right?"*).
Convert the duration into a **word budget and rough scene count**
(`duration × ~150 words/min`, `words ÷ ~20–25 = scenes`) and state it, so the
concepts are scoped to the length.

## 3. Generate 3–5 distinct concepts

Each concept is one idea card (use `reference/templates/idea.md`). Make them
**genuinely different angles**, not reworded twins. For each:

- **Title / hook** — how it opens and earns attention (a question, a surprising
  fact, a relatable problem).
- **Angle** — the explanatory mechanism (analogy/metaphor, step-by-step, myth-vs-
  reality, story, first-principles).
- **Arc** — the beat outline (hook → context → explanation steps → payoff →
  close), sized to the duration.
- **Suggested style** — which `styles/<name>` fits, and how much is `CODE_ANIM`
  (free) vs. AI (cost note).
- **Why it works** — one honest sentence.
- **Comprehension check** — the single thing the viewer should be able to restate
  afterward.

Include at least one **metaphor-driven** angle and one **straight step-by-step**
angle so the user has range. Prefer angles that lean on free code animation.

## 4. Recommend and present

Write all cards to `work/<project>/01-ideas/ideas.md`. Give a short honest
recommendation of the strongest 1–2 for this topic/audience and why, and note the
rough cost (how many AI scenes each implies).

## Review gate

Present the cards and ask the user to **pick one** (or request more / a remix),
and to **confirm the style**. Do not proceed to stage 002 until the user selects a
concept.

Record the chosen concept, style, and confirmed target duration clearly at the top
of `ideas.md` before moving on.
