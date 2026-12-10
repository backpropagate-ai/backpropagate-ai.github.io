"""Source of truth for the backpropagate.ai palette options.

Run `python3 design/palettes.py` from the repo root to regenerate `palettes.css`.
Each palette fills the same semantic roles (see DESIGN.md), for light and dark.
Once a palette is chosen, its values become the defaults in styles.css and the
other options can be deleted.
"""

from pathlib import Path

ROLES = [
    "bg", "surface", "surface-subtle", "border", "border-strong", "grid-dot",
    "text", "text-muted",
    "forward", "gradient", "gradient-fg", "loss", "loss-fg",
    "action", "action-hover", "action-fg",
    "shadow",
]

PALETTES = {
    "carbon": {
        "light": {
            "bg": "#f8f7f4", "surface": "#ffffff", "surface-subtle": "#f1efe9",
            "border": "#e5e2db", "border-strong": "#d3cfc5", "grid-dot": "rgba(20, 21, 23, 0.08)",
            "text": "#141517", "text-muted": "#6b6f76",
            "forward": "#141517", "gradient": "#141517", "gradient-fg": "#f8f7f4",
            "loss": "#141517", "loss-fg": "#f8f7f4",
            "action": "#141517", "action-hover": "#2d3036", "action-fg": "#f8f7f4",
            "shadow": "0 10px 30px rgba(20, 21, 23, 0.05)",
        },
        "dark": {
            "bg": "#0d0e11", "surface": "#14161b", "surface-subtle": "#1b1e25",
            "border": "#23262e", "border-strong": "#353945", "grid-dot": "rgba(255, 255, 255, 0.08)",
            "text": "#f3f4f6", "text-muted": "#8e939e",
            "forward": "#f3f4f6", "gradient": "#f3f4f6", "gradient-fg": "#0d0e11",
            "loss": "#f3f4f6", "loss-fg": "#0d0e11",
            "action": "#f3f4f6", "action-hover": "#d7dae0", "action-fg": "#0d0e11",
            "shadow": "0 12px 36px rgba(0, 0, 0, 0.35)",
        },
    },
    "ember": {
        "light": {
            "bg": "#f7f4ee", "surface": "#fffdf9", "surface-subtle": "#f0ebe2",
            "border": "#e7e0d4", "border-strong": "#d5cbbb", "grid-dot": "rgba(28, 24, 19, 0.08)",
            "text": "#1c1813", "text-muted": "#6f665c",
            "forward": "#1c1813", "gradient": "#c2410c", "gradient-fg": "#fffdf9",
            "loss": "#1c1813", "loss-fg": "#fffdf9",
            "action": "#1c1813", "action-hover": "#3a332b", "action-fg": "#fffdf9",
            "shadow": "0 10px 30px rgba(28, 24, 19, 0.06)",
        },
        "dark": {
            "bg": "#110f0d", "surface": "#191613", "surface-subtle": "#211d19",
            "border": "#2a2520", "border-strong": "#3b342d", "grid-dot": "rgba(255, 240, 225, 0.07)",
            "text": "#f4eee6", "text-muted": "#a0968a",
            "forward": "#f4eee6", "gradient": "#ff7a45", "gradient-fg": "#110f0d",
            "loss": "#f4eee6", "loss-fg": "#110f0d",
            "action": "#f4eee6", "action-hover": "#ddd4c8", "action-fg": "#110f0d",
            "shadow": "0 12px 36px rgba(0, 0, 0, 0.4)",
        },
    },
    "notebook": {
        "light": {
            "bg": "#f5f7fa", "surface": "#ffffff", "surface-subtle": "#edf1f6",
            "border": "#dfe5ee", "border-strong": "#c8d1de", "grid-dot": "rgba(35, 71, 208, 0.09)",
            "text": "#111827", "text-muted": "#5a6475",
            "forward": "#111827", "gradient": "#2347d0", "gradient-fg": "#ffffff",
            "loss": "#c0352b", "loss-fg": "#ffffff",
            "action": "#111827", "action-hover": "#263044", "action-fg": "#ffffff",
            "shadow": "0 10px 30px rgba(17, 24, 39, 0.05)",
        },
        "dark": {
            "bg": "#0b1120", "surface": "#111a2c", "surface-subtle": "#172238",
            "border": "#1e2a42", "border-strong": "#2b3a57", "grid-dot": "rgba(134, 161, 255, 0.09)",
            "text": "#e7ecf6", "text-muted": "#8d99b0",
            "forward": "#e7ecf6", "gradient": "#86a1ff", "gradient-fg": "#0b1120",
            "loss": "#ff8a7a", "loss-fg": "#0b1120",
            "action": "#e7ecf6", "action-hover": "#c9d2e4", "action-fg": "#0b1120",
            "shadow": "0 12px 36px rgba(0, 0, 0, 0.4)",
        },
    },
    "chalk": {
        "light": {
            "bg": "#f6f7f3", "surface": "#ffffff", "surface-subtle": "#eef1ea",
            "border": "#dde3da", "border-strong": "#c6cfc3", "grid-dot": "rgba(19, 32, 25, 0.08)",
            "text": "#132019", "text-muted": "#5b6a61",
            "forward": "#132019", "gradient": "#a15800", "gradient-fg": "#ffffff",
            "loss": "#b3261e", "loss-fg": "#ffffff",
            "action": "#132019", "action-hover": "#26362d", "action-fg": "#ffffff",
            "shadow": "0 10px 30px rgba(19, 32, 25, 0.05)",
        },
        "dark": {
            "bg": "#121a17", "surface": "#18221e", "surface-subtle": "#1f2b26",
            "border": "#25322c", "border-strong": "#34443b", "grid-dot": "rgba(236, 238, 228, 0.07)",
            "text": "#eceee4", "text-muted": "#97a49a",
            "forward": "#eceee4", "gradient": "#f2c94c", "gradient-fg": "#121a17",
            "loss": "#f4978e", "loss-fg": "#121a17",
            "action": "#eceee4", "action-hover": "#d4d8cb", "action-fg": "#121a17",
            "shadow": "0 12px 36px rgba(0, 0, 0, 0.4)",
        },
    },
    "tomato": {
        "light": {
            "bg": "#f4f1ea", "surface": "#faf8f3", "surface-subtle": "#ebe7de",
            "border": "#ddd7cb", "border-strong": "#c6bfb1", "grid-dot": "rgba(36, 37, 42, 0.08)",
            "text": "#24252a", "text-muted": "#625e57",
            "forward": "#24252a", "gradient": "#c4361f", "gradient-fg": "#ffffff",
            "loss": "#24252a", "loss-fg": "#faf8f3",
            "action": "#24252a", "action-hover": "#3b3c42", "action-fg": "#faf8f3",
            "shadow": "0 1px 2px rgba(36, 37, 42, 0.04), 0 14px 34px rgba(36, 37, 42, 0.07)",
        },
        "dark": {
            "bg": "#1b1b1d", "surface": "#232326", "surface-subtle": "#2b2b2f",
            "border": "#333338", "border-strong": "#48484e", "grid-dot": "rgba(255, 255, 255, 0.07)",
            "text": "#ecebe6", "text-muted": "#a6a39c",
            "forward": "#ecebe6", "gradient": "#ff6b4f", "gradient-fg": "#1b1b1d",
            "loss": "#ecebe6", "loss-fg": "#1b1b1d",
            "action": "#ecebe6", "action-hover": "#d5d4cf", "action-fg": "#1b1b1d",
            "shadow": "0 14px 36px rgba(0, 0, 0, 0.35)",
        },
    },
}


def block(selector: str, values: dict, indent: str = "") -> str:
    lines = [f"{indent}{selector} {{"]
    lines += [f"{indent}  --{role}: {values[role]};" for role in ROLES]
    lines.append(f"{indent}}}")
    return "\n".join(lines)


def palette_css(name: str, p: dict) -> str:
    sel = f'[data-palette="{name}"]'
    light = block(sel, p["light"])
    dark_forced = block(
        f'[data-theme="dark"]{sel},\n[data-theme="dark"] {sel}', p["dark"]
    )
    dark_system = block(
        f':root:not([data-theme="light"]){sel},\n  :root:not([data-theme="light"]) {sel}',
        p["dark"], indent="  ",
    )
    return (
        f"/* --- {name} --- */\n{light}\n\n{dark_forced}\n\n"
        f"@media (prefers-color-scheme: dark) {{\n{dark_system}\n}}\n"
    )


def main() -> None:
    for name, p in PALETTES.items():
        for mode in ("light", "dark"):
            missing = set(ROLES) - set(p[mode])
            assert not missing, f"{name}/{mode} missing {missing}"
    header = (
        "/* GENERATED by design/palettes.py: edit that file, not this one.\n"
        "   Palette options under review. Apply one with data-palette on <html>\n"
        "   (or on any element, to preview it locally). See DESIGN.md. */\n\n"
    )
    css = header + "\n".join(palette_css(n, p) for n, p in PALETTES.items())
    root = Path(__file__).resolve().parent.parent
    (root / "palettes.css").write_text(css)
    print(f"wrote palettes.css ({len(css.splitlines())} lines)")


if __name__ == "__main__":
    main()
