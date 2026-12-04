# icons

Icons of the package managers and code hosts the bucket and its buttons refer to.

| Icon | File | What |
|:---:|---|---|
| <img src="unigetui.svg" alt="" width="48"> | [`unigetui.svg`](unigetui.svg) | UniGetUI, upstream's own SVG, unchanged |
| <img src="scoop.svg" alt="" width="48"> | [`scoop.svg`](scoop.svg) | Scoop, upstream's own SVG, unchanged |
| <img src="winget.svg" alt="" width="48"> | [`winget.svg`](winget.svg) | WinGet, vector redraw of the raster icon |
| <img src="chocolatey.svg" alt="" width="48"> | [`chocolatey.svg`](chocolatey.svg) | Chocolatey, vector redraw of the raster logo |
| <img src="obtainium.svg" alt="" width="48"> | [`obtainium.svg`](obtainium.svg) | Obtainium, upstream's own SVG, unchanged |
| <img src="obtainx.svg" alt="" width="48"> | [`obtainx.svg`](obtainx.svg) | ObtainX, upstream's own SVG, unchanged (an Android adaptive icon, so most of its canvas is empty) |
| <img src="gitlab.svg" alt="" width="48"> | [`gitlab.svg`](gitlab.svg) | GitLab, upstream's own SVG, unchanged |
| <img src="github.svg" alt="" width="48"> | [`github.svg`](github.svg) | GitHub mark, upstream's own SVG, unchanged (one color, no fill of its own) |
| <img src="codeberg.svg" alt="" width="48"> | [`codeberg.svg`](codeberg.svg), [`codeberg-white.svg`](codeberg-white.svg) | Codeberg, upstream's own SVG files, unchanged: the blue icon and the white one for dark backgrounds |
| <img src="gitgud.svg" alt="" width="48"> | [`gitgud.svg`](gitgud.svg) | GitGud, upstream's favicon with its "$" outlined, see below |

[`png/`](png/) has each of them at 64, 128, 256 and 512 px, on a transparent background.

WinGet and Chocolatey publish no vector icon, only PNG files (256×256 and 100×100 at most), which go soft when scaled up. The redraws follow the originals shape by shape and color by color, drawn by hand over the PNG originals kept in [`sources/`](sources/); they are not traced automatically and differ in small details, such as the curves of the "C:" on the Chocolatey bar.

## Sources and terms

| File | From |
|---|---|
| [`unigetui.svg`](unigetui.svg) | [`media/assets/devolutions-unigetui-icon.svg`](https://github.com/Devolutions/UniGetUI/blob/dfa1ae93fa313de67725de3b2f458a5d87ee802a/media/assets/devolutions-unigetui-icon.svg) of Devolutions/UniGetUI; the repository is [MIT](sources/LICENSE-UniGetUI.txt) |
| [`scoop.svg`](scoop.svg) | [`public/logo/scoop.svg`](https://github.com/ScoopInstaller/ScoopInstaller.github.io/blob/1db42c0c70bf64a6384aa21dd858d514511e863c/public/logo/scoop.svg) of ScoopInstaller/ScoopInstaller.github.io; the repository is [MIT](sources/LICENSE-Scoop.txt) |
| [`obtainium.svg`](obtainium.svg) | [`assets/graphics/icon.svg`](https://github.com/ImranR98/Obtainium/blob/c570dcc/assets/graphics/icon.svg) of ImranR98/Obtainium; the repository is [GPL-3.0](sources/LICENSE-Obtainium.txt) |
| [`obtainx.svg`](obtainx.svg) | [`assets/graphics/icon.svg`](https://github.com/bikram-agarwal/ObtainX/blob/c40c949/assets/graphics/icon.svg) of bikram-agarwal/ObtainX; the repository is [GPL-3.0](sources/LICENSE-ObtainX.txt) |
| [`gitlab.svg`](gitlab.svg) | [`app/assets/images/logo.svg`](https://github.com/gitlabhq/gitlabhq/blob/d7b9a61/app/assets/images/logo.svg) of gitlabhq/gitlabhq, GitLab's mirror on GitHub; [MIT](sources/LICENSE-GitLab.txt) |
| [`github.svg`](github.svg) | [`icons/mark-github-24.svg`](https://github.com/primer/octicons/blob/3373ca6/icons/mark-github-24.svg) of primer/octicons; [MIT](sources/LICENSE-GitHub-octicons.txt). GitHub's [logo guidelines](https://github.com/logos) apply to the mark |
| [`codeberg.svg`](codeberg.svg), [`codeberg-white.svg`](codeberg-white.svg) | `logo/icon/svg/codeberg-logo_icon_{blue,white}.svg` of [Codeberg/Design](https://codeberg.org/Codeberg/Design/src/commit/ac514aa/logo/icon/svg), kept as `sources/codeberg*-upstream.svg`; the copies here drop the Inkscape and RDF metadata, which GitHub refuses to show as an image. [CC0](sources/LICENSE-Codeberg-Design.txt) |
| [`gitgud.svg`](gitgud.svg) | [`favicon.svg`](https://about.gitgud.io/favicon.svg?v=2026-12-01) of about.gitgud.io, kept as [`sources/gitgud-favicon.svg`](sources/gitgud-favicon.svg). The original sets the "$" in whatever `monospace` font the viewer has; here it is outlined in DejaVu Sans Mono Bold at the same place and size, so it looks the same everywhere. The rest is unchanged. No license is stated |
| [`sources/winget.png`](sources/winget.png) | [`.github/images/WindowsPackageManager_Assets/ICO/PNG/_256.png`](https://github.com/microsoft/winget-cli/blob/05e9d6984607c27b283ba5972d361534d493e1ac/.github/images/WindowsPackageManager_Assets/ICO/PNG/_256.png) of microsoft/winget-cli; the repository is [MIT](sources/LICENSE-WinGet.txt) |
| [`sources/chocolatey.png`](sources/chocolatey.png) | The Chocolatey logo at 256×256, as UniGetUI ships it in [`choco_color.png`](https://github.com/Devolutions/UniGetUI/blob/dfa1ae93fa313de67725de3b2f458a5d87ee802a/src/SharedAssets/Assets/Images/choco_color.png); Chocolatey's own copy, [`docs/logo/chocolateyicon.png`](https://github.com/chocolatey/choco/blob/2fa8bd4ff4e8af1420e3659f53a24a3019b2d0a0/docs/logo/chocolateyicon.png), is only 100×100. Governed by Chocolatey's [Logo Use Policy](sources/Chocolatey-LogoUsePolicy.md), not by a code license |

None of these icons, redraws included, is covered by this repository's CC0: a redraw is still the owner's logo. They stay under their owners' terms, and the names and logos belong to their owners. The MIT licenses above cover copyright only, not trademarks.

Chocolatey's policy allows its logo without a license only to refer to Chocolatey itself (nominative use): it must look less prominent than your own product's name and must not suggest endorsement. A button in a README under the project's own title fits that; using it as part of a product's own branding does not.

## Rebuilding

The SVG files are edited by hand. [`scripts/make_icons.py`](../scripts/make_icons.py) renders `png/` from them (Python 3 with Playwright and Chromium), and [`scripts/make_badges.py`](../scripts/make_badges.py) puts them into the buttons.

[Back to the main README](../README.md)
