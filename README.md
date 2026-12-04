# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/leijiaoyang/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/leijiaoyang/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty
[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203)
($100, 50 places paid, entries close 5 December 2026 08:00 CST).

The entry is a newspaper front page — "The World in One Day —
Thursday 3 December 2026" — that sums up the day's world news in one
1024x1024 image (`entry.png`, under 1 MiB). Four lead stories get a
photo, a bold headline and a one-line factual subtitle; eight more
stories fill the "More of the day" columns and three more run in the
footer strip — 15 stories in total, each a genuine 3 December 2026
event verified against a named outlet. `main.py` (Python 3, standard
library only) copies the image to the directory named by
`MAKEFUN_OUTPUT_DIR` (default `/output`): it checks the PNG
signature, stages the write through a temporary file moved into
place with `os.replace`, then re-reads the delivered file and
compares its size and SHA-256 with the source, exiting non-zero on
any mismatch. No network; repeated runs deliver identical bytes.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=8f62s06t&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>

## The day's news in the image

The four leads:

- **Bitcoin plunges nearly 14% in a day** — falls to about
  $51,000–$53,000, its biggest one-day drop since the FTX collapse;
  the total crypto market drops below $2 trillion after US agencies
  urge a rapid shift to quantum-resistant encryption. (Reuters,
  Crypto Briefing)
- **Kim Jong Un heads home from China** — the North Korean leader's
  train leaves Tianjin after two days of pomp in Beijing and talks
  with Xi Jinping; the first state visit by a North Korean leader
  since Kim Il Sung in 1982. (Free Malaysia Today / Yonhap, AP)
- **Russian drones kill six around Kyiv** — at least six killed and
  53 injured around the capital on a third straight day of attacks;
  a strike on a shopping centre in the Obolon district kills four.
  (Just Security, WP/NEWS)
- **Nvidia chief testifies to the Senate** — Jensen Huang is
  questioned by the Senate Banking Committee over China, chip
  smuggling and export controls; Nvidia shares fall 1.3%.
  (Reuters, Business Standard)

"More of the day": Germany summons Russia's ambassador over its
embassy damaged in Kyiv; Nepal declares nearly 4,000 people missing
from August's floods legally dead; Israel's Eisenkot back on track
to form a government; Trump says the US should lower rates and that
Fed Chair Warsh called him that morning; Houthi missile debris hits
a Riyadh office tower, injuring four; France records its hottest
year ever (15°C average, nearly 8,000 heat deaths); Macron says
France is planning eight new nuclear reactors; Air France-KLM says
it will change its name to Aravel Group.

The footer strip: Spotify's 2026 Wrapped, revealed 3 December, puts
Bad Bunny top for a record fifth time with 19.5 billion streams;
Google launches Gemini 4 Live, said to respond three times faster;
and the Oscars will move to YouTube from Disney in a reported $415
million five-year deal from 2029.

## How it was drawn

The page is typeset by a build script (kept with the build notes,
outside this repo) using PIL and the Noto Serif / Noto Sans fonts,
over four sepia engraving-style photographs generated for this
entry. No words in the image come from a picture generator, so
nothing can be garbled.

## License

MIT — see `LICENSE`.
