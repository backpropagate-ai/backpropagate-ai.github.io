# backpropagate.ai design system (v0, draft)

Status: **draft, open to critique and improvement.** Palette: Tomato (chosen by Prabakaran,
2026-12-09; Surya to confirm). Comment on the pull request or open an issue.
Live reference: [`design-system.html`](design-system.html).

## The idea

The forward pass stays quiet; the backward pass carries the signal. Everything on the page is
neutral ink and paper except what stands for the gradient, which gets one colour, `--gradient`.

The homepage reads like the front matter of a short technical paper: a title and abstract,
numbered sections, a single reading column, and figures that are computed from real models,
numbered and captioned.

## Files

| File | What it is |
|---|---|
| `styles.css` | Colour roles (Tomato as the default), type, the reading layout, figures, components |
| `design/palettes.py` | Source of truth for the palette options; generates `palettes.css` |
| `design/figures.py` | Computes every view of the landscape (and two companions) and writes them as SVG to `design/figures/` |
| `design/build_design_page.py` | Inlines the figures into both pages and builds `design-system.html` |
| `theme.js` | Loads the saved theme and palette before first paint; localhost-only palette switcher |
| `.github/ISSUE_TEMPLATE/propose-a-session.yml` | The form behind "Propose a topic" and "Offer a talk" (step 05) |
| `.github/ISSUE_TEMPLATE/send-a-gradient.yml` | The form behind "Send a gradient" (step 03) |
| `HOW-WE-WORK.md` | The method in full: the loop, gradients, roles, outputs, rules, cadence |
| `notes/TEMPLATE.md`, `experiments/TEMPLATE.md` | The outputs of step 04 |

Rebuild after changing palettes, figures or the template:

```sh
python3 design/palettes.py && python3 design/figures.py && python3 design/build_design_page.py
```

`design/figures.py` needs numpy and contourpy.

## Structure

The group runs as a training loop, one step a month (see `HOW-WE-WORK.md`):
**01 forward** (seminar) · **02 loss** (teardown) · **03 backward** (open gradients) ·
**04 update** (note and experiment) · **05 step** (the next proposal). The homepage is organised
around it, and every section after the Method carries a step tag (`.stage`).

| Section | Step | What it holds | Image |
|---|---|---|---|
| Title | | Title, abstract, the backprop diagram | the diagram |
| Band | | | the field: streamlines of −∇L, full bleed |
| 1 Introduction | | Results travel as the forward pass; the group works on the backward pass. Convenors; how the page follows the loop | top view, 352 runs |
| 2 Method | all | The loop (`.loop`), what counts as a gradient, link to `HOW-WE-WORK.md` | saddle close-up, margin |
| 3 Sessions | 01–03 | The hour in three parts, numbered by step; Session 01; Session 02 open | perspective |
| 4 Notes | 04 | The fixed structure of a note, including the credited gradients | simplex, margin |
| 5 Experiments | 04 | How experiments run; Experiment 01 in preparation | the sweep |
| 6 Participation | 05 | Register, send a gradient, propose a topic, offer a talk, follow | basin close-up |

Each section uses `.doc-grid`: the section number in the left gutter (`.sec-n`), one reading
column of about 64 characters (`.doc-main`), and at most one marginal note (`.doc-aside`). Wide
figures may extend past the column into the margin (`.fig-row`).

## Type

Three faces, one job each, on **one optical scale**:

- **Inter** for everything that is read (body 400, 1rem / 1.65; captions and margin notes
  0.88-0.9rem, muted) and for every control (navigation, buttons, footer links).
- **EB Garamond** (a revival of Claude Garamond's 16th-century types) only where it matters:
  the title, section and session headings (500), and the one italic accent in the hero title
  (`.classic`). The classic face marks structure; it is never used for running text.
- **Martian Mono**, condensed (width axis at 75%), for technical metadata: section numbers,
  durations, definition terms, figure numbers, labels inside figures, equations.

`font-size-adjust: 0.546` on `<html>` draws every face at Inter's x-height (measured: Inter 0.546,
EB Garamond 0.414, Martian Mono 0.610 em), so sizes in the CSS mean "the size Inter would be".

## Figures

Every image is computed by `design/figures.py` and inlined by `build_design_page.py` between
`<!-- fig:NAME -->` markers. Most are views of **one loss landscape** L(x, y), a bowl, a ripple
and four wells, so the page shows one world from several angles:

| View | File | What it computes | Where |
|---|---|---|---|
| The field | `field` | Evenly spaced streamlines of −∇L (simplified Jobard–Lefer), with arrowheads | Band under the title |
| Top view | `flow` | Heavy-ball descent from 352 starting points over the contours | Introduction |
| Saddle close-up | `saddle` | Flow lines parting at the saddle between two wells; the critical contour crosses there | Method, margin |
| Perspective | `landscape` | Wireframe with hidden lines removed (floating horizon), 40 runs on the surface | Sessions |
| Basin close-up | `basin` | 252 momentum runs spiralling into the deepest minimum; the final turns build up like a long exposure | Participation |

Two companions: `simplex` (Shannon entropy on the probability simplex with softmax(z/T) paths;
Notes, margin) and `sweep` (heavy-ball momentum on a quadratic, step size × momentum, divergence
where ηλ ≥ 2(1+β); Experiments). The title diagram is hand-built SVG in `index.html`.

Rules:

- Colour marks one thing: whatever reaches the deepest well (in the sweep, whatever diverges).
- Dense, vector, and flat unless the view is a perspective. Lines are separate elements under
  one styled group, so overlapping runs build up ink.
- **No captions.** Each SVG has a `<title>`, which is its accessible name and hover tooltip.
- Images illustrate methods; they are not results. Experiment results appear only when an
  experiment has run.

## Roles

Components use roles, never raw hex.

| Role | Meaning | Used for |
|---|---|---|
| `--forward` | Forward pass | Diagram edges and nodes, figure structure (contours, data). Always quiet. |
| `--gradient` | Backward pass: the thing to notice | Section numbers, the title accent, figure paths and boundaries, logo arrows |
| `--gradient-soft` | 9% tint of `--gradient` | Highlights |
| `--loss` | Where the signal starts | The loss node in Figure 1 |
| `--decay-1…4` | `--gradient` fading into `--surface` at 100 / 70 / 45 / 24% | Depth in diagrams; lines and fills only |
| `--bg`, `--surface`, `--surface-subtle` | Paper | Page, the session entry, hover |
| `--border`, `--border-strong` | Edges | Section rules, figure frames |
| `--text`, `--text-muted` | Ink | Reading text; captions, abstracts and margin notes |
| `--action`, `--action-hover`, `--action-fg` | Primary buttons | Ink, so the accent keeps one meaning |

## Palette options

| Palette | Idea | `--gradient` light / dark | `--loss` light / dark |
|---|---|---|---|
| **Tomato** (chosen) | Tomato red on charcoal | `#cc3820` / `#ff6347` | same as text |
| **Carbon** (previous default) | Ink on paper; the gradient shown only by decay | `#141517` / `#f3f4f6` | same as text |
| **Ember** | The error signal as heat | `#c2410c` / `#ff7a45` | same as text |
| **Notebook** | Pen blue and red pencil | `#2347d0` / `#86a1ff` | `#c0352b` / `#ff8a7a` |
| **Chalk** | Chalk on slate | `#a15800` / `#f2c94c` | `#b3261e` / `#f4978e` |

All ten variants pass WCAG AA (4.5:1) for `--text`, `--text-muted` and `--gradient` on `--bg`
and `--surface`. `--decay-2` and below do not, so they are for lines and fills only.

Preview: run `python3 -m http.server 8000` and use the switcher at the bottom right (localhost
only), or add `?palette=ember` to any page. Once Tomato is confirmed, delete `palettes.css`, its
`<link>` tags, the switcher in `theme.js`, and the other options in `design/palettes.py`.

## Rules

Do:
- Write like a careful paper: precise, first-person plural, no slogans.
- Number sections and figures, and caption every figure with what it shows.
- Compute figures from real models, and link the code that made them.
- Give `--gradient` one meaning: the thing to notice.
- Keep the reading column near 64 characters, with generous space between sections.

Don't:
- No decorative or rasterised imagery. If an image does not explain something, it goes.
- No boxes around text unless the box carries meaning (the session entry).
- No second italic accent on the page.
- No text in `--decay-2` to `--decay-4`.
- No raw hex in components; add a role in `design/palettes.py` if one is missing.

## Decisions

| Date | Decision | By |
|---|---|---|
| 2026-12-09 | Palette: Tomato | Prabakaran (Surya to confirm) |
| 2026-12-09 | No rasterised plates; figures are computed vector graphics | Prabakaran |
| 2026-12-09 | Academic register | Prabakaran |
| 2026-12-09 | Inter for reading; EB Garamond only for titles and the one accent | Prabakaran |
| 2026-12-09 | Sections: Introduction, Sessions, Notes, Experiments, Participation | Prabakaran |
| 2026-12-09 | Reference experiment 00 removed; one computed plate per section | Prabakaran |
| 2026-12-10 | Images are uncaptioned views of one landscape (field, top view, saddle, perspective, basin) | Prabakaran |
| 2026-12-10 | Proposed: the group runs as a training loop (forward, loss, backward, update, step); sections tagged by step | Prabakaran (Surya to confirm) |
