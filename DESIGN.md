# backpropagate.ai design system (draft)

Status: **draft, open to critique and improvement.** Comment on the pull request or open an issue.
Live reference: [`design-system.html`](design-system.html). Press **G** on any page (or add `?grid`
to the URL) to see the columns.

## The idea

A grid, two faces and one signal.

- **One grid.** Every block sits on twelve columns and starts and ends on a column line. Spans
  are centred or mirrored, so the page is symmetric.
- **Two faces.** A modern sans (Mona Sans) for everything read and pressed, set wide and heavy
  as the block face for headings and labels; a classic serif (EB Garamond) only where a classic
  book would use one.
- **One signal.** Ink on half-white, and tomato red for one meaning: the backward pass, which on
  the page is the next action, the current session, and the step that sends corrections back.
- **Slots before pictures.** Every image has a reserved place (a slot) with a kind, a ratio and a
  measured size, and is made to fit it.

## Files

| File | What it is |
|---|---|
| `index.html` | The site. Each module is marked with a `<!-- MODULE … -->` comment and `data-module` |
| `styles.css` | Tokens, grid, type roles, elements, modules, dark theme, breakpoints, design-page styles |
| `site.js` | Nav (scrolled rule, menu, current section), slot sizes, the grid overlay, pending links |
| `theme.js` | Loads the saved light or dark theme before the first paint |
| `design-system.html` | The reference page: composition, grid, space, type, colour, slots, modules, elements, rules |
| `design/figures.py` | Computes the figures as SVG into `design/figures/` (for slots F0, F1, F2) |
| `design/plates.py` | Prepares public-domain plates from Wikimedia Commons into `assets/plates/` (for P1, P2) |
| `HOW-WE-WORK.md` | The method in full |
| `.github/ISSUE_TEMPLATE/*.yml` | The forms behind "Send a gradient", "Propose a topic" and "Offer a talk" |

No build step: the pages are plain HTML and CSS.

## Composition

The page answers a visitor's questions in the order they come. The action (Register) is offered
three times: in the bar, in the hero, and at the close.

| Module | The question it answers |
|---|---|
| nav | Where am I, and what can I do here? |
| hero | What is this, and when is the next session? |
| 01 Introduction | Why does the group exist? |
| 02 Method | How does it work? (the loop: forward, loss, backward, update, step) |
| 03 Sessions | When is it, and how do I come? (hour, event with Luma, schedule) |
| 04 Notes | What comes out of a session? |
| 05 Experiments | What gets tested afterwards? |
| 06 Participation | How do I take part? (form, other ways in) |
| cta | The one action, once more |
| footer | Everything else |

Splits alternate sides (image right in 01 and 05, left in 02 and 04) so the page zig-zags.

## Grid

| Width | Columns | Gutter | Margin | What changes |
|---|---|---|---|---|
| above 1100px | 12 | 24px | 48px | Everything as designed; content at most 1240px |
| 841–1100px | 12 | 24px | 40px | Section links move into a menu; type steps down once |
| 601–840px | 8 | 20px | 32px | Halves and thirds stack; quarters go two by two |
| 600px and below | 4 | 16px | 20px | One column of content; every slot is 4:3 |

Named spans (in `styles.css`): `.c-full` 12, `.c-wide` 10 centred, `.c-main` 8 centred, `.c-text`
6 centred (the reading measure), `.c-half-l` and `.c-half-r` 6, `.c-third` 4, `.c-quarter` 3.

- `.container` holds the page width and margins; `.grid` lays out the columns.
- A module that lays out its own children uses `.subgrid`, so inner blocks sit on the page's
  columns too (the two fields of a form row are three columns each).
- `.split` puts two halves on one row and stretches them to the same height.
- The hour of a session is drawn to scale on the grid: one column is five minutes, so 25 + 20 +
  15 minutes are 5 + 4 + 3 columns.

## Space

One unit of 8px; line heights on a 4px baseline.

| Token | Size | Its job |
|---|---|---|
| `--s8` | 128 | Above every section rule (96 on a tablet, 80 on a phone) |
| `--s7` | 96 | Between the parts of a section |
| `--s6` | 64 | From a section head to its body; under the head rule |
| `--s5` | 48 | Between blocks inside a module; before actions |
| `--s4` | 32 | From a heading to the text under it |
| `--s3` | 24 | Gutter; between fields |
| `--s2` | 16 | Between paragraphs; inside a slot |
| `--s1` | 8 | From a label to its heading |

## Type

| Role | Face | Size / line | Weight, width |
|---|---|---|---|
| Display | Mona Sans | 76 / 80 | 720, 100 |
| Heading 2 | Mona Sans | 48 / 52 | 680, 106 |
| Heading 3 | Mona Sans | 32 / 36 | 680, 106 |
| Heading 4 | Mona Sans | 20 / 28 | 620, 104 |
| Lead | Mona Sans | 21 / 32 | 400 |
| Body | Mona Sans | 17 / 28 | 400 |
| Small | Mona Sans | 14 / 20 | 400 |
| Label | Mona Sans, capitals | 12 / 16 | 600, 112 |
| Accent word in a title | EB Garamond italic, tomato | 1.1em | 500 |
| Quotation, definition | EB Garamond | 26 / 36, 21 / 32 | 400 |
| Numerals, mathematics | EB Garamond (italic for mathematics) | | |

Sizes step down at 1100, 840 and 600px (see `styles.css`, section 9). System monospace appears
only in code and slot labels.

## Colour

| Token | Light | Dark | Used for |
|---|---|---|---|
| `--bg` | `#f7f7f5` | `#121212` | The page: a neutral half-white, not cream |
| `--surface` | `#ffffff` | `#1a1a1a` | Fields, the calendar tile |
| `--surface-2` | `#efefec` | `#1e1e1d` | Slots |
| `--line` | `#dededa` | `#2c2c2a` | Rules inside a module |
| `--line-2` | `#c4c4bf` | `#474744` | Field and slot edges |
| `--ink` | `#121212` | `#f2f2ef` | Headings, rules between modules |
| `--ink-2` | `#353533` | `#cfcfca` | Reading text (10.6:1) |
| `--muted` | `#62625e` | `#9a9a95` | Labels and meta (5.7:1) |
| `--tomato` | `#e5432a` | `#ff6a4d` | Large type, rules, marks |
| `--tomato-ink` | `#cf3519` | `#ff6a4d` | Filled buttons and small red text (5.0:1 with white) |

On a tomato fill, text is white in light mode and ink in dark mode (`--on-tomato`).

## Slots

A slot (`.ph`) reserves the place of an image and shows its id, kind, ratio and live size in
pixels (written by `site.js`).

| Kind | Key | What it is | Made by |
|---|---|---|---|
| F · figure | tomato square | A figure we compute from a stated model; no caption | `design/figures.py` |
| P · plate | ink square | A public-domain image from the history of learning; one line of credit | `design/plates.py` |
| E · embed | open square | A frame from another service: Luma, a calendar, a form | the service |

Rules:

1. A slot spans whole columns: 12, 10, 8, 6, 4 or 3.
2. Beside text (in a `.split`), the slot takes the text's height. Its ratio (`--ratio`) is only
   a floor; pick one a little shorter than the text so the text decides.
3. Text beside a slot is trimmed to its cap height and last baseline (`.trim`, CSS `text-box`),
   so the two blocks start and end on the same line.
4. Alone, a slot keeps its ratio: 21:9 for a band, then 16:9, 4:3 or 1:1.
5. On a phone every slot is 4:3; a real image fills it with `object-fit: cover`.
6. Computed figures carry no caption. A plate carries one line of credit under it, aligned to
   its left edge.

The slots on the home page:

| Slot | Where | Span | Ratio | What goes there |
|---|---|---|---|---|
| F0 | Hero | 12 | 21:9 | The gradient field (`fig-field.svg`) |
| P1 | 01 Introduction | 6, right | 2:1 floor | Learning as turning around: Plato's cave, Saenredam, 1604 |
| F1 | 02 Method | 6, left | 5:4 floor | The loop as a wheel (`fig-wheel.svg`) |
| E1 | 03 Sessions | 6, right | 4:3 floor | Filled: the Session 01 poster from Luma, whole on its own paper (`.poster`) |
| P2 | 04 Notes | 6, left | 16:9 floor | Darwin, Notebook B, 1837 |
| F2 | 05 Experiments | 6, right | 21:9 floor | The sweep (`fig-sweep.svg`) |

## Modules

| Module | Class | On the grid |
|---|---|---|
| Nav | `.m-nav` | Brand · section links, centred on the page · GitHub, theme, Register. Sticky, 64px; a menu below 1100px |
| Hero | `.m-hero` | Centred: label, headline (10), lead (6), actions, facts (quarters), slot (12) |
| Section head | `.m-head` | Rule; number, name and step; title (left half) and deck (right half), top-aligned |
| Split | `.split` | Two halves on one row; a slot takes the text's height |
| Steps | `.steps` | Five rows: numeral, name, mathematics, what happens |
| Definition | `.defn` | A dictionary entry in Garamond (8, centred) |
| Hour | `.hour` | Three bars to scale: 5 + 4 + 3 columns |
| Event | `.event` | Calendar tile, title, details and actions (left) · the session's poster, linked to Luma (right) |
| Schedule | `.schedule` | Thirds, one month each; the current one ruled in tomato |
| Note | `.note` | A note in outline: five parts numbered with § |
| Entries | `.entries` | A list of notes or experiments: label, title, status |
| Form | `.form` | A subgrid of the left half; paired fields take three columns each |
| Ways | `.ways` | An index of links; its last line sits on the form's last line |
| Close | `.m-cta` | Centred, on tomato: label, one line, two actions |
| Footer | `.m-footer` | Quarters, then a bottom line |

New content goes into an existing module first. Add a module only when none fits, and add it to
this table and to the design page.

## Placeholders to fill

- **Luma (done for Session 01).** Registration is https://luma.com/ebakch5g. The date and time on
  the page are Luma's (Sunday 20 December 2026, 7:30 pm in New York), "Add to calendar" serves
  `assets/events/session-01.ics`, and E1 holds the poster. For the next session, copy the Luma
  URL, time and poster the same way; the Luma page is the source of truth for the date.
- **Google Form.** Create the form, then either set the form's `action` to
  `https://docs.google.com/forms/d/e/FORM_ID/formResponse`, rename each field to its
  `entry.NNNN` name and remove `disabled` from the fieldset, or replace the form with the Google
  Forms embed. Marked `TODO (form)`.
- **Schedule.** The months of Sessions 02 and 03 are marked `TODO (schedule)`.
- **Images.** Make each image to its slot's measured size (shown in the slot), then replace the
  `<figure class="ph">` with the image.

## Rules

How we write:
- First person plural, plain words. Say what we do and how, as a careful paper would. No
  slogans, no superlatives.
- Lead with the question; then the working; then what changed.
- One idea a sentence. Prefer a colon to a dash, and a full stop to either.
- Name what is not yet known (a date, a venue, a topic) instead of filling it with promise.
- Credit by name: people, plates and sources.

How we set the page:
- Whole columns only; spans centred or mirrored.
- Blocks side by side share a top line and a bottom line; a title and its deck start together.
- Every gap is a step on the scale, with one job.
- One tomato button in view, at most; tomato means the backward pass and the next action.
- A link with no address yet is drawn dashed and does nothing.
- The slot comes first; an image is made to fit it.

## Decisions

| Date | Decision | By |
|---|---|---|
| 2026-12-09 | Palette: Tomato | Prabakaran (Surya to confirm) |
| 2026-12-09 | Academic register | Prabakaran |
| 2026-12-09 | Sections: Introduction, Sessions, Notes, Experiments, Participation | Prabakaran |
| 2026-12-10 | Computed figures carry no captions | Prabakaran |
| 2026-12-10 | Proposed: the group runs as a training loop (forward, loss, backward, update, step) | Prabakaran (Surya to confirm) |
| 2026-12-10 | Layout first: images replaced by slots until the grid, margins and alignment are settled | Prabakaran |
| 2026-12-10 | A modular, symmetric twelve-column grid; sections built from named modules | Prabakaran |
| 2026-12-10 | Background: a neutral half-white in place of the warm paper, so the tomato reads at full strength | Prabakaran |
| 2026-12-10 | Type: a modern sans and a classic serif. Proposed: Mona Sans (in place of Source Sans 3) and EB Garamond | Prabakaran; faces proposed by Claude, for review |
| 2026-12-10 | Placeholders for Luma registration, a calendar link and a Google Form | Prabakaran |
| 2026-12-10 | The other palettes and the palette switcher are retired (Tomato kept) | Claude, for review |
| 2026-12-11 | Session 01 facts from Surya's PR #4 and the Luma page: date and time, Luma link, poster in E1, calendar file, Prabakaran listed first | Surya (PR #4); times from Luma |
