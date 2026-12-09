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
| `design/figures.py` | Trains reference experiment 00 and writes the SVG figures to `design/figures/` |
| `design/build_design_page.py` | Inlines the figures into both pages and builds `design-system.html` |
| `theme.js` | Loads the saved theme and palette before first paint; localhost-only palette switcher |
| `.github/ISSUE_TEMPLATE/propose-a-session.yml` | The form behind "Propose a topic" and "Offer a talk" |

Rebuild after changing palettes, figures or the template:

```sh
python3 design/palettes.py && python3 design/figures.py && python3 design/build_design_page.py
```

`design/figures.py` needs numpy and contourpy.

## Structure

The homepage is a short document in five numbered sections.

| Section | What it holds |
|---|---|
| Title | Title, a one-paragraph abstract, Figure 1 (the backprop diagram) |
| 1 Introduction | Results travel as the forward pass; the group works on the backward pass. Who convenes it, and how the rest of the page is organised |
| 2 Sessions | The hour in three parts (seminar 25, teardown 20, open gradients 15), Session 01 (abstract, convenors, venue, attendance), how to propose the next |
| 3 Notes | The fixed structure of a note: question, method, result, open problems |
| 4 Experiments | How experiments run, and reference experiment 00 with Figures 2 and 3 |
| 5 Participation | Register, propose a topic, offer a talk, follow on GitHub |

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

Figures are computed, not drawn. `design/figures.py` trains reference experiment 00, a 2-16-16-1
tanh MLP on two moons (seeded, full-batch gradient descent with momentum), and writes:

- **Figure 2**, `fig-loss-landscape.svg`: log-loss contours on the plane of the top two principal
  directions of the weight trajectory (91% + 8% of its variance), with the optimisation path.
- **Figure 3**, `fig-decision-boundary.svg`: the training data, probability contours, and the
  learned boundary p = 0.5.

Figure 1 is the hero diagram: backpropagation in a two-layer network, labelled (1) loss,
(2) backpropagate, (3) update.

Rules: vector only; structure in `--forward`, the one thing to notice in `--gradient`; every
figure is numbered and captioned with what it shows; the code that made it is linked.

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
