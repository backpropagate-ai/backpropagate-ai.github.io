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

**Every section answers one visitor question.** The page is built around what someone who builds
or studies ML needs to do. Plates sit beside the content as quiet visuals; content comes first.

| Section | Visitor question | What it shows |
|---|---|---|
| Hero | What is this? Is it for me? When is the next one? | One-line description, the annotated backprop diagram, the next-session line |
| How it works | What happens? | Session → note → open experiment, each with specifics (`.cards-grid`) |
| I · Sessions | How do I attend? | Session card (hosts, when & where, format, who), next topic, propose or lead one |
| II · Notes | What can I read? | The four questions every note answers (`.note-format`): question, tried, result, next |
| III · Open experiments | What can I work on? | Three steps to contribute (`.steps`): pick a task, reproduce the baseline, change one thing |
| Join | How do I get involved? | Four ways in (`.join-grid`), each linking somewhere real |
| Footer | Who made this? | Colophon (`.colophon`) and links |

Sections with a plate use `.with-plate` (text left, plate right; stacked on mobile, text first).
"Propose a topic" and "Lead a session" open the issue form in
`.github/ISSUE_TEMPLATE/propose-a-session.yml`. GitHub reads issue forms from the default branch,
so those links work once this is merged.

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

Three voices, one meaning each, on **one optical scale**. Headlines (h1, h2) are set in EB Garamond
500; Inter carries everything people read; Martian Mono the labels and maths. `font-size-adjust: 0.546` on `<html>`
draws every face at Inter's x-height (measured: Inter 0.546, EB Garamond 0.414, Martian Mono
0.610 em). Garamond scales up about 32%; Martian Mono's caps land on Inter's cap height. Font
sizes in the CSS therefore mean "the size Inter would be".
- **Inter** for everything people read: the modern page.
- **Martian Mono** (condensed) for the machine: labels, metadata, maths.
- **EB Garamond**, a revival of Claude Garamond's 16th-century types, for the classics: one
  italic accent per page, in the hero (`.classic`; every other heading stays plain), Roman numerals for sections (`.numeral`), the ⁂
  divider (`.fleuron`) and drop caps in long-form notes (`.dropcap`). Never body text on the
  homepage.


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
- **Credit every plate and say why it's there:** title, maker, year and a link to its Commons
  page, then one plain line (`.plate-why`) on what the image has to do with the section.
  Public domain or computed by us, nothing else.
- **Two shapes:** 2:1 for figures and panels, 5:1 strips for section bands. Masks under ~30 KB.

On the homepage, each section has one symbolic plate from the history of computation and
information, with a one-line reason: Llull's *Figura A* (How it works: everything joined to
everything, like a fully connected layer), Leibniz's I Ching diagram (Sessions: binary found by
comparing notes), Lovelace's Note G (Notes: the first program was a note), Kepler's nested solids
(Experiments: the data beat the beautiful model) and Claude Shannon (Join: small experiments
count). The rest of the manifest is the design page's gallery. Tomato appears in plates only where it means something:
Rosenblatt's own red cells and our descent paths.

## Specimens

`design/specimens.py` trains one small network (a 2-16-16-1 tanh MLP on two moons, seeded) and
draws three plates from it: the loss landscape on the PCA plane of its weight trajectory with the
real training path, the activation fields of its 16 second-layer neurons, and its wiring with the
strongest input-to-output path in the accent. They sit beside the historical plates in the same
one-bit style. On the homepage: the activation band under the hero and the loss landscape in
Experiments.

## Restraint

If an element adds no meaning or beauty, it goes. Rules instead of boxes; the hero figure without a
card; no background texture; one image per section; captions give the reason first and a short
credit second.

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
