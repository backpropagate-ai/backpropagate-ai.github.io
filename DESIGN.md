# backpropagate.ai design system (v0, draft)

Status: **draft, open to critique and improvement.** Palette: Tomato (chosen by Prabakaran,
2026-12-09; Surya to confirm in PR #1). Comment on PR #1 or open an issue.
The other options stay in `palettes.css` for review and get deleted before merge.
Live reference: [`design-system.html`](design-system.html).

## The idea

The forward pass stays quiet. The backward pass carries the signal.

Everything on the page is neutral ink and paper except what stands for the backward pass:
what we learned. That gets the one signal colour, `--gradient`. Where the signal starts, the
loss, can get a second colour, `--loss`.

## Files

| File | What it is |
|---|---|
| `design/palettes.py` | Source of truth for every palette option. Edit this, not the CSS. |
| `palettes.css` | Generated from `palettes.py`. One block per palette, light and dark. |
| `styles.css` | Semantic roles with Tomato as the default, plus all components. |
| `theme.js` | Loads the saved theme and palette before first paint. On localhost it adds a palette switcher. |
| `design-system.html` | Generated from `design/design-system.template.html`. Palettes, tokens, type, motifs, components, rules. |

Rebuild after changing a palette or the template:

```sh
python3 design/palettes.py && python3 design/build_design_page.py
```

## Structure

**The page is a book; every chapter is a diptych.** One structure at the intersection of the
classic and the modern, so every other part of the system has one job inside it.

| Part | On the page | Holds |
|---|---|---|
| Frontispiece | Hero | Title and the annotated backprop plate |
| Preface | About | Who we are; why the backward pass |
| I · II · III | Sessions, Notes, Open experiments | One diptych each |
| Cabinet | Every plate | Abundance, in date order, c. 1490 → 2026 |
| Letters | Get involved | Correspondence: write to us |
| Colophon | Footer | How the site is made, with the logo as printer's mark |

**The diptych** (`.diptych`): a *then* panel (an archival plate, Garamond, charcoal ink), a hinge
(`.hinge`: two years and the shared idea in Garamond italic), and a *now* panel (our work, Inter
and mono, the gradient colour). Chapters:

| Chapter | Then | Hinge | Now |
|---|---|---|---|
| I · Sessions | Dürer, *Man Drawing a Lute*, 1525: two people work one apparatus | working it out together | Session #01 |
| II · Notes | Dürer, *The Rhinoceros*, 1515: drawn from a letter and a sketch | a model built from shared notes | Our notes |
| III · Open experiments | Muybridge, *The Horse in Motion*, 1878: settled by measurement | settle it by measurement | Open experiments, computed loss landscape |

The homepage is built this way: preface with a contents list (`.contents`), three diptych
chapters, the cabinet (`.cabinet`, generated from `design/plates.json` by
`design/build_design_page.py`, with a per-plate `focus` for the square crop), Letters, and the
colophon as the footer. The same pieces are documented live on `design-system.html` under
"01 · Structure".

## Roles

Components use roles, never raw hex.

| Role | Meaning | Used for |
|---|---|---|
| `--forward` | Forward pass | Diagram edges and nodes. Always quiet. `--forward-faint` is 14%. |
| `--gradient` | Backward pass: what we learned | Section tags, card numbers, headline accent, diagram gradients, logo arrows |
| `--gradient-soft` | 9% tint of `--gradient` | Pills, highlights |
| `--loss` | Where the signal starts | Loss node; later, "what broke" markers in notes |
| `--decay-1…4` | `--gradient` fading into `--surface` at 100 / 70 / 45 / 24% | Depth in diagrams and lists |
| `--bg`, `--surface`, `--surface-subtle` | Paper | Page, cards, hover and insets |
| `--border`, `--border-strong` | Edges | Dividers, hover edges, dashed placeholders |
| `--text`, `--text-muted` | Ink | Headings and body; secondary copy and metadata |
| `--action`, `--action-hover`, `--action-fg` | Primary buttons | Ink, so the accent keeps one meaning |

## Palette options

| Palette | Idea | `--gradient` light / dark | `--loss` light / dark |
|---|---|---|---|
| **Carbon** (previous default) | Ink on paper; the gradient is shown only by decay | `#141517` / `#f3f4f6` | same as text |
| **Ember** | The error signal as heat | `#c2410c` / `#ff7a45` | same as text |
| **Notebook** | Shared lab notebook: pen blue, red pencil, graph paper | `#2347d0` / `#86a1ff` | `#c0352b` / `#ff8a7a` |
| **Chalk** | The seminar blackboard; whiteboard in light mode | `#a15800` / `#f2c94c` | `#b3261e` / `#f4978e` |
| **Tomato** (chosen) | Tomato red on charcoal; dark mode is charcoal grey, not near-black | `#cc3820` / `#ff6347` | same as text |

All ten variants (five palettes × light/dark) were checked against WCAG AA (4.5:1): `--text`,
`--text-muted` and `--gradient` pass on both `--bg` and `--surface`. `--decay-2` does not pass
in the coloured palettes (2.8–4.5:1), so decay steps are for lines and fills only.

Trade-offs are listed on `design-system.html` under "07 · Decision".

### Previewing

- Run `python3 -m http.server 8000` and open `http://127.0.0.1:8000`. A switcher at the bottom
  right changes palettes. It only appears on localhost.
- Any page takes `?palette=carbon|ember|notebook|chalk|tomato`, which is saved for later visits.
- `design-system.html` shows them all side by side. Toggle ◐ for dark.

### When a palette is chosen

1. Copy its light and dark values into the `:root` blocks at the top of `styles.css`.
2. Delete `palettes.css`, its `<link>` tags, the switcher code in `theme.js`, and the other options in `design/palettes.py`.
3. Replace the Palettes section of `design-system.html` with the chosen palette, and record the decision below.

## Type

Three voices, one meaning each, on **one optical scale**: `font-size-adjust: 0.546` on `<html>`
draws every face at Inter's x-height (measured: Inter 0.546, EB Garamond 0.414, Martian Mono
0.610 em). Garamond scales up about 32%; Martian Mono's caps land on Inter's cap height. Font
sizes in the CSS therefore mean "the size Inter would be".
- **Inter** for everything people read: the modern page.
- **Martian Mono** (condensed) for the machine: labels, metadata, maths.
- **EB Garamond**, a revival of Claude Garamond's 16th-century types, for the classics: one
  italic accent word per heading (`.classic`), Roman numerals for sections (`.numeral`), the ⁂
  divider (`.fleuron`) and drop caps in long-form notes (`.dropcap`). Never body text on the
  homepage. The red of the accent sits close to the red chalk (sanguine) of Renaissance drawings.


- **Inter** for everything people read: display 700 at `clamp(2rem, 4.2vw, 3.1rem)` with −0.035em
  tracking, section headings 700, body 400 at 16px / 1.6.
- **Martian Mono**, condensed (width axis at 75%), for the wordmark, labels (600, 0.78rem, uppercase,
  0.08em, in `--gradient`), metadata and maths. Google Fonts serves no mono with ∂, subscripts or
  arrows, so those glyphs fall back to the system mono.
- **Corners:** `--radius` 6px for cards and panels, `--radius-sm` 3px for buttons, pills and chips.
  Only dots and diagram nodes are round.
- Open: a reading face (likely a serif) for long notes. Decide when the first note ships.

## Motifs

- **Decay:** gradients fade as they travel back. Use the ramp for depth.
- **Backward arrow:** arrows point back, with the logo's notched head. The forward pass is a
  plain faint line with no arrowhead.
- **Real notation:** maths in mono, only where it is true.
- **Paper:** a dot grid under the hero (graph paper in Notebook).

## Plates

Public-domain images and figures we compute, dithered to 1-bit masks and coloured by roles:
the ink is `--forward`, a second ink is `--gradient`. Plates follow the palette and dark mode
(line art turns into chalk on slate). A plate is two CSS-masked layers, so there are no coloured
image files to keep in sync.

| File | What it is |
|---|---|
| `design/plates.json` | Source of truth: Commons file, licence, credit, crop, treatment, aspect, the idea it carries |
| `design/build_plates.py` | Builds `assets/plates/<id>-ink.png` and, for two-ink plates, `<id>-accent.png` |
| `design/.plate-cache/` | Downloaded source images (gitignored). Fetch the Commons files listed in the manifest here. |

```sh
python3 design/build_plates.py   # needs Pillow and numpy
```

Treatments: `mono` (one ink), `riso` (shadows in ink, midtones in accent), `duotone` (the
source's own red marks in accent), and `generated-contour` / `generated-hachure` (a computed
loss landscape with gradient-descent paths in accent).

Rules:
- **One ink by default.** A second ink only when it means something: Rosenblatt's red cells, the
  descent paths, the field lines.
- **At most one annotated figure and one pasted print per page.** On the homepage both are the
  hero diagram: numbered steps (1 measure the error, 2 send it back, 3 nudge w), read right to left
  like the backward pass. Other pages can annotate a plate instead (`.plate--print` with
  `svg.plate-ann` marks and `.ann-label` labels). Marks in `--gradient`; every label must be true.
- **Credit every plate:** title, maker, year and a link to its Commons page. Public domain or
  computed by us, nothing else.
- **Two shapes:** 2:1 for figures and panels, 5:1 strips for section bands. Masks under ~30 KB.

On the homepage: the annotated hero diagram, the 1873 field-lines plate (Preface), the three
diptych plates (Dürer's lute, Dürer's rhinoceros, Muybridge) and the cabinet of every plate.
Tomato appears in plates only where it means something: Rosenblatt's own red cells and our
descent paths.

## Rules

Do:
- Give `--gradient` one meaning: the backward pass.
- Keep primary buttons ink (`--action`).
- Use `--loss` only for a loss or a failure.
- Draw diagrams with real maths, using the forward / gradient / loss roles.

Don't:
- No decorative gradients, glows or purple-to-blue "AI" washes.
- No second accent for variety; use weight or position.
- No text in `--decay-2` to `--decay-4`.
- No raw hex in components; add a role in `design/palettes.py` if one is missing.
- No icons standing in for words, and no hype words in copy.

## Decisions

| Date | Decision | By |
|---|---|---|
| 2026-12-09 | Palette: Tomato | Prabakaran (Surya to confirm in PR #1) |
