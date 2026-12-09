"""Build design-system.html from its template.

Run from the repo root:  python3 design/palettes.py && python3 design/build_design_page.py

The logo mark and the backprop diagram are copied from index.html, so the
design page always shows what the site ships.
"""

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

spec = importlib.util.spec_from_file_location("palettes", HERE / "palettes.py")
palettes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(palettes)

META = {
    "carbon": ("Carbon", "current",
               "Ink on paper. The gradient is ink too, told apart only by the decay ramp. "
               "Quiet and typographic."),
    "ember": ("Ember", "warm · one accent",
              "The error signal as heat. One ember orange flows back through warm paper and ink; "
              "the only colour on the page is the backward pass."),
    "notebook": ("Notebook", "two-colour",
                 "A shared lab notebook. Fountain-pen blue for what we learned, red pencil for "
                 "what broke (the loss). Graph-paper background."),
    "chalk": ("Chalk", "dark-first",
              "The seminar blackboard. Chalk white on slate, chalk yellow for gradients, chalk "
              "pink for the loss. Light mode becomes a whiteboard with amber marker."),
    "tomato": ("Tomato", "chosen · charcoal",
               "Tomato red on charcoal. Softer than black ink, with a red that reads as signal. "
               "Dark mode is true charcoal grey, not near-black."),
}

CHIPS = ["bg", "surface", "text", "gradient", "loss"]


def between(s: str, start_marker: str, end_marker: str, include: bool) -> str:
    i = s.index(start_marker)
    j = s.index(end_marker, i) + (len(end_marker) if include else 0)
    if not include:
        i = s.index(">", i) + 1
    return s[i:j]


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
              <span class="section-tag">Sessions · monthly</span>
              <p class="pal-h">Everyone shares the forward pass. <span class="accent">We share the gradients.</span></p>
              <span class="pill">Seminar + discussion · Dec 2026</span>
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
    index = (ROOT / "index.html").read_text()
    brand = between(index, '<svg class="brand-mark"', "</svg>", include=False).strip("\n")
    diagram = between(index, '<svg class="hero-graph"', "</svg>", include=True)
    order = ["tomato"] + [k for k in palettes.PALETTES if k != "tomato"]  # chosen palette first
    cards = "\n".join(card(k) for k in order)
    assert set(META) == set(palettes.PALETTES), "META and PALETTES disagree"

    tpl = (HERE / "design-system.template.html").read_text()
    out = (
        tpl.replace("{{BRAND}}", brand)
        .replace("{{DIAGRAM}}", "    " + diagram)
        .replace("{{PALETTE_CARDS}}", cards)
    )
    assert "{{" not in out
    (ROOT / "design-system.html").write_text(out)
    print(f"wrote design-system.html ({len(out.splitlines())} lines)")


if __name__ == "__main__":
    main()
