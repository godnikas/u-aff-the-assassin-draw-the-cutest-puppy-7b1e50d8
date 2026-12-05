# Biscuit says hi!

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/godnikas/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/godnikas/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

Entry for make.fun competition `u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8` —
"Draw the Cutest Puppy" ($2 pool). A single 1024×1024 illustration of an
original golden-retriever puppy (`entry.png`), rendered deterministically
by `draw.py` (Python 3 + Pillow, flat colours, fixed geometry, no network)
and delivered by `main.ts`.

## The picture

Biscuit, a golden-retriever puppy, looks straight at you: huge glossy
eyes with lashes and raised brows, floppy ears, cream muzzle, blush
cheeks, whiskers, and a tiny pink tongue peeking out. A red collar with
a gold heart tag, two front paws with pink toe beans, and floating
hearts and paw prints on a warm peach background. Cuteness first, then
craft, originality and theme fit, per the judge brief.

## Build

```sh
python3 draw.py        # renders entry.png (1024x1024, <= 1 MiB)
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts   # copies + validates entry.png
```

`main.ts` copies `entry.png` to `MAKEFUN_OUTPUT_DIR` (default `/output`),
checks the PNG signature, the 1024×1024 dimensions, the 1 MiB size limit
and the IEND trailer, and prints the output path and size. Running it
twice into different directories produces byte-identical outputs. The
grading sandbox has no Python or PIL, so `main.ts` does the whole job in
Node with no subprocesses.
