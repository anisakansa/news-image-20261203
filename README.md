[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/anisakansa/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/anisakansa/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — Thursday 3 December 2026

A one-page newspaper front page summing up the world's news of
**Thursday 3 December 2026**: 19 stories from 6 regions, every one of
them happened or first reported that Thursday. Entry for the
[make.fun bounty](https://make.fun/bounty/news-image-20261203)
"Sum up 3 December's world news in one image".

![The World in One Day — Thursday 3 December 2026](entry.png)

## The day

- **Lead:** Nvidia chief Jensen Huang testifies to the US Senate Banking
  Committee (10:00 ET) on how US AI chips reached China.
- **Markets:** Japan's finance minister Katayama calls US Treasury chief
  Bessent (23:00 JST) on the weak yen, near 161 to the dollar.
- **Culture:** Pantone's 2027 Colour of the Year, Aqua Splash 14-4812,
  opens its one-day Miami show at the Rubell Museum.
- Plus NATO ministers in Brussels, India's central bank meeting, day
  three of the short-course swimming worlds in Beijing, Reuters NEXT in
  New York, and 12 briefs reported on the day — with a DATE CHECK box
  naming the big stories left out on purpose because they happened
  earlier (Buffett and Caine, both 1 Dec; the Kim–Xi summit, 1 Dec; the
  Epstein files bill, 2 Dec; Hormuz tanker mines, 1–2 Dec).

Every story and date was verified against wire reporting on 3 December
2026; see [SOURCES.md](SOURCES.md) for the story list and sources.

## How it works

`entry.png` (1024×1024, under 1 MiB) is drawn offline by `render.py`
(Python + Pillow, system fonts only). `main.ts` (Node 22, standard
library only) copies it to `MAKEFUN_OUTPUT_DIR` — deterministic, no
network, no wall-clock, no randomness — and checks the copy is whole.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
