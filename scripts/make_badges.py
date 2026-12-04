#!/usr/bin/env python3
"""
Renders the "Get it on" store-style badges of the bucket: a rounded plate,
black or white with a black border, with the logo of a package manager on the
left, a small caption on top and the manager's name below. Every badge of the
set is equally wide and starts its logo at the same place, so a row or a
column of them lines up.

All text is turned into vector outlines, so the SVG looks the same everywhere,
including GitHub, which shows README images without web fonts. Each badge is
written as SVG and as a PNG twice the SVG size. Logos come from icons/: an SVG
is nested as vector, a PNG is embedded as a data URI.

Needs Python 3 with fontTools, plus Playwright with Chromium, which measures
the drawn area of each logo and renders the PNG files, and the Google Sans font (variable, SIL Open Font License,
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
ICONS = ROOT / "icons"

# Geometry, in SVG px, for a badge 192 px tall. Proportions follow the
# common unified store badges: a plain plate, the logo and the two lines of
# text side by side, every badge of the set equally wide.
HEIGHT = 192
RADIUS = 28
SIDE_PAD = 52     # least space between the plate's edge and the content
ICON_SIZE = 112   # square every logo is fitted into, before its optical scale
GAP = 30          # between the logo and the text
CAPTION = {"baseline": 72, "cap": 28, "weight": 500}
NAME = {"baseline": 150, "cap": 56, "weight": 500}


@dataclass(frozen=True)
class Theme:
    """Colors of one badge variant; `border` is drawn inside the plate."""
    suffix: str
    fill: str
    text: str
    border: str = ""
    border_width: float = 0


THEMES = (
    Theme(suffix="", fill="#000000", text="#FFFFFF"),
    Theme(suffix="-light", fill="#FFFFFF", text="#000000", border="#000000", border_width=5),
)


@dataclass(frozen=True)
class Badge:
    """
    One badge: output name, logo file, caption and big name.

    `scale` evens out how big logos look: a full square (UniGetUI) looks
    bigger than an open shape (the Scoop bowl) of the same size, so each logo
    gets a factor on ICON_SIZE, judged by eye. `mono` marks a logo drawn in
    one unspecified color (the GitHub mark), which would vanish on the black
    button; it takes the color of the text instead.
    """
    slug: str
    logo: str
    caption: str
    name: str
    scale: float = 1.0
    mono: bool = False  # a one-color logo, painted in the theme's text color
    dark_logo: str = ""  # upstream's own variant for dark backgrounds, if any


BADGES = (
    Badge(slug="manage-with-unigetui", logo="unigetui.svg", caption="MANAGE WITH", name="UniGetUI", scale=0.9),
    Badge(slug="install-with-scoop", logo="scoop.svg", caption="INSTALL WITH", name="Scoop", scale=1.02),
    Badge(slug="install-with-winget", logo="winget.svg", caption="INSTALL WITH", name="WinGet", scale=0.95),
    Badge(slug="install-with-chocolatey", logo="chocolatey.svg", caption="INSTALL WITH", name="Chocolatey", scale=1.05),
    Badge(slug="get-it-on-obtainx", logo="obtainx.svg", caption="GET IT ON", name="ObtainX", scale=1.0),
    Badge(slug="add-to-obtainium", logo="obtainium.svg", caption="ADD TO", name="Obtainium", scale=1.0),
    Badge(slug="add-to-obtainx", logo="obtainx.svg", caption="ADD TO", name="ObtainX", scale=1.0),
    Badge(slug="get-it-on-gitlab", logo="gitlab.svg", caption="GET IT ON", name="GitLab", scale=1.0),
    Badge(slug="get-it-on-gitgud", logo="gitgud.svg", caption="GET IT ON", name="GitGud", scale=0.9),
    Badge(slug="clone-it-from-gitlab", logo="gitlab.svg", caption="CLONE IT FROM", name="GitLab", scale=1.0),
    Badge(slug="clone-it-from-gitgud", logo="gitgud.svg", caption="CLONE IT FROM", name="GitGud", scale=0.9),
    Badge(slug="clone-it-from-github", logo="github.svg", caption="CLONE IT FROM", name="GitHub", scale=0.95, mono=True),
    Badge(slug="clone-it-from-codeberg", logo="codeberg.svg", caption="CLONE IT FROM", name="Codeberg", scale=1.0, dark_logo="codeberg-white.svg"),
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


def ink_view_boxes(sources: list[Path]) -> dict[Path, str]:
    """
    The tight box around what each SVG actually draws, as a viewBox value.

    Many icons keep empty margins inside their own viewBox (an Android
    adaptive icon keeps two thirds of its canvas empty), so fitting the
    viewBox would make them look small. Chromium measures the drawn area.
    The measure leaves out strokes, so the nested logo may overflow its box
    rather than lose the outer half of an outline.
    """
    from playwright.sync_api import sync_playwright

    boxes = {}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        for source in sources:
            page.set_content(f"<body>{source.read_text(encoding='utf-8')}</body>")
            x, y, width, height = page.evaluate(
                "() => { const b = document.querySelector('svg').getBBox();"
                " return [b.x, b.y, b.width, b.height]; }"
            )
            boxes[source] = f"{x:.3f} {y:.3f} {width:.3f} {height:.3f}"
        browser.close()
    return boxes


def embed_logo(svg_text: str, prefix: str, box: tuple[float, float, float], view_box: str = "") -> str:
    """
    Nests a logo SVG into the badge, fitted and centered in the square `box`.

    `view_box` overrides the logo's own viewBox, to fit its drawn area
    rather than its canvas. Ids and CSS classes get `prefix`, so that they cannot clash with the badge
    or with another logo on the same page.
    """
    match = re.search(r"<svg\b[^>]*>(.*)</svg>", svg_text, re.S)
    own_view_box = re.search(r'viewBox="([^"]+)"', svg_text)
    if not match or not own_view_box:
        sys.exit(f"Not an SVG with a viewBox: {prefix}")
    body = re.sub(r"<\?xml[^>]*\?>|<!--.*?-->", "", match.group(1), flags=re.S)
    # Editor metadata (Inkscape, Sodipodi) uses namespaces declared on the
    # logo's own root, which is dropped here; left in, it makes the badge
    # invalid XML, and GitHub shows its alt text instead of the image.
    body = re.sub(r"<sodipodi:namedview\b[^>]*?(/>|>.*?</sodipodi:namedview>)", "", body, flags=re.S)
    body = re.sub(r'\s(?:inkscape|sodipodi):[\w-]+="[^"]*"', "", body)
    # RDF license metadata (<metadata> with rdf:, cc:, dc: and links to
    # creativecommons.org) and the logo's own <title>: GitHub rejects an
    # image with them as an "invalid image source", and a button needs neither.
    body = re.sub(r"<metadata\b.*?</metadata>|<title\b.*?</title>", "", body, flags=re.S)
    body = re.sub(r'\bid="([^"]+)"', rf'id="{prefix}\1"', body)
    body = re.sub(r"url\(#([^)]+)\)", rf"url(#{prefix}\1)", body)
    body = re.sub(r'href="#([^"]+)"', rf'href="#{prefix}\1"', body)
    body = re.sub(r'class="([^"]+)"', lambda m: 'class="%s"' % " ".join(prefix + c for c in m.group(1).split()), body)
    body = re.sub(r"\.(st\d+)\b", rf".{prefix}\1", body)
    x, y, size = box
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{view_box or own_view_box.group(1)}" '
            f'preserveAspectRatio="xMidYMid meet" overflow="visible">{body.strip()}</svg>')


def embed_raster(png: bytes, box: tuple[float, float, float]) -> str:
    """Embeds a square PNG logo as a data URI, fitted into the square `box`."""
    x, y, size = box
    data = base64.b64encode(png).decode("ascii")
    return (f'<image x="{x}" y="{y}" width="{size}" height="{size}" '
            f'preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{data}"/>')


def logo_markup(badge: Badge, theme: Theme, icon_x: float, view_boxes: dict[Path, str]) -> str:
    """
    The logo of `badge`, centered in the ICON_SIZE square at `icon_x` and
    scaled by its optical factor and fitted by its drawn area; nested as vector when it is an SVG, else
    embedded as a PNG.
    """
    size = ICON_SIZE * badge.scale
    box = (icon_x + (ICON_SIZE - size) / 2, (HEIGHT - size) / 2, size)
    # The dark theme (no suffix) uses upstream's dark-background variant when there is one.
    source = ICONS / (badge.dark_logo if badge.dark_logo and not theme.suffix else badge.logo)
    if source.suffix.lower() == ".png":
        return embed_raster(source.read_bytes(), box)
    markup = embed_logo(source.read_text(encoding="utf-8"), f"{badge.slug}-", box, view_boxes.get(source, ""))
    if badge.mono:
        markup = markup.replace("<svg ", f'<svg fill="{theme.text}" ', 1)
    return markup


def text_width(badge: Badge, caption_font: Outliner, name_font: Outliner) -> float:
    """Width of the ink of the two text lines of `badge`."""
    return max(caption_font.ink_right(badge.caption, CAPTION["cap"]),
               name_font.ink_right(badge.name, NAME["cap"]))


def group_width(badge: Badge, caption_font: Outliner, name_font: Outliner) -> float:
    """Width of the logo, the gap and the text of `badge` together."""
    return ICON_SIZE + GAP + text_width(badge, caption_font, name_font)


def plate(theme: Theme, width: int) -> str:
    """The rounded plate, with its border inside the edge when the theme has one."""
    if not theme.border_width:
        return f'<rect width="{width}" height="{HEIGHT}" rx="{RADIUS}" fill="{theme.fill}"/>'
    half = theme.border_width / 2
    return (f'<rect x="{half}" y="{half}" width="{width - theme.border_width}" '
            f'height="{HEIGHT - theme.border_width}" rx="{RADIUS - half}" fill="{theme.fill}" '
            f'stroke="{theme.border}" stroke-width="{theme.border_width}"/>')


def badge_svg(badge: Badge, theme: Theme, width: int, caption_font: Outliner, name_font: Outliner,
              view_boxes: dict[Path, str]) -> str:
    """
    Builds the SVG of one badge, `width` wide. The logo always starts at
    SIDE_PAD, so logos and text line up in a column of badges; shorter text
    leaves more room on the right.
    """
    icon_x = SIDE_PAD
    text_x = icon_x + ICON_SIZE + GAP
    caption_path, _ = caption_font.path(badge.caption, text_x, CAPTION["baseline"], CAPTION["cap"])
    name_path, _ = name_font.path(badge.name, text_x, NAME["baseline"], NAME["cap"])
    label = f"{badge.caption.capitalize()} {badge.name}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{width}" height="{HEIGHT}" viewBox="0 0 {width} {HEIGHT}" role="img" aria-label="{label}">\n'
        f"  <title>{label}</title>\n"
        f"  {plate(theme, width)}\n"
        f"  {logo_markup(badge, theme, icon_x, view_boxes)}\n"
        f'  <path fill="{theme.text}" d="{caption_path}"/>\n'
        f'  <path fill="{theme.text}" d="{name_path}"/>\n'
        f"</svg>\n"
    )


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
    view_boxes = ink_view_boxes(sorted({ICONS / name for b in BADGES for name in (b.logo, b.dark_logo)
                                        if name.endswith(".svg")}))
    # Every badge is as wide as the widest needs to be, so a row of them lines up.
    width = round(max(group_width(b, caption_font, name_font) for b in BADGES) + 2 * SIDE_PAD)
    jobs = []
    for badge in BADGES:
        for theme in THEMES:
            svg = badge_svg(badge, theme, width, caption_font, name_font, view_boxes)
            out = OUT_DIR / f"{badge.slug}{theme.suffix}.svg"
            out.write_text(svg, encoding="utf-8")
            jobs.append((out, width))
            print(f"{out.relative_to(ROOT)}  {width}x{HEIGHT}")
    if not args.no_png:
        asyncio.run(render_pngs(jobs))


if __name__ == "__main__":
    main()

