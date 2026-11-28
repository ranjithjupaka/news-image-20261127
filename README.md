# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ranjithjupaka/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ranjithjupaka/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One picture of the world's news on Friday 27 November 2026: 35 stories ranked by importance, the top 15 drawn as illustrated cards with how each was sourced, a strip of the day's key numbers, a UTC timeline, a map and a date check of what was left out. The page is written in HTML (`render/page.html`) and rendered to `entry.png` by headless Chrome (`node render/build.mjs`); `main.ts` copies the picture to `/output/entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To render the picture again from the page: `node render/build.mjs`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=xf7vgapw&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
