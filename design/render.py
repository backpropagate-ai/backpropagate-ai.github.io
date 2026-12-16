"""Makes the PNGs from the SVGs and design/cards.html: link preview, session poster, icons, logo files.

    python3 design/render.py        needs Pillow and playwright (python3 -m playwright install chromium)
"""
import io
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
LOGO = ROOT / "assets" / "logo"


def small(image, colours=256):
    return image.convert("RGB").quantize(colours, dither=Image.Dither.NONE)


with sync_playwright() as p:
    browser = p.chromium.launch()

    page = browser.new_page(viewport={"width": 1200, "height": 1900})
    page.goto((ROOT / "design" / "cards.html").as_uri(), wait_until="networkidle")
    page.evaluate("() => document.fonts.ready")
    shot = lambda sel: Image.open(io.BytesIO(page.locator(sel).screenshot()))
    small(shot("#preview"), 128).save(ROOT / "og-image.png", optimize=True)
    shot("#poster").convert("RGB").save(ROOT / "assets" / "events" / "session-01-luma.png", optimize=True)

    def svg(file, width, height):
        """An SVG at an exact size, on a transparent ground."""
        page = browser.new_page(viewport={"width": width, "height": height})
        page.set_content(f'<body style="margin:0"><style>svg{{display:block;width:{width}px;height:{height}px}}</style>' + file.read_text())
        image = Image.open(io.BytesIO(page.screenshot(omit_background=True))).convert("RGBA")
        page.close()
        return image

    for name, file, w, h in (("logo-badge-1024.png", "logo-badge.svg", 1024, 1024), ("logo-badge-512.png", "logo-badge.svg", 512, 512), ("logo-badge-512.webp", "logo-badge.svg", 512, 512),
                             ("logo-badge-light-512.png", "logo-badge-light.svg", 512, 512), ("logo-mark-1024.png", "logo-mark.svg", 1024, 854), ("logo-mark-512.png", "logo-mark.svg", 512, 427),
                             ("logo-mark-dark-512.png", "logo-mark-dark.svg", 512, 427), ("logo-wordmark-1200.png", "logo-wordmark.svg", 1200, 150), ("logo-wordmark-dark-1200.png", "logo-wordmark-dark.svg", 1200, 150)):
        svg(LOGO / file, w, h).save(LOGO / name)

    touch = Image.new("RGB", (180, 180), "#0D3B38")                    # iOS rounds the corners itself
    icon = svg(ROOT / "favicon.svg", 180, 180)
    touch.paste(icon, (0, 0), icon)
    touch.save(ROOT / "apple-touch-icon.png", optimize=True)
    svg(ROOT / "favicon.svg", 256, 256).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    browser.close()
print("done")
