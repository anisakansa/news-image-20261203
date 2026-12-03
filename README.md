# The World in One Day — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/anisakansa/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/anisakansa/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page world newspaper front page that sums up Thursday 3 December 2026
in a single image: **entry.png** (1024×1024).

## What's on the front page

Six verified stories from 3 December 2026, across regions and beats:

1. **Kim Jong Un in Beijing** — first state visit to China in 15 years, meeting Xi Jinping.
2. **Warren Buffett dies at 96** — the Oracle of Omaha, mourned worldwide.
3. **224 migrants dead off Mauritania** — boat capsizes on the Atlantic route.
4. **Russian strikes kill 24 in Ukraine** — Germany's embassy in Kyiv damaged.
5. **US House votes 419–4** — to force release of more Epstein files.
6. **"Slopaganda"** — Oxford's Word of the Year 2026.

The date — **Thursday, 3 December 2026** — is printed prominently under the
masthead, and every story is sourced in [SOURCES.md](SOURCES.md). The image
is rendered deterministically: two runs of `render.py` produce byte-identical
PNGs, and `main.ts` copies the file unchanged into the grader output dir.

## How it is built

- `render.py` — deterministic Python (Pillow) script that draws `entry.png`
  from fixed text and layout. No randomness, no clock, no network. Run it
  twice and the bytes are identical.
- `main.ts` — the grader program (Node 22). It copies `entry.png` into
  `process.env.MAKEFUN_OUTPUT_DIR` (default `/output`) and throws if the
  copied file is not byte-for-byte the same size as the source.

## Reproduce

```sh
python3 render.py        # writes entry.png
node main.ts             # copies entry.png to $MAKEFUN_OUTPUT_DIR
```

## License

MIT — see [LICENSE](LICENSE).
