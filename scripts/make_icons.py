#!/usr/bin/env python3
"""
Renders every icons/*.svg to PNG at the usual icon sizes.

Each icon gets icons/png/<name>-<size>.png at 64, 128, 256 and 512 px, on a
transparent background, for places that do not take SVG.

Needs Python 3 with Playwright and its Chromium.

Usage:
  python scripts/make_icons.py
"""
import asyncio
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "icons"
OUT_DIR = ICONS / "png"
SIZES = (64, 128, 256, 512)


async def render(svgs: list[Path]) -> None:
    """Writes the PNG renders of `svgs` into OUT_DIR."""
    from playwright.async_api import async_playwright

    OUT_DIR.mkdir(exist_ok=True)
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        page = await browser.new_page()
        for svg in svgs:
            markup = svg.read_text(encoding="utf-8")
            for size in SIZES:
                await page.set_viewport_size({"width": size, "height": size})
                await page.set_content(
                    f'<body style="margin:0"><div style="width:{size}px;height:{size}px">{markup}</div></body>'
                )
                await page.evaluate(
                    "s => { const e = document.querySelector('svg');"
                    " e.setAttribute('width', s); e.setAttribute('height', s); }",
                    size,
                )
                out = OUT_DIR / f"{svg.stem}-{size}.png"
                await page.locator("svg").first.screenshot(path=str(out), omit_background=True)
                print(out.relative_to(ROOT).as_posix())
        await browser.close()


def main() -> None:
    svgs = sorted(ICONS.glob("*.svg"))
    if not svgs:
        raise SystemExit(f"No SVG icons in {ICONS}")
    asyncio.run(render(svgs))


if __name__ == "__main__":
    main()

