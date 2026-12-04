<h1 align="center"><img src="title/title.gif" alt="presskit"></h1>

Press kit of [gesu](https://github.com/Gesugao-san/scoop-bucket), a personal [Scoop](https://scoop.sh) bucket: title animations, "Get it on" buttons, package manager icons and the scripts that make them. Take anything you need to write about the bucket or to link to it.

## Buttons

| Dark | Light |
|---|---|
| [![Manage with UniGetUI](badges/manage-with-unigetui.svg)](https://github.com/Gesugao-san/scoop-bucket#usage) | [![Manage with UniGetUI](badges/manage-with-unigetui-light.svg)](https://github.com/Gesugao-san/scoop-bucket#usage) |
| [![Install with Scoop](badges/install-with-scoop.svg)](https://github.com/Gesugao-san/scoop-bucket#usage) | [![Install with Scoop](badges/install-with-scoop-light.svg)](https://github.com/Gesugao-san/scoop-bucket#usage) |
| ![Install with WinGet](badges/install-with-winget.svg) | ![Install with WinGet](badges/install-with-winget-light.svg) |
| ![Install with Chocolatey](badges/install-with-chocolatey.svg) | ![Install with Chocolatey](badges/install-with-chocolatey-light.svg) |
| ![Add to Obtainium](badges/add-to-obtainium.svg) | ![Add to Obtainium](badges/add-to-obtainium-light.svg) |
| ![Add to ObtainX](badges/add-to-obtainx.svg) | ![Add to ObtainX](badges/add-to-obtainx-light.svg) |
| ![Get it on GitLab](badges/get-it-on-gitlab.svg) | ![Get it on GitLab](badges/get-it-on-gitlab-light.svg) |
| ![Get it on GitGud](badges/get-it-on-gitgud.svg) | ![Get it on GitGud](badges/get-it-on-gitgud-light.svg) |
| ![Clone it from GitHub](badges/clone-it-from-github.svg) | ![Clone it from GitHub](badges/clone-it-from-github-light.svg) |
| ![Clone it from GitLab](badges/clone-it-from-gitlab.svg) | ![Clone it from GitLab](badges/clone-it-from-gitlab-light.svg) |
| ![Clone it from Codeberg](badges/clone-it-from-codeberg.svg) | ![Clone it from Codeberg](badges/clone-it-from-codeberg-light.svg) |
| ![Clone it from GitGud](badges/clone-it-from-gitgud.svg) | ![Clone it from GitGud](badges/clone-it-from-gitgud-light.svg) |

The bucket itself is on Scoop (and so in UniGetUI); the other buttons are for other projects that publish there, linked to their own package pages (`https://winstall.app/apps/<Id>` or `https://community.chocolatey.org/packages/<id>`, say).

Badges that stores and code hosts publish themselves (Google Play, App Store, Microsoft Store, Amazon Appstore, Snap Store, F-Droid, IzzyOnDroid, Accrescent, Flathub, Obtainium, Codeberg, and a community one for GitHub) are in [`badges/stores/`](badges/stores/README.md), unchanged. Stores still to add: [`todo.md`](todo.md).

Every button comes as SVG and as a PNG at twice the size. In a README, set the height to keep them small; 56 px sits well next to text:

```markdown
[<img src="https://raw.githubusercontent.com/Gesugao-san/presskit/main/badges/manage-with-unigetui.svg" alt="Manage with UniGetUI" height="56">](https://github.com/Gesugao-san/scoop-bucket#usage)
[<img src="https://raw.githubusercontent.com/Gesugao-san/presskit/main/badges/install-with-scoop.svg" alt="Install with Scoop" height="56">](https://github.com/Gesugao-san/scoop-bucket#usage)
```

Details, sources and how to rebuild them: [`badges/`](badges/README.md).

## Icons

| UniGetUI | Scoop | WinGet | Chocolatey | Obtainium | ObtainX | GitLab | GitGud |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| <img src="icons/unigetui.svg" alt="UniGetUI" width="96"> | <img src="icons/scoop.svg" alt="Scoop" width="96"> | <img src="icons/winget.svg" alt="WinGet" width="96"> | <img src="icons/chocolatey.svg" alt="Chocolatey" width="96"> | <img src="icons/obtainium.svg" alt="Obtainium" width="96"> | <img src="icons/obtainx.svg" alt="ObtainX" width="96"> | <img src="icons/gitlab.svg" alt="GitLab" width="96"> | <img src="icons/gitgud.svg" alt="GitGud" width="96"> |

The icons the buttons use, as SVG and as PNG at 64 to 512 px. UniGetUI, Scoop, Obtainium, ObtainX, GitLab and GitGud are upstream's own SVG files (GitGud's with its "$" outlined); WinGet and Chocolatey publish only raster icons, so these two are vector redraws. Sources and terms: [`icons/`](icons/README.md).

## Title animations

| File | What |
|---|---|
| [`title/title.gif`](title/title.gif) | Black capsules tumbling down behind the title; the bucket's main README shows it |
| [`title/title-plombir.gif`](title/title-plombir.gif) | The same capsules with Soviet plombir in waffle cups among them |

Scripts and how to rebuild them: [`title/`](title/README.md). For now these are copies; the originals still live in the bucket's [`misc/title/`](https://github.com/Gesugao-san/scoop-bucket/tree/main/misc/title).

## License

Everything made for the bucket (the title animations, the scripts, the layout of the buttons) is dedicated to the public domain under [CC0 1.0](LICENSE).

Not covered by CC0: the icons, including the redraws, the logos inside the buttons, and the store badges in [`badges/stores/`](badges/stores/README.md). They stay under their owners' terms and the names and logos belong to their owners; where each comes from is in [`icons/`](icons/README.md). The buttons only say where something can be installed from; this press kit is not affiliated with or endorsed by any of their owners.
