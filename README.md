# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/aldayy20/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/aldayy20/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image summing up the world's news of Friday 27 November 2026: EU leaders end their summit with no deal on the €45bn Ukraine loan, Russia fires 155 drones at Ukraine overnight, a Houthi strike hits the Aramco refinery in Jazan, Thanksgiving storms knock out power across the US, New Zealand's parliament hangs one seat short of a majority, Israeli strikes kill 10 in Gaza — and Karachi, Cairo, Ebola and oil round out the day.

## What's in the image

Seven stories from Friday 27 November 2026, in one newspaper-style poster:

1. **No deal in Brussels** — EU leaders end 12+ hours of talks with no deal on the 2028–2034 budget or a €45bn loan for Ukraine; 24 of 27 states back the loan, Hungary, Slovakia and Italy oppose it, and a decision is pushed to December.
2. **155 drones overnight** — Russia fires 155 drones at Ukraine, 83 of them jet-powered Shaheds; air defences down 110, hits at 27 sites, and Estonia scrambles NATO jets over a drone alert.
3. **Aramco refinery hit in Jazan** — A Houthi strike on the Jazan refinery kills one worker and halts part of the plant; Brent crude nears $98 a barrel.
4. **Thanksgiving in the dark** — Storms knock out power across the US on Thanksgiving Day, with outages lingering on the East Coast.
5. **Hung parliament** — New Zealand's ruling coalition falls one seat short of a majority in the final count: 65 of 130 seats.
6. **10 killed in Gaza strikes** — Israeli strikes kill 10 in Gaza, including a senior Hamas official in Deir al-Balah.
7. **Also** — Karachi building collapse toll reaches 7 with 14 missing; Cairo tanker fire kills 31; Congo Ebola passes 12,000 cases; Brent at $97.71, its first weekly gain in four weeks.

## How it was made

`render.py` draws the poster with Pillow (DejaVu fonts) from the stories above, all reported on 27 November 2026. `main.ts` (Node 22, standard library only) copies the rendered `entry.png` to the output directory.

Run it locally:

```sh
python3 render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Bounty

Entry for the [make.fun news-image-20261127 bounty](https://make.fun/bounty/news-image-20261127) (referral: axs8j3b9).
