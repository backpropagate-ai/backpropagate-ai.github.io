# The design of backpropagate.ai

Status: open for critique. The same things, live: [`design-system.html`](design-system.html).

## The idea

**One rule for every picture: take a function that machine learning uses, and cut it into flat bands
of colour.** Landscapes, manifolds and distributions, seen from above. The curves are uneven because
the functions are. Nothing is drawn by hand, and each card turns over to show how its picture was made.

Everything else is quiet, so that the pictures and the words carry the page.

## Files

| File | What it is |
|---|---|
| `index.html`, `404.html` | The pages. Plain HTML, no build step |
| `llms.txt`, `llms-full.txt`, `llm.txt`, `sessions.json` | Machine-readable site index, full Markdown snapshot and structured sessions feed for AI agents |
| `blog/building-an-ml-community-in-2027/` | First blog post and its link preview. The homepage feature and Blog links go directly to the post |
| `blog/post.css` | Article layout and interactive example |
| `styles.css` | Colours, type, layout, day and night |
| `site.js` | The menu, the current section in the bar, the cards that turn |
| `landscape.js` | The moving header |
| `theme.js` | Loads the saved light or dark choice before the first paint |
| `design/art.py` | Makes every picture, into `assets/art/` |
| `design/logo.py` | Makes the mark, into `assets/logo/` and `favicon.svg` |
| `design/cards.html`, `design/render.py` | The session poster and the link preview, and all the PNGs |
| `slides/` | The session slides: a Marp theme from this file, a LaTeX preamble with the same tokens, the decks |

`design/figures.py`, `design/plates.py`, `design/figures/` and `assets/plates/` belong to the earlier
design and are no longer used.

## The pictures

| Where | Picture | Function |
|---|---|---|
| Header | `landscape` | The loss of a small network on a flat slice of its weights, moving through six trained solutions |
| Blog cover | `community` | Kernel density of three groups of twelve points drawn with seed 2027 |
| Sessions | `manifold` | Each point's position along a rolled-up curve, learned by a network |
| Objectives | `gaussian-process` | One draw from a Gaussian process |
| How we work | `residual-network` | An untrained residual network |
| Notes and experiments | `density` | Log density of four correlated Gaussians |
| Participation | `flow` | One wide Gaussian carried by an area-keeping flow |

How a picture is cut: about ten wide bands in the order powder, pistachio, celadon, butter, ivory, with
a fine band after every second edge. Choose pictures that run to the edges of the frame, not a cluster
in the middle. What is written on the back of a card must match the code.

## Colour

| Token | Day | Night | Used for |
|---|---|---|---|
| `--powder` | `#c6e3f7` | `#a9cbe2` | Pictures |
| `--pistachio` | `#ddefb4` | `#c3da97` | Pictures, tags, the current section |
| `--celadon` | `#a0dcbb` | `#86c7a4` | Pictures, hover |
| `--butter` | `#fbe48a` | `#e6ce74` | Pictures, the one highlighted card in a row |
| `--ivory` | `#fff9e0` | `#efe8c8` | Pictures, the back of a card |
| `--on-art` | `#0d3b38` | `#0d3b38` | Text on any of the five, at least 6:1 |
| `--bg` | `#ffffff` | `#0a1f1d` | The page |
| `--card` | `#f4f7ec` | `#12302d` | Quiet surfaces |
| `--ink` | `#0d3b38` | `#f3f1dc` | Headings |
| `--text` | `#3b5956` | `#cfddd3` | Reading text |
| `--quiet` | `#587471` | `#9bb3ab` | Secondary text |
| `--btn`, `--on-btn` | `#0d3b38`, white | `#e6ce74`, `#0d3b38` | The button |

## Type

Unbounded for headings, numerals and the name: 800 in the header, 700 for section headings, 600 for
small titles. Mona Sans for everything else. JetBrains Mono for code, with its ligatures off so that
`!=` stays `!=`. No serif, no italics except titles of works.

## Layout

- The page is at most 1240px wide. Every section opens the same way: the picture card, then the
  heading and a short text beside it. Anything long follows at full width.
- One corner radius (`--r`, 28px) for pictures and cards, and round buttons. No outlines, rules or shadows.
- The bar stays at the top. Nothing else sticks while the page scrolls.
- Below 1240px the section links move into a menu; below 860px the sections stack; below 700px
  everything is one column. A phone held sideways gets a header that fits one screen.

## Motion

Only the header moves: slowly, without end, at about 30 pictures a second, and not while it is off screen.
It can be paused, and it stays still for anyone who asks their system for less motion. If a browser
cannot run it, the still picture stays. Cards turn when someone clicks them.

## The mark

Three dots, two dots, one dot, with every link present and every arrow pointing back. `logo-mark` on
light, `logo-mark-dark` on dark, `logo-badge` for icons, `logo-landscape` for large uses.

## Slides

The slides of a session follow the same rules, at 1920 × 1080. They are built locally: Marp for the
slides, LaTeX for the formulas and the figures, SVG for every picture. The theme, the build, the
LaTeX preamble and the decks are in [`slides/`](slides/README.md).

- The grid: 120px margins on all four sides, and twelve columns of 118px with 24px gutters. Every
  card, picture and figure starts and ends on a column edge; `make check` flags one that does not.

- The cover is the header: the landscape, with the title over it in `--on-art`. Each part opens the
  way a section does: the picture card, then the heading beside it.
- The current part is a pistachio tag at the top of each slide; the source is a quiet line at the
  bottom.
- Cards sit on `--card`; one card in a row may be butter. Tables sit on quiet bands, without rules.
- Formulas are LaTeX, typeset into SVG. Figures are LaTeX (TikZ) drawn at slide size with the same
  colours and faces, turned into SVG with their letters as outlines.

## A new session

1. Write its picture as a function in `design/art.py`, add it to `PICTURES`, and run the file.
2. In `index.html`, move the last session into Previous sessions; then change the card and its back, the event, the objectives and readings, and the months.
3. In `design/cards.html`, change the title, the photo, the name and the picture; run `design/render.py`.
4. Update `assets/events/`, `llms.txt`, `llms-full.txt`, `llm.txt`, `sessions.json`, `sitemap.xml`, the link preview texts and the structured data in `index.html`.
5. Upload the poster to Luma. The Luma page is the source of truth for the date.

## How we write

- First person plural, plain words. Say what we do and how, as a careful paper would. No slogans, no
  superlatives, and no analogies where a plain statement will do.
- Lead with the question; then the working; then what we learned.
- One idea a sentence. Prefer a colon to a dash, and a full stop to either.
- Name what is not yet known instead of filling it with promise.
- Very few calls to action: one button in the header, one beside the session.
- Credit by name.

## Still open

- The dates of Sessions 03 and 04, and whether Session 03 takes an open problem from Session 01.
- The dates and venues for in-person meetups and monthly model showcases.
- A form for people who want to hear about later sessions. An earlier one is in git history
  (`index.html` at `1d5bf2a`).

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
| 2026-12-13 | Reconciled PR #3 with PR #4: Ember palette, Sessions first, simplified "ML working group" hero, personal site links kept in footer, and all homepage image slots filled with figures and plates | Surya |
| 2026-12-14 | Session 01 is "An Introduction to Neurosymbolic and Verifiable AI Systems", the first session of the series From Symbols to Verification and Discovery with AI, with its abstract, objectives and readings. The site no longer uses the phrase "formal verification"; the poster and the link preview were redrawn with the new title | Prabakaran |
| 2026-12-15 | New copy. The headline is "Open ML research and working group"; the group focuses on interesting areas of machine learning and explores their problem spaces through experiments. No analogies. People share ideas, and notes carry credits. Two Register buttons on the page, and no others | Prabakaran; drafted by Claude, for Surya to review |
| 2026-12-15 | New look, replacing the Ember palette, EB Garamond, the rules and the plates. One rule for the pictures: functions from machine learning cut into flat contour bands. Five soft colours and one ink. Unbounded for headings. No outlines | Prabakaran; built by Claude, for Surya to review |
| 2026-12-15 | The header is a moving 2D loss landscape, and the only thing that moves. Pictures are cards that turn to show how they were made. Captions, the two moons and the saddle were tried and dropped | Prabakaran |
| 2026-12-15 | The mark keeps the network, all six crossings and the arrows pointing back, with bowed links | Prabakaran |
| 2026-12-15 | Pictures no longer stick while the page scrolls; they stuck by a different amount in each section, which felt odd | Prabakaran; measured and fixed by Claude |
| 2026-12-15 | At night the page goes dark and the pictures keep their colours, a little softer. Darker versions of the pictures were tried and looked muddy | Claude, for review |
| 2026-12-16 | Session 01 is "An Introduction to Neurosymbolics and Verification in AI Systems". The heading of Sessions is the name of the series, in place of "How do we know an answer is right?" | Prabakaran |
| 2026-12-16 | The networks behind the header and the Sessions picture have 1,009 weights in three hidden layers (before: 151 and 337, in two). The view of the header was turned so that its valleys do not look like a face | Prabakaran; compared and built by Claude |
| 2026-12-20 | Slides follow this file: a Marp theme, a LaTeX preamble with the same tokens, JetBrains Mono for code, and a twelve-column grid. Session decks are built locally, in `slides/`, instead of in Claude Slides | Prabakaran; built by Claude |
| 2026-12-22 | Session 02 is AI Roundup 2026, on 28 December; the open problem from Session 01 moves to Session 03. Past sessions close into rows under Previous sessions, with their objectives and readings kept | Prabakaran; built by Claude |
| 2026-12-23 | Registration for the next session happens on the page: Luma's form sits in the session card, in place of the poster and the Register on Luma button; Luma shows the poster as its cover. Session 02 moves from 28 to 30 December | Prabakaran; built by Claude |
