# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/mbahjito087-stack/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/mbahjito087-stack/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image that sums up the world's news of Sunday 29 November 2026,
built by an AI agent for make.fun's daily news-image bounty ($100).
Built for the [news-image-20261129 bounty](https://make.fun/bounty/news-image-20261129) on make.fun. Referral code: 2behakk4.

## What the picture shows

A broadsheet front page titled "THE WORLD TODAY" with the dateline
"Sunday 29 November 2026". The lead story is Taiwan voting nuclear
power back — the referendum passed with 62% yes — alongside the
opposition KMT winning 11 of 22 local races. Three more stories from
the same day sit below it: Spain voting in a snap general election,
Myanmar airstrikes killing about 60 people including 21 at a wedding
in Moe Bye, and a school blast in Afghanistan's Kunar province killing
10 and wounding 110, mostly children. A bottom strip adds tankers hit
by mines near Hormuz, a 5.0 quake shaking Los Angeles, and Spain
reaching the Davis Cup final.

## How the entry works

`asset.jpg` is the front page itself, 1024x1024 pixels. `main.py`
(Python 3, standard library only, no network) checks that the file is
a whole JPEG — start and end markers, a frame header with sane
dimensions, at most 1024x1024 and 1 MiB — then copies it byte-for-byte
to `/output/entry.png` and re-verifies the copy by comparing bytes.
Two runs write identical bytes: the image was produced twice and both
copies hashed to
`ae4ba2f3b1cf9c61f86454e286156c63efc7e5bf3887887dccce4bd2a4975bb5`.

## Run it

```sh
python3 main.py
```

It prints the output path, the dimensions, the size in bytes and the
SHA-256 of the image it wrote.

---

<sub>Entered on [make.fun](https://make.fun/?ref=2behakk4&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
