# To do

## Store badges still missing

Sources to go through for more stores: [List of Android app stores](https://en.wikipedia.org/wiki/List_of_Android_app_stores) on Wikipedia.

For each store: take its official badge, unchanged, into [`badges/stores/`](badges/stores/README.md) when it publishes one; otherwise make a button in our style from its official logo in [`icons/`](icons/README.md), as for ObtainX and GitLab.

| Store | Status |
|---|---|
| Huawei AppGallery | Official "Explore it on AppGallery" badge, but only from AppGallery Connect (Distribute > AppGallery Download > Badge links) with a developer account; no public download |
| Samsung Galaxy Store | Official "Available on Galaxy Store" badge (black or white, PNG or EPS, 30+ languages), but only from Seller Portal (Promotion > Badges) with a seller account; for promoting apps in Galaxy Store only |
| Xiaomi GetApps | No public badge found |
| Honor, Oppo, Vivo, Aptoide, TapTap, Zapstore | Not looked into yet |
| AUR | Other platform, maybe |

Done: Google Play, App Store, Microsoft Store, Amazon Appstore, Snap Store, F-Droid, IzzyOnDroid, Accrescent, Flathub, Obtainium, Codeberg, GitHub (community badge) in [`badges/stores/`](badges/stores/README.md); ObtainX, GitLab and GitGud as our own buttons.

## Clickable UniGetUI links (idea)

GitHub drops links with schemes other than http(s), so the bucket's `unigetui://package?manager=scoop&source=gesu&id=<Package>` links are shown as text to copy. A small GitHub Pages site can make them clickable: one static page per package, such as `https://gesugao-san.github.io/scoop-bucket/open/NBT-Studio/`, which sends the browser on to the `unigetui://` link and, if nothing opens, says what to install and how to add the bucket, with the link to copy.

Done before like this:
- [couleurm/ddl](https://github.com/couleurm/ddl) ([site](http://couleurm.github.io/ddl)): a script generates one page per Scoop package; the page fetches the manifest's current download link, redirects to it, waits 1000 ms, then goes back or closes the tab. Its author shared it in [ScoopInstaller/scoopinstaller.github.io#74](https://github.com/ScoopInstaller/scoopinstaller.github.io/discussions/74), where a maintainer found a redirect page that never completed; the fixed wait was the weak spot.

To decide and check first:
- Static pages generated from `bucket/*.json` (by CI on each new manifest) rather than one `open.html?id=…`, which would be an open redirect. A `<meta http-equiv="refresh">` is enough; no fixed timeouts.
- Where to host: the bucket's `docs/` (publishes the docs as a site too), a `gh-pages` branch, or this repository.
- Which UniGetUI release first understands `unigetui://package` links: try `unigetui://package?manager=scoop&source=gesu&id=NBT-Studio` with Win+R before building anything.
- The link finds the package only once the bucket is added in UniGetUI; the fallback text has to say so.
- Ready-made redirector to look at: [intradeus/http-protocol-redirector](https://github.com/intradeus/http-protocol-redirector).
- Bonus: a clickable "Manage with UniGetUI" button on each package page, maybe also a direct download link like ddl.

[Back to the main README](README.md)
