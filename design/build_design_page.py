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


ON_HOMEPAGE = {"field-lines-1873", "flammarion-1888", "durer-rhinoceros-1515", "loss-landscape-contour"}


def plate_figure(p: dict) -> str:
    import html
    pid = p["id"]
    ar = p["aspect"].replace(":", " / ")
    layers = [f'<span class="plate-ink" style="--m: url(assets/plates/{pid}-ink.png)"></span>']
    if (ROOT / "assets" / "plates" / f"{pid}-accent.png").exists():
        layers.append(f'<span class="plate-accent" style="--m: url(assets/plates/{pid}-accent.png)"></span>')
    src = ""
    if p.get("commons"):
        url = "https://commons.wikimedia.org/wiki/" + p["commons"].replace(" ", "_")
        src = f' · <a href="{url}" target="_blank" rel="noopener noreferrer">{p["license"]}, Wikimedia Commons</a>'
    tags = [p["treatment"].replace("generated-", "computed · "), p["aspect"]]
    tag_html = "".join(f'<span class="plate-tag">{html.escape(t)}</span>' for t in tags)
    if pid in ON_HOMEPAGE:
        tag_html = '<span class="plate-tag on">on homepage</span>' + tag_html
    return f"""          <figure class="plate">
            <div class="plate-art" style="--ar: {ar}" role="img" aria-label="{html.escape(p['title'])}">
              {''.join(layers)}
            </div>
            <figcaption class="plate-cap"><b>{html.escape(p['title'])}</b> · {html.escape(p['credit'])}{src}</figcaption>
            <div class="plate-meta">{tag_html}</div>
            <p class="plate-idea">{html.escape(p['idea'])}</p>
          </figure>"""


def layers_html(pid: str) -> str:
    out = [f'<span class="plate-ink" style="--m: url(assets/plates/{pid}-ink.png)"></span>']
    if (ROOT / "assets" / "plates" / f"{pid}-accent.png").exists():
        out.append(f'<span class="plate-accent" style="--m: url(assets/plates/{pid}-accent.png)"></span>')
    return "".join(out)


def commons_link(p: dict) -> str:
    if not p.get("commons"):
        return ""
    url = "https://commons.wikimedia.org/wiki/" + p["commons"].replace(" ", "_")
    return f' · <a href="{url}" target="_blank" rel="noopener noreferrer">{p["license"]}, Wikimedia Commons</a>'


def year_key(y: str) -> int:
    return int("".join(ch for ch in y if ch.isdigit())[:4])


def cabinet(plates: list) -> str:
    import html
    items = [p for p in plates if not p["id"].endswith("-riso") and p["id"] != "loss-landscape-hachure"]
    items.sort(key=lambda p: year_key(p["year"]))
    cells = []
    for p in items:
        now = " is-now" if p["license"] == "Ours" else ""
        href = ("https://commons.wikimedia.org/wiki/" + p["commons"].replace(" ", "_")) if p.get("commons") else "#plates"
        target = ' target="_blank" rel="noopener noreferrer"' if p.get("commons") else ""
        cells.append(
            f'          <a class="cab-item{now}" href="{href}"{target} title="{html.escape(p["title"])}, {html.escape(p["credit"])}">\n'
            f'            <div class="plate-art plate--fill" style="--ar: 1 / 1; --focus: {p.get("focus", "50%")}">{layers_html(p["id"])}</div>\n'
            f'            <span class="cab-year">{html.escape(p["year"])}</span>\n'
            f'            <span class="cab-title">{html.escape(p["title"])}</span>\n'
            f'          </a>')
    return '        <div class="cabinet">\n' + "\n".join(cells) + "\n        </div>"


def diptych(plates: list) -> str:
    import html
    p = next(x for x in plates if x["id"] == "durer-rhinoceros-1515")
    return f"""        <div class="diptych">
          <figure class="plate diptych-then">
            <span class="diptych-label">Then</span>
            <div class="plate-art" style="--ar: 2 / 1" role="img" aria-label="{html.escape(p['title'])}">{layers_html(p['id'])}</div>
            <figcaption class="plate-cap"><b>{html.escape(p['title'])}</b> · {html.escape(p['credit'])}{commons_link(p)}</figcaption>
          </figure>
          <div class="hinge" aria-hidden="true">
            <span class="hinge-year">1515</span>
            <span class="hinge-idea">a model built from shared notes</span>
            <span class="hinge-year">2026</span>
          </div>
          <div class="diptych-now">
            <span class="diptych-label">Now</span>
            <p class="section-tag"><span class="numeral">II</span> Notes &amp; blog</p>
            <h2>What we learned, <em class="classic">written down</em></h2>
            <p class="panel-desc">Dürer never saw a rhinoceros; he drew one from a letter and a sketch. Our notes do the same job: what we tried, what happened, and what we would test next, written so someone else can build on it.</p>
            <ul class="entry-list">
              <li class="entry is-placeholder"><span class="entry-kind">Note</span><span class="entry-title">Session #01 recap: Formal Verification</span><span class="entry-status">After the session</span></li>
            </ul>
          </div>
        </div>"""


def main() -> None:
    import json
    index = (ROOT / "index.html").read_text()
    brand = between(index, '<svg class="brand-mark"', "</svg>", include=False).strip("\n")
    diagram = between(index, '<svg class="hero-graph"', "</svg>", include=True)
    order = ["tomato"] + [k for k in palettes.PALETTES if k != "tomato"]  # chosen palette first
    cards = "\n".join(card(k) for k in order)
    assert set(META) == set(palettes.PALETTES), "META and PALETTES disagree"

    plates = json.loads((HERE / "plates.json").read_text())
    gallery = "\n".join(plate_figure(p) for p in plates)

    tpl = (HERE / "design-system.template.html").read_text()
    tpl = tpl.replace("{{DIPTYCH}}", diptych(plates)).replace("{{CABINET}}", cabinet(plates))
    out = (
        tpl.replace("{{BRAND}}", brand)
        .replace("{{PLATE_GALLERY}}", gallery)
        .replace("{{DIAGRAM}}", "    " + diagram)
        .replace("{{PALETTE_CARDS}}", cards)
    )
    assert "{{" not in out
    (ROOT / "design-system.html").write_text(out)

    # The homepage cabinet comes from the same manifest
    start, end = "<!-- cabinet:start", "<!-- cabinet:end -->"
    i = index.index(start)
    i = index.index("-->", i) + 3
    j = index.index(end)
    index = index[:i] + "\n" + cabinet(plates) + "\n        " + index[j:]
    (ROOT / "index.html").write_text(index)
    print("updated the cabinet in index.html")
    print(f"wrote design-system.html ({len(out.splitlines())} lines)")


if __name__ == "__main__":
    main()
