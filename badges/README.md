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

The WinGet and Chocolatey logos are raster: upstream publishes no vector version, so their 256×256 PNG is embedded in the SVG and gets soft when the button is shown much larger than 192 px tall. The text in the SVG files is vector outlines, not a font, so the buttons look the same on GitHub and everywhere else. The font is [Google Sans](https://github.com/google/fonts/tree/main/ofl/googlesans) (SIL Open Font License), weight 500; it is only turned into outlines, not shipped.

## Sources

| File | From |
|---|---|
| [`sources/unigetui.svg`](sources/unigetui.svg) | [`media/assets/devolutions-unigetui-icon.svg`](https://github.com/Devolutions/UniGetUI/blob/dfa1ae93fa313de67725de3b2f458a5d87ee802a/media/assets/devolutions-unigetui-icon.svg), unchanged; [MIT](sources/LICENSE-UniGetUI.txt) |
| [`sources/scoop.svg`](sources/scoop.svg) | [`public/logo/scoop.svg`](https://github.com/ScoopInstaller/ScoopInstaller.github.io/blob/1db42c0c70bf64a6384aa21dd858d514511e863c/public/logo/scoop.svg), unchanged; [MIT](sources/LICENSE-Scoop.txt) |
| [`sources/winget.png`](sources/winget.png) | [`.github/images/WindowsPackageManager_Assets/ICO/PNG/_256.png`](https://github.com/microsoft/winget-cli/blob/05e9d6984607c27b283ba5972d361534d493e1ac/.github/images/WindowsPackageManager_Assets/ICO/PNG/_256.png) of microsoft/winget-cli, unchanged; the repository is [MIT](sources/LICENSE-WinGet.txt) |
| [`sources/chocolatey.png`](sources/chocolatey.png) | The Chocolatey logo at 256×256, as UniGetUI ships it in [`choco_color.png`](https://github.com/Devolutions/UniGetUI/blob/dfa1ae93fa313de67725de3b2f458a5d87ee802a/src/SharedAssets/Assets/Images/choco_color.png); Chocolatey's own copy, [`docs/logo/chocolateyicon.png`](https://github.com/chocolatey/choco/blob/2fa8bd4ff4e8af1420e3659f53a24a3019b2d0a0/docs/logo/chocolateyicon.png), is only 100×100. Governed by Chocolatey's [Logo Use Policy](sources/Chocolatey-LogoUsePolicy.md), not by a code license |

The logos are not covered by this repository's CC0: they stay under their owners' terms, and the names and logos belong to their owners. The MIT licenses above cover copyright only, not trademarks.

Chocolatey's policy allows its logo without a license only to refer to Chocolatey itself (nominative use): it must look less prominent than your own product's name and must not suggest endorsement. A button in a README under the project's own title fits that; using it as part of a product's own branding does not.

## Rebuilding

[`scripts/make_badges.py`](../scripts/make_badges.py) writes all the files above. The captions, names and colors are at the top of the script. It needs Python 3 with fontTools and Playwright (for the PNG renders), and the Google Sans variable font:

```powershell
scoop install python
python -m pip install fonttools playwright
python -m playwright install chromium
python scripts/make_badges.py --font "path\to\GoogleSans[GRAD,opsz,wght].ttf"
```

[Back to the main README](../README.md)
