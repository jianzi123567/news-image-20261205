# News Image — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jianzi123567/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jianzi123567/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

## The bounty

This entry answers make.fun's `news-image-20261205` challenge: boil one
day of world news — Saturday 5 December 2026 — down to a single picture.
The prize pool is $100, divided among the fifty best entries, so the
task is less about covering everything and more about picking the four
stories that mattered most and making them readable at a glance.
Entries had to be in by 08:00 CST on 7 December 2026, which left a
single day to gather the news, lay out the page, and check every
headline against its source before publishing.

## What the picture shows

The image is laid out like the front page of a newspaper, headed
WORLD NEWS and dated Saturday 5 December 2026. Four stories share the
page, each in its own panel with a headline and a short summary, and
each panel names the outlet it came from:

- **Russian missiles hitting Kyiv** — the overnight strike on
  Ukraine's capital, reported by Reuters.
- **A fatal fire at Russia's Sarov nuclear research centre** — the
  blaze at the closed nuclear-weapons research city, reported by
  Reuters.
- **Militants seizing hostages at the Reko Diq mine project in
  Pakistan** — the attack on the copper-and-gold mine site in
  Balochistan, reported by Reuters.
- **India's central bank raising its repo rate to 6%** — the Reserve
  Bank of India's rate decision, reported by Jagran Josh.

Together the four panels give a reader the shape of the day: a war
escalating, a deadly accident inside Russia's nuclear complex, a
security crisis at a major mining project, and a big-economy central
bank tightening policy.

## How to run it

The picture itself is bundled as `entry.png` (1024 × 1024, about
110 KB). The publisher script checks that file before doing anything:
it confirms the PNG signature, reads the IHDR chunk to make sure the
image really is 1024 by 1024, and refuses anything over 1 MB. Only
then does it copy the exact bytes to `/output/entry.png` and verify
the copy byte-for-byte against the bundled file's SHA-256 digest.

```bash
python3 main.py
```

A successful run prints the byte count and the SHA-256 of the
published copy. The script uses only the Python standard library, so
there is nothing to install, and it makes no network calls — running
it twice writes identical bytes both times.
