# Slides

The slides of backpropagate.ai sessions, in the look of [`DESIGN.md`](../DESIGN.md). Marp for the
slides, LaTeX for the formulas and the figures, SVG for every picture. Everything builds and shows
without a network: the fonts are in `fonts/`.

| Deck | What it is |
|---|---|
| `session-01.md` | Session 01, An Introduction to Neurosymbolics and Verification in AI Systems. 60 slides: the main talk (cover, three sections and the closing slide "Next session: a deep dive and hands-on workshop") and an appendix with a glossary, background slides, worked flows and numbered references. The cover and dividers use `_paginate: skip`, so page numbers count content slides only. A PDF of the deck is in `pdf/` |

## Build and present

```sh
npm install          # once
make                 # figures, then session-01.html
open session-01.html # full screen with F; presenter view (notes, next slide, timer) with P
make pdf             # out/session-01.pdf, with the notes as PDF comments
```

Needs Node, TeX Live with `xelatex`, `pdftocairo` (Poppler), Python 3 with Playwright, and a Chromium
(Playwright's, or Chrome) for PDF and PNG.

## The grid

Every slide is 1920 × 1080 with 120px margins on all four sides, so content sits in 1680 × 840. It
has twelve columns of 118px with 24px gutters, and the same 24px between rows. Every card, picture
and figure starts and ends on a column edge. The part tag, the source line, the wordmark and the page
number sit in the margins.

| To place | Write |
|---|---|
| Equal columns (2, 3, 4 or 6) | `<div class="cols">`, a blank line, the columns, a blank line, `</div>` |
| Two unequal columns | `cols c8-4`, `c4-8`, `c7-5`, `c5-7`, `c9-3` or `c3-9` |
| Anything else | `<div class="g12">` with children `s1` to `s12` (columns spanned) and `at1` to `at12` (first column) |

`make check` flags a slide where something runs past the margins, or where a block's edge misses a
column edge. `make gridshots` saves each slide with the columns drawn over it, into `out/grid/`.

## Write

Each deck is one Markdown file; slides are separated by `---`.

| To get | Write |
|---|---|
| A slide title | `## Title` |
| The current part, as a tag at the top | `<!-- _header: "Section 1 · backpropagate.ai" -->` |
| The source, at the bottom | `<!-- _footer: "Chen et al. (2021), eq. 1." -->` |
| Presenter notes | any other `<!-- ... -->` comment; start with the minutes, "2 minutes." |
| A formula | `$p_\theta(y \mid x)$` inline, `$$ ... $$` on its own line (LaTeX, typeset into SVG) |
| Code | a fenced block with its language |
| A card | `<div class="card">`; `card hi` for the one highlighted card in a row |
| A figure | `<p class="fig"><img src="figures/NAME.svg" alt="..."></p>` |
| A part divider | `<!-- _class: divider -->`, a picture from `art/`, then `<div class="side">` (see the deck) |
| A reveal | repeat the slide, and on the first copy give the part to come `class="later"` |

Markdown keeps working inside a `<div>` only with a blank line after the opening tag and before the
closing one. `make scripts` writes each talk out slide by slide, with the minutes, into `out/`.

## Figures and pictures

| Kind | Source | Built into |
|---|---|---|
| A diagram in LaTeX (TikZ) | `figures/tex/NAME.tex`: `\documentclass[tikz,border=1pt]{standalone}` and `\input{preamble}` | `figures/NAME.svg`, by xelatex and pdftocairo, with the letters as outlines |
| A drawing in SVG with text | `figures/src/NAME.svg` | `figures/NAME.svg`, with the letters as outlines (`tools/outline.py`) |
| A picture of the site | `art/`, copies of `../assets/art/` made by `design/art.py`; `make art` refreshes them | used as it is |

`figures/tex/preamble.tex` holds the colours and faces of `DESIGN.md`. A figure is drawn at slide
size: 1pt in TikZ is 4/3 px on the slide, so 21pt text matches the 28px text of a card. Name each
figure after its deck (`session-01-flywheels.tex`).

## Files

| Path | What it is |
|---|---|
| `theme/backpropagate.css` | The theme: `DESIGN.md` as a Marp theme, with the grid |
| `fonts/` | Unbounded, Mona Sans and JetBrains Mono, under the SIL Open Font License (the licences beside them); `static/` holds fixed weights for LaTeX |
| `art/` | The site's pictures and the wordmark |
| `figures/` | Built figures, and their sources in `tex/` |
| `tools/` | `check.py` (margins and grid), `outline.py`, `sheets.py` (nine slides to a sheet), `script.py` |
| `Makefile`, `marp.config.mjs`, `package.json` | The build |
