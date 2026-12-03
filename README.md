<h1 align="center"><img src="title/title.gif" alt="presskit"></h1>

Press kit of [gesu](https://github.com/Gesugao-san/scoop-bucket), a personal [Scoop](https://scoop.sh) bucket: title animations, "Get it on" buttons, package manager icons and the scripts that make them. Take anything you need to write about the bucket or to link to it.

## Buttons

| Dark | Light |
|---|---|
| [![Get it on UniGetUI](badges/get-it-on-unigetui.svg)](https://github.com/Gesugao-san/scoop-bucket#usage) | [![Get it on UniGetUI](badges/get-it-on-unigetui-light.svg)](https://github.com/Gesugao-san/scoop-bucket#usage) |
| [![Install with Scoop](badges/install-with-scoop.svg)](https://github.com/Gesugao-san/scoop-bucket#usage) | [![Install with Scoop](badges/install-with-scoop-light.svg)](https://github.com/Gesugao-san/scoop-bucket#usage) |
| ![Install with WinGet](badges/install-with-winget.svg) | ![Install with WinGet](badges/install-with-winget-light.svg) |
| ![Install with Chocolatey](badges/install-with-chocolatey.svg) | ![Install with Chocolatey](badges/install-with-chocolatey-light.svg) |

The bucket itself is on Scoop (and so in UniGetUI); the WinGet and Chocolatey buttons are for other projects that publish there, linked to their own package pages (`https://winstall.app/apps/<Id>` or `https://community.chocolatey.org/packages/<id>`, say).

The official Google Play, App Store and Microsoft Store badges are in [`badges/stores/`](badges/stores/README.md), unchanged, as their owners require.

Every button comes as SVG and as a PNG at twice the size. In a README, set the height to keep them small; 56 px sits well next to text:

```markdown
[<img src="https://raw.githubusercontent.com/Gesugao-san/presskit/main/badges/get-it-on-unigetui.svg" alt="Get it on UniGetUI" height="56">](https://github.com/Gesugao-san/scoop-bucket#usage)
[<img src="https://raw.githubusercontent.com/Gesugao-san/presskit/main/badges/install-with-scoop.svg" alt="Install with Scoop" height="56">](https://github.com/Gesugao-san/scoop-bucket#usage)
```

Details, sources and how to rebuild them: [`badges/`](badges/README.md).

## Icons

| UniGetUI | Scoop | WinGet | Chocolatey |
|:---:|:---:|:---:|:---:|
| <img src="icons/unigetui.svg" alt="UniGetUI" width="96"> | <img src="icons/scoop.svg" alt="Scoop" width="96"> | <img src="icons/winget.svg" alt="WinGet" width="96"> | <img src="icons/chocolatey.svg" alt="Chocolatey" width="96"> |

The package manager icons the buttons use, as SVG and as PNG at 64 to 512 px. UniGetUI and Scoop are upstream's own SVG files; WinGet and Chocolatey publish only raster icons, so these two are vector redraws. Sources and terms: [`icons/`](icons/README.md).

## Title animations

| File | What |
|---|---|
| [`title/title.gif`](title/title.gif) | Black capsules tumbling down behind the title; the bucket's main README shows it |
| [`title/title-plombir.gif`](title/title-plombir.gif) | The same capsules with Soviet plombir in waffle cups among them |

Scripts and how to rebuild them: [`title/`](title/README.md). For now these are copies; the originals still live in the bucket's [`misc/title/`](https://github.com/Gesugao-san/scoop-bucket/tree/main/misc/title).

## License

Everything made for the bucket (the title animations, the scripts, the layout of the buttons) is dedicated to the public domain under [CC0 1.0](LICENSE).

Not covered by CC0: the package manager icons, including the redraws, and the logos inside the buttons. They stay under their owners' terms and the names and logos belong to their owners; where each comes from is in [`icons/`](icons/README.md). The buttons only say where something can be installed from; this press kit is not affiliated with or endorsed by UniGetUI, Devolutions, Scoop, Microsoft or Chocolatey Software.
