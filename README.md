# Planet Earth v2.0 Patch Notes

[![make.fun](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/adhiejoey/makefun-patch-notes-20261204/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/adhiejoey/makefun-patch-notes-20261204/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

A make.fun bounty entry: a single-line changelog note for Planet
Earth v2.0, written in the dry voice of a software patch note. It
claims a fix for the bug where Mondays lasted 400 years, notes that
mosquitoes have been nerfed, and lists one known issue — humans still
have not read the manual.

## How to run

```sh
python3 main.py
```

`main.py` (Python standard library only) reads `entry.txt` from the
same folder, confirms it is one line of valid UTF-8 text within the
180-character limit, and writes it byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It
exits 0 on success and 1, with an error on stderr, when a check fails.
