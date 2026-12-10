# backpropagate.ai design system (draft)

Status: **draft, open to critique and improvement.** Palette: Tomato on warm paper (chosen by
Prabakaran, 2026-12-09; Surya to confirm). Comment on the pull request or open an issue.
Live reference: [`design-system.html`](design-system.html).

## The idea

A page set like a scholarly book, about machine learning, in two kinds of line.

- **The book:** a margin for section marks, one reading column, a margin for notes, credits and
  small plates. Roman numerals for sections, small capitals for labels, mathematics in italic.
- **Two kinds of line:** every image is line work, either drawn by hand in the history of
  learning (the *plates*, public-domain images from Wikimedia Commons) or computed by us (the
  *figures*). An old picture and a new one sit on the same paper in the same ink.
- **One colour:** everything is ink and paper except what stands for the gradient, which gets
  `--gradient` (tomato).

## Files

| File | What it is |
|---|---|
| `styles.css` | Colour roles (Tomato as the default), type, the section grid, plates, figures, components |
| `design/palettes.py` | Source of truth for the palette options; generates `palettes.css` |
| `design/figures.py` | Computes every figure and writes it as SVG to `design/figures/` |
| `design/plates.py` | Downloads the plates from Wikimedia Commons, crops them and writes ink-on-white images to `assets/plates/`; holds every credit |
| `design/build_design_page.py` | Inlines the figures into both pages and builds `design-system.html` |
| `theme.js` | Loads the saved theme and palette before first paint; localhost-only palette switcher |
| `.github/ISSUE_TEMPLATE/propose-a-session.yml` | The form behind "Propose a topic" and "Offer a talk" (step 5) |
| `.github/ISSUE_TEMPLATE/send-a-gradient.yml` | The form behind "Send a gradient" (step 3) |
| `HOW-WE-WORK.md` | The method in full: the loop, gradients, roles, outputs, rules, how we write, cadence |
| `notes/TEMPLATE.md`, `experiments/TEMPLATE.md` | The outputs of step 4 |

Rebuild after changing palettes, figures, plates or the template:

```sh
python3 design/palettes.py && python3 design/figures.py && python3 -I design/plates.py && python3 design/build_design_page.py
```

`design/figures.py` needs numpy and contourpy; `design/plates.py` needs Pillow and caches the
downloads in `.cache/plates/` (not committed).

## Structure

The group runs as a training loop, one step a month (see `HOW-WE-WORK.md`):
**1 forward** (seminar) · **2 loss** (teardown) · **3 backward** (open gradients) ·
**4 update** (note and experiment) · **5 step** (the next proposal). The page follows it, and
every section after the Method names its step in the margin.

| Section | Step | What it holds | Images |
|---|---|---|---|
| Title page | | Thesis, abstract, Session 01 | plate: Cajal, the hippocampus, 1911 (signals drawn with arrows: a forward pass) |
| Band | | | figure: the gradient field, full bleed |
| I Introduction | | The forward and the backward pass; the convenors; how the page follows the loop | figure: the backprop diagram (side) · plate: Plato's cave, 1604 |
| II Method | the loop | The wheel, the five steps, the definition of a gradient, link to `HOW-WE-WORK.md` | figure: the wheel · plate: Llull, *Ars magna*, 1517 (side) |
| III Sessions | 1–3 | The hour, drawn to scale; Session 01; Session 02 open | plate: *Principia Mathematica*, ∗54·43, 1910 |
| IV Notes | 4, written | A note in outline: five parts, numbered with § | plate: Darwin, Notebook B, 1837 (side) |
| V Experiments | 4, tested | How experiments run; Experiment 01 in preparation | plate: Galton's quincunx, 1889 (side) · figure: the sweep |
| VI Participation | 5 | An index of ways to take part | figure: the landscape in perspective, full width |

### The grid

`.sec-grid` has three columns: the **mark** (8.5rem: a sticky Roman numeral, `.sec-num`, and the
step in small capitals, `.sec-label`), the **reading column** (38rem, about 70 characters) and
the **side**. Children say where they go:

- `.m` reading column · `.s` side · `.w` reading column and side · `.f` all three.
- `.plate--margin` sets a plate in the reading column with its credit at the foot of the side.

Below 1020px everything stacks into one column and the mark sits inline above the heading.
Between sections, a small nabla (∇) is the fleuron.

## Type

Two faces:

- **Source Sans 3** for everything read at length (body 400, 1.0625rem / 1.62; side notes and
  credits 0.86–0.93rem, muted) and for every control (navigation, buttons, links).
- **EB Garamond** where a book would use its classic face: titles and headings (500), the
  section numerals, small capitals for labels (kicker, margin labels, field names, steps),
  mathematics in italic, and the names in credits. One italic accent in the title, in
  `--gradient`.
- Monospace (system) only for code.

## Images

### Plates

Public-domain drawings, engravings and printed pages from the history of learning, chosen
because each says something about the section it sits in. `design/plates.py` downloads each
once, crops it, maps it to ink on white (levels, a median filter for scan noise), and writes a
small greyscale PNG (or a JPEG for the tonal engraving).

| Plate | Where | Source and licence |
|---|---|---|
| Santiago Ramón y Cajal, the hippocampus, 1911 | Title page | [Commons](https://commons.wikimedia.org/wiki/File:CajalHippocampus.jpeg), public domain |
| Jan Saenredam after Cornelis van Haarlem, Plato's cave, 1604 | Introduction | [Commons](https://commons.wikimedia.org/wiki/File:Jan_Pietersz_Saenredam_after_Cornelis_Cornelisz_van_Haarlem,_Plato%27s_Cave,_1604,_NGA_62542.jpg), National Gallery of Art, CC0 |
| Ramon Llull, *Ars magna*, 1517 edition | Method, side | [Commons](https://commons.wikimedia.org/wiki/File:Illuminati_sacre_pagine_p.fessoris_amplissimi_magistri_Raymundi_Lull._Ars_magna,_generalis_et_vltima_-_quarucunq3_artium_(et)_scientiarum_ipsius_Lull._assecutrix_et_clauigera_-_(et)_ad_eas_aditum_(14591005828).jpg), no known copyright restrictions |
| Whitehead and Russell, *Principia Mathematica*, vol. I, 1910, ∗54·43 | Session 01 | [Commons](https://commons.wikimedia.org/wiki/File:Principia_Mathematica_54-43.png), public domain |
| Charles Darwin, Notebook B, 1837, p. 36 | Notes, side | [Commons](https://commons.wikimedia.org/wiki/File:Darwin_Tree_1837.png), public domain |
| Francis Galton, the quincunx, *Natural Inheritance*, 1889 | Experiments, side | [Commons](https://commons.wikimedia.org/wiki/File:Quincunx_(Galton_Box)_-_Galton_1889_diagram.png), public domain |

On the page a plate is multiplied into the paper (`mix-blend-mode: multiply`), so its white
disappears and its ink sits on the page. In dark mode it is inverted and screened, so the ink
turns light; a tonal engraving (`.plate--tonal`) would become a negative, so it stays a dimmed
print. Each plate carries a short credit: the name and date in Garamond, then at most one line
on why it is there. The colophon lists every plate with its source and licence.

### Figures

Computed by `design/figures.py`, inlined between `<!-- fig:NAME -->` markers, coloured by the
palette, and uncaptioned: each SVG has a `<title>`, its accessible name and hover tooltip.

| Figure | What it computes | Where |
|---|---|---|
| `field` | Evenly spaced streamlines of −∇L over the shared landscape (a bowl, a ripple, four wells) | Band |
| `wheel` | The loop as a wheel: five stations, thirty days, chords after Llull, a momentum descent at the centre | Method |
| `sweep` | Heavy-ball momentum on a quadratic, step size × momentum; divergence (ηλ ≥ 2(1+β)) in colour | Experiments |
| `landscape` | The landscape in perspective, hidden lines removed, runs on the surface | Participation |
| `flow`, `saddle`, `basin`, `simplex` | Other views, kept for notes | design page only |

The backprop diagram is hand-built SVG in `index.html` (the side of the Introduction shows the
network only; the design page shows it annotated).

## Roles

Components use roles, never raw hex.

| Role | Meaning | Used for |
|---|---|---|
| `--forward` | Forward pass | Figure structure, diagram edges and nodes. Always quiet. |
| `--gradient` | Backward pass: the thing to notice | Section numerals, the title accent, the backward step, figure paths, the fleuron, logo arrows |
| `--gradient-soft` | 9% tint of `--gradient` | Highlights |
| `--loss` | Where the signal starts | The loss node |
| `--decay-1…4` | `--gradient` fading into `--surface` at 100 / 70 / 45 / 24% | Depth in the diagram; lines and fills only |
| `--bg`, `--surface`, `--surface-subtle` | Paper | Page; the session card and the note outline; hover |
| `--border`, `--border-strong` | Edges | Rules, leaders, cards |
| `--text`, `--text-muted` | Ink | Reading text; side notes, credits, labels |
| `--action`, `--action-hover`, `--action-fg` | Primary buttons | Ink, so the accent keeps one meaning |

## Palette options

| Palette | Idea | `--gradient` light / dark | `--loss` light / dark |
|---|---|---|---|
| **Tomato** (chosen) | Tomato red on warm paper; charcoal in the dark | `#c4361f` / `#ff6b4f` | same as text |
| **Carbon** (previous default) | Ink on paper; the gradient shown only by decay | `#141517` / `#f3f4f6` | same as text |
| **Ember** | The error signal as heat | `#c2410c` / `#ff7a45` | same as text |
| **Notebook** | Pen blue and red pencil | `#2347d0` / `#86a1ff` | `#c0352b` / `#ff8a7a` |
| **Chalk** | Chalk on slate | `#a15800` / `#f2c94c` | `#b3261e` / `#f4978e` |

`--decay-2` and below fall under 4.5:1 contrast, so they are for lines and fills only.

Preview: run `python3 -m http.server 8000` and use the switcher at the bottom right (localhost
only), or add `?palette=ember` to any page. Once Tomato is confirmed, delete `palettes.css`, its
`<link>` tags, the switcher in `theme.js`, and the other options in `design/palettes.py`.

## Rules

How we write:
- First person plural, plain words. Say what we do and how, as a careful paper would. No
  slogans, no superlatives.
- One idea a sentence. Prefer a colon to a dash, and a full stop to either.
- Name what is not yet known (a date, a venue, a topic) instead of filling it with promise.
- Credit by name: people, plates and sources.
- Quote sparingly and only to explain: one line under a plate, saying why it is there.

How we set the page:
- Tie every section to a step of the loop, and name the step in its margin.
- Only line work: a plate from the history of learning, or a figure computed from a stated
  model. Nothing decorative.
- Give `--gradient` one meaning: the backward pass, the thing to notice.
- Keep the reading column at 38rem and let the margins carry numerals, notes and credits.
- No text in `--decay-2` to `--decay-4`; no raw hex in components.

## Decisions

| Date | Decision | By |
|---|---|---|
| 2026-12-09 | Palette: Tomato | Prabakaran (Surya to confirm) |
| 2026-12-09 | Academic register | Prabakaran |
| 2026-12-09 | Sans for reading; the classic serif only in important places | Prabakaran |
| 2026-12-09 | Sections: Introduction, Sessions, Notes, Experiments, Participation | Prabakaran |
| 2026-12-10 | Computed figures are views of one landscape and carry no captions | Prabakaran |
| 2026-12-10 | Proposed: the group runs as a training loop (forward, loss, backward, update, step); sections named by step | Prabakaran (Surya to confirm) |
| 2026-12-10 | Images mix public-domain plates from Wikimedia Commons with our computed figures, for an ML-and-philosophy-of-learning look; this replaces the earlier "no rasterised plates" | Prabakaran |
| 2026-12-10 | Proposed: a book layout (mark, reading column, side), warm paper, Source Sans 3 in place of Inter, Garamond small capitals in place of the monospace labels | Claude, for review |
