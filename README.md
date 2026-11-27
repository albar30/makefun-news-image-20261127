# The World in One Day — 27 November 2026

A one-page newspaper front page summing up 27 November 2026's world news
in a single image. Built for the make.fun competition
**"Sum up 27 November's world news in one image"**
(news-image-20261127, $100, deadline 29 November 2026 07:00 WIB).

## The image

`entry.png` (1024×1024 px) is a front page titled **"THE WORLD IN ONE DAY"**,
dated **Friday 27 November 2026**:

- **Masthead** — navy banner with the title and date.
- **Headline strip** — the 3 biggest stories of the day:
  1. Kuwait drone attack kills 2 as Gulf tensions flare
     (Italy blames Iran; Tehran denies it).
  2. EU summit fails: no budget deal, no €45bn Ukraine loan.
  3. Thanksgiving storm blacks out 800,000+ on the US East Coast.
- **World map strip** — 6 colour-coded continents
  (Asia red, Europe blue, Africa orange, North America teal,
  South America green, Oceania purple) with numbered dots marking
  where the 3 headline stories happened.
- **35 numbered stories in 6 continent blocks** — Asia 10, Europe 7,
  Africa 6, North America 6, South America 3, Oceania 3.
- **Footer** — "35 STORIES · 6 CONTINENTS · ONE PAGE".

## How it was made

The image was drawn with a deterministic Python + Pillow script
(fixed strings and geometry — no clock, no randomness, no network).
The generator script is not part of the entry; the entry is the
pre-rendered `entry.png` next to `main.py`.

## Verification

- Size: **152,081 bytes** (limit 1 MiB), **1024×1024 px** (limit 1024×1024).
- SHA-256: `79cdd99c22cc794ea253d09b194c1980e7b72435207507369cee2f5af98c5ddf`
- The drawing script was run twice; both runs produced byte-identical
  output (same SHA-256).
- Visual check: masthead and date, all 3 headlines inside their boxes,
  6 labelled continents with 3 numbered dots, all 35 stories numbered
  1–35 and readable with no overflow.

## Running it locally

```sh
python3 main.py
# writes entry.png to /output/entry.png,
# or to $MAKEFUN_OUTPUT_DIR/entry.png when that variable is set.
```

`main.py` uses only the Python standard library: it copies the
`entry.png` sitting next to it into the output directory.
