"""Build design-system.html, and inline the computed figures into both pages.

Run from the repo root, after design/palettes.py and design/figures.py:

    python3 design/build_design_page.py

- Figures: the SVGs in design/figures/ are inlined between <!-- fig:NAME --> and <!-- /fig -->
  markers in index.html, and into the design page's Figures section.
- The logo mark and the hero diagram are copied from index.html, so the design page always
  shows what the site ships.
"""

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FIGS = HERE / "figures"

spec = importlib.util.spec_from_file_location("palettes", HERE / "palettes.py")
palettes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(palettes)

META = {
    "tomato": ("Tomato", "chosen · warm paper",
               "Tomato red on warm paper. The red reads as signal; the paper suits the plates. "
               "Dark mode is true charcoal grey, not near-black."),
    "carbon": ("Carbon", "previous default",
               "Ink on paper. The gradient is ink too, told apart only by the decay ramp."),
    "ember": ("Ember", "warm · one accent",
              "The error signal as heat: one ember orange on warm paper and ink."),
    "notebook": ("Notebook", "two-colour",
                 "Fountain-pen blue for what we learned, red pencil for what broke (the loss)."),
    "chalk": ("Chalk", "dark-first",
              "Chalk white on slate, chalk yellow for gradients, chalk pink for the loss."),
}
CHIPS = ["bg", "surface", "text", "gradient", "loss"]


def between(s: str, start_marker: str, end_marker: str, include: bool) -> str:
    i = s.index(start_marker)
    j = s.index(end_marker, i) + (len(end_marker) if include else 0)
    if not include:
        i = s.index(">", i) + 1
    return s[i:j]


def inline_figures(html: str) -> str:
    """Replace the content between <!-- fig:NAME --> and <!-- /fig --> with design/figures/fig-NAME.svg."""
    out, pos = [], 0
    while True:
        i = html.find("<!-- fig:", pos)
        if i < 0:
            out.append(html[pos:])
            return "".join(out)
        name = html[i + len("<!-- fig:"): html.index(" -->", i)]
        start = html.index("-->", i) + 3
        end = html.index("<!-- /fig -->", start)
        svg = (FIGS / f"fig-{name}.svg").read_text()
        out.append(html[pos:start] + svg)
        pos = end


def card(key: str) -> str:
    name, kind, idea = META[key]
    chips = "\n".join(
        f'              <div><div class="chip" style="background: var(--{c})"></div>'
        f'<span class="chip-label">{c}</span></div>'
        for c in CHIPS
    )
    return f"""          <article class="pal-card" data-palette="{key}">
            <div class="pal-head">
              <h3>{name}</h3>
              <span class="pal-kind"><span class="pal-active-tag">active · </span>{kind}</span>
            </div>
            <p class="pal-idea">{idea}</p>
            <div class="pal-figure" data-diagram></div>
            <div class="pal-sample">
              <span class="sec-n">2</span>
              <p class="pal-h">We share the <em class="classic">gradients.</em></p>
              <div class="pal-row">
                <a class="btn btn-primary" href="#palettes">Primary</a>
                <a class="btn btn-secondary" href="#palettes">Secondary &rarr;</a>
              </div>
            </div>
            <div class="pal-chips">
{chips}
            </div>
            <div>
              <div class="ramp" aria-hidden="true"><span></span><span></span><span></span><span></span></div>
              <div class="ramp-label"><span>decay-1</span><span>decay-4</span></div>
            </div>
            <div class="pal-actions">
              <button type="button" class="btn btn-primary" data-use-palette="{key}">Use on this page</button>
              <a class="btn btn-secondary" href="index.html?palette={key}">Preview homepage &rarr;</a>
            </div>
          </article>"""


def main() -> None:
    index_path = ROOT / "index.html"
    index = inline_figures(index_path.read_text())
    index_path.write_text(index)

    brand = between(index, '<svg class="brand-mark"', "</svg>", include=False).strip("\n")
    diagram = between(index, '<svg class="hero-graph"', "</svg>", include=True)
    order = ["tomato"] + [k for k in palettes.PALETTES if k != "tomato"]
    assert set(META) == set(palettes.PALETTES), "META and PALETTES disagree"

    tpl = (HERE / "design-system.template.html").read_text()
    out = (
        tpl.replace("{{BRAND}}", brand)
        .replace("{{DIAGRAM}}", "    " + diagram)
        .replace("{{PALETTE_CARDS}}", "\n".join(card(k) for k in order))
    )
    out = inline_figures(out)
    assert "{{" not in out
    (ROOT / "design-system.html").write_text(out)
    print(f"inlined figures into index.html; wrote design-system.html ({len(out.splitlines())} lines)")


if __name__ == "__main__":
    main()
