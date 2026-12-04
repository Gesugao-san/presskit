# badges

"Get it on" buttons in the style of the app store badges: a rounded plate, the logo of the package manager on the left, a small caption on top and its name below. All of them are the same size, and each logo starts at the same place, so a row or a column of them lines up; "Get it on" suits a link to releases, "Clone it from" a link to the source. The GitHub mark has no color of its own, so it takes the color of the text; Codeberg's dark button uses Codeberg's own white logo. Each logo is fitted by what it actually draws, not by its canvas (many icons keep empty margins), and then scaled by eye so that they look equally big.

| File | Size | What |
|---|---|---|
| [`manage-with-unigetui.svg`](manage-with-unigetui.svg) | 665×192 | Black "Manage with UniGetUI" button |
| [`manage-with-unigetui-light.svg`](manage-with-unigetui-light.svg) | 665×192 | White variant with a black border |
| [`install-with-scoop.svg`](install-with-scoop.svg) | 665×192 | Black button with the Scoop logo |
| [`install-with-scoop-light.svg`](install-with-scoop-light.svg) | 665×192 | White variant with a black border |
| [`install-with-winget.svg`](install-with-winget.svg) | 665×192 | Black button with the WinGet logo |
| [`install-with-winget-light.svg`](install-with-winget-light.svg) | 665×192 | White variant with a black border |
| [`install-with-chocolatey.svg`](install-with-chocolatey.svg) | 665×192 | Black button with the Chocolatey logo |
| [`install-with-chocolatey-light.svg`](install-with-chocolatey-light.svg) | 665×192 | White variant with a black border |
| [`get-it-on-obtainx.svg`](get-it-on-obtainx.svg) | 665×192 | Black button with the ObtainX logo |
| [`get-it-on-obtainx-light.svg`](get-it-on-obtainx-light.svg) | 665×192 | White variant with a black border |
| [`add-to-obtainium.svg`](add-to-obtainium.svg) | 665×192 | Black "Add to Obtainium" button, for following an app's updates there |
| [`add-to-obtainium-light.svg`](add-to-obtainium-light.svg) | 665×192 | White variant with a black border |
| [`add-to-obtainx.svg`](add-to-obtainx.svg) | 665×192 | Black "Add to ObtainX" button, same |
| [`add-to-obtainx-light.svg`](add-to-obtainx-light.svg) | 665×192 | White variant with a black border |
| [`get-it-on-gitlab.svg`](get-it-on-gitlab.svg) | 665×192 | Black button with the GitLab logo |
| [`get-it-on-gitlab-light.svg`](get-it-on-gitlab-light.svg) | 665×192 | White variant with a black border |
| [`get-it-on-gitgud.svg`](get-it-on-gitgud.svg) | 665×192 | Black button with the GitGud logo |
| [`get-it-on-gitgud-light.svg`](get-it-on-gitgud-light.svg) | 665×192 | White variant with a black border |
| [`clone-it-from-github.svg`](clone-it-from-github.svg) | 665×192 | Black "Clone it from GitHub" button, for a link to the source repository |
| [`clone-it-from-github-light.svg`](clone-it-from-github-light.svg) | 665×192 | White variant with a black border |
| [`clone-it-from-gitlab.svg`](clone-it-from-gitlab.svg) | 665×192 | Black "Clone it from GitLab" button, for a link to the source repository |
| [`clone-it-from-gitlab-light.svg`](clone-it-from-gitlab-light.svg) | 665×192 | White variant with a black border |
| [`clone-it-from-codeberg.svg`](clone-it-from-codeberg.svg) | 665×192 | Black "Clone it from Codeberg" button, for a link to the source repository |
| [`clone-it-from-codeberg-light.svg`](clone-it-from-codeberg-light.svg) | 665×192 | White variant with a black border |
| [`clone-it-from-gitgud.svg`](clone-it-from-gitgud.svg) | 665×192 | Black "Clone it from GitGud" button, for a link to the source repository |
| [`clone-it-from-gitgud-light.svg`](clone-it-from-gitgud-light.svg) | 665×192 | White variant with a black border |

Each SVG has a PNG of the same name at twice the size (1330×384), for places that do not take SVG.

Badges that stores and code hosts publish themselves (Google Play, App Store, Microsoft Store, Amazon Appstore, Snap Store, F-Droid, IzzyOnDroid, Accrescent, Flathub, Obtainium, Codeberg, and a community one for GitHub) are in [`stores/`](stores/README.md), unchanged.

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
