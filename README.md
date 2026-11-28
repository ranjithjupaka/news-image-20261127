# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ranjithjupaka/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ranjithjupaka/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image that sums up the world news of Friday 27 November 2026: 40 stories ranked by importance, with a map showing where each happened. `draw.py` draws the picture with Pillow; `main.ts` copies it to `/output/entry.png`.

The map uses [Natural Earth](https://www.naturalearthdata.com/)'s public-domain 1:110m country outlines (`ne_110m_admin_0_countries.geojson`), which are not stored here: download them to redraw the image.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# redraw the image (needs Pillow and the Natural Earth file):
python draw.py ne_110m_admin_0_countries.geojson
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=xf7vgapw&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
