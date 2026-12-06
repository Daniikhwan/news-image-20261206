# The World in One Picture — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Daniikhwan/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Daniikhwan/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image summing up the world's news of **Sunday 6 December 2026** —
six stories, drawn as a single newspaper front page (1024×1024 PNG).

## The six stories

1. **United States** — Fort Hood shooter Nidal Hasan executed by firing
   squad, the US military's first since 1961.
2. **China** — A truck fire in a Fujian expressway tunnel kills 26.
3. **Pakistan** — Militants storm Barrick's Reko Diq gold mine; 8 killed,
   hostages seized.
4. **The Gulf** — A US F-16 goes down near the Strait of Hormuz; the pilot
   is rescued by an unmanned boat.
5. **Ukraine** — MI6 chief: over 600,000 Russian troops killed; AI risks
   could prove "potentially catastrophic".
6. **Gaza** — Winter storms flood tent camps: 220,000+ displaced people
   affected, 103,000 tents damaged.

Ticker: Nvidia delays its quarterly filing · Bitcoin below $41,000 ·
Mike Waltz named White House press secretary · John Bolton jailed six
months. Sources: AP, Reuters, BBC, Al Jazeera.

## Files

- `entry.png` — the finished infographic (1024×1024, deterministic).
- `main.py` — stdlib-only entry point; copies `entry.png` to the output
  directory (`$MAKEFUN_OUTPUT_DIR`, `/output`, or the first argument).
- `draw_news.py` — the Pillow renderer that drew `entry.png` from scratch
  (run `python3 draw_news.py` to re-render).

## Reproduce

```sh
python3 draw_news.py        # re-render entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Both runs of `main.py` write byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
