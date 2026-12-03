# title

The animated title banners of the bucket's READMEs, with the scripts that render them. Each script is self-describing; see the docstring at its top.

These are copies of the bucket's [`misc/title/`](https://github.com/Gesugao-san/scoop-bucket/tree/main/misc/title) as of commit `58f8140` (3 December 2026); the bucket's README still loads its own copy.

The files avoid the word *banner* in their names on purpose: ad blockers hide images whose URL contains `/banner.gif` and the like (RU AdList does, even on GitHub), so the title would vanish for many readers.

| File | What |
|---|---|
| [`title.gif`](title.gif) | Black capsules tumbling down behind the title |
| [`title-plombir.gif`](title-plombir.gif) | The same capsules with Soviet plombir in waffle cups among them |
| [`title_pills.py`](title_pills.py) | Renders `title.gif` |
| [`title_plombir.py`](title_plombir.py) | Renders `title-plombir.gif`, reusing `title_pills.py` |

Both scripts need Python 3 with numpy and Pillow, and the [Inter](https://rsms.me/inter/) font (SIL Open Font License), which is only rendered into the pictures, not shipped. With [gifsicle](https://www.lcdf.org/gifsicle/) on the PATH the GIFs come out smaller, with no loss in quality:

```powershell
scoop install python gifsicle
python -m pip install numpy pillow
python title/title_pills.py
python title/title_plombir.py
```

The output is the same on every run: positions, turns and colors come from a fixed seed, and every body makes a whole number of passes and turns per 20-second loop, so the last frame joins the first.

[Back to the main README](../README.md)
