# Cold Brew 1:5 — The 3-Minute Barista Formula

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/HifiKun/cold-brew-1-to-5/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/HifiKun/cold-brew-1-to-5/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entered in the [make.fun 3-Minute Barista Cold Brew bounty](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f).

A tiny Python program that writes one home cold brew concentrate recipe
(at most 180 characters) to `/output/entry.txt`:

> 100g coarse breadcrumb-ground coffee + 500g cold filtered water (1:5)
> in jar; stir 10s, steep 16h at 20C. Paper-strain, never squeeze
> grounds (bitterness). Dilute 1:2 in water/ice.

## Why these numbers

- **1:5 concentrate** (100g : 500g) extracts evenly in a home jar and
  dilutes cleanly; weaker brews taste thin after dilution.
- **Coarse, breadcrumb-sized grounds** keep bitter fines out of the cup.
- **16h at ~20C** is the sweet spot: shorter is sour, longer turns woody.
- **The pro secret:** paper-strain and never squeeze the grounds —
  pressing the cake forces bitter fines and oils through the filter.
- **Dilute 1:2** with water/ice for normal drinking strength (~1:15
  overall) that still tastes like coffee, not coffee-flavoured water.

## Run

```sh
python3 main.py   # writes /output/entry.txt (falls back to ./output/)
```

MIT licensed.
