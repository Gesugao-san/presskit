# badges

"Get it on" buttons in the style of the app store badges: a rounded plate, the logo of the package manager on the left, a small caption on top and its name below.

| File | Size | What |
|---|---|---|
| [`get-it-on-unigetui.svg`](get-it-on-unigetui.svg) | 575×192 | Black button with the UniGetUI logo |
| [`get-it-on-unigetui-light.svg`](get-it-on-unigetui-light.svg) | 575×192 | White variant, for dark pages |
| [`install-with-scoop.svg`](install-with-scoop.svg) | 513×192 | Black button with the Scoop logo |
| [`install-with-scoop-light.svg`](install-with-scoop-light.svg) | 513×192 | White variant, for dark pages |
| [`install-with-winget.svg`](install-with-winget.svg) | 524×192 | Black button with the WinGet logo |
| [`install-with-winget-light.svg`](install-with-winget-light.svg) | 524×192 | White variant, for dark pages |
| [`install-with-chocolatey.svg`](install-with-chocolatey.svg) | 674×192 | Black button with the Chocolatey logo |
| [`install-with-chocolatey-light.svg`](install-with-chocolatey-light.svg) | 674×192 | White variant, for dark pages |

Each SVG has a PNG of the same name at twice the size, for places that do not take SVG.

The logos are the vector icons from [`icons/`](../icons/README.md), where their sources and terms are listed. The text in the SVG files is vector outlines, not a font, so the buttons look the same on GitHub and everywhere else. The font is [Google Sans](https://github.com/google/fonts/tree/main/ofl/googlesans) (SIL Open Font License), weight 500; it is only turned into outlines, not shipped.

## Rebuilding

[`scripts/make_badges.py`](../scripts/make_badges.py) writes all the files above. The captions, names and colors are at the top of the script. It needs Python 3 with fontTools and Playwright (for the PNG renders), and the Google Sans variable font:

```powershell
scoop install python
python -m pip install fonttools playwright
python -m playwright install chromium
python scripts/make_badges.py --font "path\to\GoogleSans[GRAD,opsz,wght].ttf"
```

[Back to the main README](../README.md)
