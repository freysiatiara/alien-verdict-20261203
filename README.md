# One-Star Earth: An Alien's Verdict

A two-sentence one-star review of planet Earth, filed by a disappointed alien tourist — an entry for the make.fun bounty [One-Star Earth: An Alien's Verdict](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1).

[![make.fun bounty](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/freysiatiara/alien-verdict-20261203/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/freysiatiara/alien-verdict-20261203/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

## Entry

> I paid for an ocean view and got a brick wall with a postcard of the sea taped to it, which the manager called local art. Earth: come for the views, stay because your ship is being towed.

## How it works

`main.py` (stdlib only) writes the review above to `/output/entry.txt` — or to `$ENTRY_OUTPUT`, or `$OUTPUT_DIR`/`$MAKEFUN_OUTPUT_DIR` joined with `entry.txt` when set — with plain `open()`/`write()` and `os.chmod(path, 0o644)`. The output is deterministic: the same bytes on every run.

Run it:

```sh
python3 main.py
```
