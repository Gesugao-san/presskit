#!/usr/bin/env python3
"""
Renders the "Get it on" store-style badges of the bucket: a rounded black (or
white) plate with the logo of a package manager on the left, a small caption
on top and the manager's name below, laid out like the Google Play badge.

All text is turned into vector outlines, so the SVG looks the same everywhere,
including GitHub, which shows README images without web fonts. Each badge is
written as SVG and as a PNG twice the SVG size. Logos come from badges/sources/: an SVG is
nested as vector, a PNG (where upstream publishes no vector logo) is embedded.

Needs Python 3 with fontTools, plus Playwright with Chromium for the PNG
renders, and the Google Sans font (variable, SIL Open Font License,
https://github.com/google/fonts/tree/main/ofl/googlesans), which is only
turned into outlines, not shipped.

Usage:
  python scripts/make_badges.py [--font PATH] [--no-png]
"""
import argparse
import asyncio
import base64
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "badges"
SOURCES = OUT_DIR / "sources"

# Geometry, in SVG px, for a badge 192 px tall: the Google Play badge
# (2576x763) scaled down 4 times.
HEIGHT = 192
BORDER = 4
RADIUS = 24
ICON_BOX = (44, 35, 122)  # x, y, size of the square the logo is fitted into
TEXT_X = 196
RIGHT_PAD = 44
CAPTION = {"baseline": 62, "cap": 30, "weight": 500}
NAME = {"baseline": 143, "cap": 58, "weight": 500}


@dataclass(frozen=True)
class Theme:
    """Colors of one badge variant."""
    suffix: str
    border: str
    fill: str
    text: str


THEMES = (
    Theme(suffix="", border="#A6A6A6", fill="#000000", text="#FFFFFF"),
    Theme(suffix="-light", border="#A6A6A6", fill="#FFFFFF", text="#000000"),
)


@dataclass(frozen=True)
class Badge:
    """One badge: output name, logo file, caption and big name."""
    slug: str
    logo: str
    caption: str
    name: str


BADGES = (
    Badge(slug="get-it-on-unigetui", logo="unigetui.svg", caption="GET IT ON", name="UniGetUI"),
    Badge(slug="install-with-scoop", logo="scoop.svg", caption="INSTALL WITH", name="Scoop"),
    Badge(slug="install-with-winget", logo="winget.png", caption="INSTALL WITH", name="WinGet"),
    Badge(slug="install-with-chocolatey", logo="chocolatey.png", caption="INSTALL WITH", name="Chocolatey"),
)


class Outliner:
    """Turns a line of text into one SVG path at a given cap height."""

    def __init__(self, font_path: Path, weight: int):
        font = TTFont(str(font_path))
        if "fvar" in font:
            font = instantiateVariableFont(font, {"wght": weight, "opsz": 18, "GRAD": 0})
        self.glyphs = font.getGlyphSet()
        self.cmap = font.getBestCmap()
        self.cap_height = font["OS/2"].sCapHeight

    def scale_for(self, cap: float) -> float:
        """Font units to px so that capital letters are `cap` px tall."""
        return cap / self.cap_height

    def path(self, text: str, x: float, baseline: float, cap: float) -> tuple[str, float]:
        """Returns the path data of `text` and its advance width in px."""
        scale = self.scale_for(cap)
        pen = SVGPathPen(self.glyphs)
        advance = 0.0
        for char in text:
            glyph_name = self.cmap.get(ord(char))
            if glyph_name is None:
                sys.exit(f"The font has no glyph for {char!r}")
            glyph = self.glyphs[glyph_name]
            # Font units grow upwards, SVG units downwards: flip y.
            glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x + advance, baseline)))
            advance += glyph.width * scale
        return pen.getCommands(), advance

    def ink_right(self, text: str, cap: float) -> float:
        """Right edge of the ink of `text`, which can differ from its advance."""
        scale = self.scale_for(cap)
        bounds = BoundsPen(self.glyphs)
        advance = 0.0
        for char in text:
            glyph = self.glyphs[self.cmap[ord(char)]]
            glyph.draw(TransformPen(bounds, (scale, 0, 0, scale, advance, 0)))
            advance += glyph.width * scale
        return bounds.bounds[2] if bounds.bounds else advance


def embed_logo(svg_text: str, prefix: str, box: tuple[float, float, float]) -> str:
    """
    Nests a logo SVG into the badge, fitted and centered in the square `box`.

    Ids and CSS classes get `prefix`, so that they cannot clash with the badge
    or with another logo on the same page.
    """
    match = re.search(r"<svg\b[^>]*>(.*)</svg>", svg_text, re.S)
    view_box = re.search(r'viewBox="([^"]+)"', svg_text)
    if not match or not view_box:
        sys.exit(f"Not an SVG with a viewBox: {prefix}")
    body = re.sub(r"<\?xml[^>]*\?>|<!--.*?-->", "", match.group(1), flags=re.S)
    body = re.sub(r'\bid="([^"]+)"', rf'id="{prefix}\1"', body)
    body = re.sub(r"url\(#([^)]+)\)", rf"url(#{prefix}\1)", body)
    body = re.sub(r'href="#([^"]+)"', rf'href="#{prefix}\1"', body)
    body = re.sub(r'class="([^"]+)"', lambda m: 'class="%s"' % " ".join(prefix + c for c in m.group(1).split()), body)
    body = re.sub(r"\.(st\d+)\b", rf".{prefix}\1", body)
    x, y, size = box
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{view_box.group(1)}" '
            f'preserveAspectRatio="xMidYMid meet">{body.strip()}</svg>')


def embed_raster(png: bytes, box: tuple[float, float, float]) -> str:
    """Embeds a square PNG logo as a data URI, fitted into the square `box`."""
    x, y, size = box
    data = base64.b64encode(png).decode("ascii")
    return (f'<image x="{x}" y="{y}" width="{size}" height="{size}" '
            f'preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{data}"/>')


def logo_markup(badge: Badge) -> str:
    """The logo of `badge`, nested as vector when it is an SVG, else embedded as a PNG."""
    source = SOURCES / badge.logo
    if source.suffix.lower() == ".png":
        return embed_raster(source.read_bytes(), ICON_BOX)
    return embed_logo(source.read_text(encoding="utf-8"), f"{badge.slug}-", ICON_BOX)


def badge_svg(badge: Badge, theme: Theme, caption_font: Outliner, name_font: Outliner) -> tuple[str, int]:
    """Builds the SVG of one badge and returns it with its width."""
    caption_path, _ = caption_font.path(badge.caption, TEXT_X, CAPTION["baseline"], CAPTION["cap"])
    name_path, _ = name_font.path(badge.name, TEXT_X, NAME["baseline"], NAME["cap"])
    text_right = max(caption_font.ink_right(badge.caption, CAPTION["cap"]),
                     name_font.ink_right(badge.name, NAME["cap"]))
    width = round(TEXT_X + text_right + RIGHT_PAD)
    logo = logo_markup(badge)
    label = f"{badge.caption.capitalize()} {badge.name}"
    inner = RADIUS - BORDER
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{width}" height="{HEIGHT}" viewBox="0 0 {width} {HEIGHT}" role="img" aria-label="{label}">\n'
        f"  <title>{label}</title>\n"
        f'  <rect width="{width}" height="{HEIGHT}" rx="{RADIUS}" fill="{theme.border}"/>\n'
        f'  <rect x="{BORDER}" y="{BORDER}" width="{width - 2 * BORDER}" height="{HEIGHT - 2 * BORDER}" '
        f'rx="{inner}" fill="{theme.fill}"/>\n'
        f"  {logo}\n"
        f'  <path fill="{theme.text}" d="{caption_path}"/>\n'
        f'  <path fill="{theme.text}" d="{name_path}"/>\n'
        f"</svg>\n"
    )
    return svg, width


async def render_pngs(jobs: list[tuple[Path, int]]) -> None:
    """Renders each SVG to a PNG next to it, at twice its size."""
    from playwright.async_api import async_playwright

    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        page = await browser.new_page(device_scale_factor=2)
        for svg_path, width in jobs:
            await page.set_viewport_size({"width": width, "height": HEIGHT})
            await page.set_content(f'<body style="margin:0">{svg_path.read_text(encoding="utf-8")}</body>')
            await page.locator("svg").first.screenshot(path=str(svg_path.with_suffix(".png")), omit_background=True)
        await browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0].strip())
    parser.add_argument("--font", type=Path, default=Path("GoogleSans[GRAD,opsz,wght].ttf"),
                        help="path to the Google Sans variable font")
    parser.add_argument("--no-png", action="store_true", help="write only the SVG files")
    args = parser.parse_args()
    if not args.font.is_file():
        sys.exit(f"Font not found: {args.font} (pass --font PATH)")

    caption_font = Outliner(args.font, CAPTION["weight"])
    name_font = Outliner(args.font, NAME["weight"])
    jobs = []
    for badge in BADGES:
        for theme in THEMES:
            svg, width = badge_svg(badge, theme, caption_font, name_font)
            out = OUT_DIR / f"{badge.slug}{theme.suffix}.svg"
            out.write_text(svg, encoding="utf-8")
            jobs.append((out, width))
            print(f"{out.relative_to(ROOT)}  {width}x{HEIGHT}")
    if not args.no_png:
        asyncio.run(render_pngs(jobs))


if __name__ == "__main__":
    main()

