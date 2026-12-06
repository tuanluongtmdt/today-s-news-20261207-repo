[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/tuanluongtmdt/today-s-news-20261207-repo/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/tuanluongtmdt/today-s-news-20261207-repo/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

# The Monday Brief — 7 December 2026

A newspaper front page that sums up Monday 7 December 2026's world news in a single 1024×1024 image. The masthead reads "THE MONDAY BRIEF" over the dateline "MONDAY, 7 DECEMBER 2026 — WORLD EDITION". The lead story is the Houthi missile strike on a Red Sea port (Reuters), followed by six stories with small drawn scenes — the Pakistan gold-mine attack and hostage-taking (Associated Press), five oil tankers on fire in the Strait of Hormuz (Reuters), 54 killed in attacks across five Nigerian villages (Agence France-Presse), Trump naming Mike Waltz White House Press Secretary (Associated Press), the MI6 chief warning that AI poses serious cyber risks (Reuters), and China's satellite weapon test raising space concerns (Reuters) — plus an "IN BRIEF" strip with five more: Gambia's presidential election with Barrow seeking a third term (Agence France-Presse), 41 elephants dead in Botswana after a water pump failure (Associated Press), New Zealand Labour winning a second election recount (Reuters), the Bank of Japan possibly raising its rate to 1.5% (Reuters), and Verstappen winning the final F1 race of the season in Abu Dhabi (Reuters). Every story carries a short headline, a sentence or two of sourced fact, and its source and date.

## Run

```sh
python3 draw_news.py   # regenerate the front page (PIL) — optional
python3 main.py        # writes /output/entry.png (55,961 bytes, 1024×1024)
```

`main.py` (Python 3, stdlib only, no network) decodes the embedded PNG and writes it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). The output is byte-identical on repeated runs.
