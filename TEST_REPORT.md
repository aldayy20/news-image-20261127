# TEST_REPORT — news-image-20261127

Entry: one image summing up the world's news of Friday 27 November 2026.
Build dir: `~/workspace/news-image-20261127/`

## Files

| File | Bytes | Notes |
| --- | --- | --- |
| entry.png | 141,866 | 1024×1024 PNG, rendered by render.py |
| main.ts | 2,461 | Node 22 entrypoint, copies entry.png to output, validates PNG/size |
| render.py | 7,479 | Pillow poster renderer (DejaVu fonts) |
| README.md | 2,819 | 3 make.fun badge lines + bounty link (referral axs8j3b9) |
| LICENSE | 1,091 | MIT, first line `SPDX-License-Identifier: MIT` (verified by reading) |
| TEST_REPORT.md | — | this file |

SHA-256 of entry.png: `cae9bb6d1f5f42aff70a13be655f329fd99025716d74ef7cc38cd5747966bb27`

## Stories chosen (all reported 27 Nov 2026, verified by web search)

1. EU summit ends with no deal on the €45bn Ukraine loan / 2028–2034 budget (Open Chronicle, YouTube world-news brief, Falcon News Network) — hero.
2. Russia fires 155 drones at Ukraine overnight, 83 jet-powered Shaheds; 110 downed, hits at 27 sites; Estonia scrambles NATO jets (h.ua, Europe Says, DroneFront, 112.ua, Ukrinform).
3. Houthi strike on the Aramco refinery in Jazan kills one worker, halts part of the plant; Brent nears $98 (YouTube brief, Falcon News Network).
4. Thanksgiving storms knock out power across the US (Open Chronicle, AEGIS brief).
5. New Zealand's ruling coalition falls one seat short in the final count: 65 of 130 (YouTube brief, AJP).
6. Israeli strikes kill 10 in Gaza, incl. senior Hamas official Khaled Abu Nada (YouTube brief).
7. Also strip: Karachi building collapse toll 7, 14 missing; Cairo tanker fire kills 31; Congo Ebola passes 12,000 cases; Brent $97.71.

## Verification

- `python3 render.py` — exit 0, wrote 1024×1024 PNG, 141,866 bytes (gate: ≤1 MiB, ≤1024×1024). PASS.
- `MAKEFUN_OUTPUT_DIR=/tmp/out1 node main.ts` and `/tmp/out2` — both exit 0; the two outputs are byte-identical to each other and to `entry.png` (cmp + matching sha256). Determinism PASS.
- Visual check of the final entry.png — read in full: date bar, masthead, hero, all six story panels and the Also strip are legible with no clipped or overflowing text; spelling checked (Brussels, Shaheds, Jazan, Deir al-Balah, Thanksgiving). PASS.
- First render had 4 layout overflows (hero "€45bn"/"IN BRUSSELS" too wide for the navy block; drone and Thanksgiving bodies spilled past their panels; Also strip first line ran past the right edge). All fixed by shrinking the hero type, shortening the three body texts and the Also line, then re-rendered and re-checked. PASS.
- LICENSE first line verified by reading the file: `SPDX-License-Identifier: MIT`. PASS.
- README carries the 3 make.fun badge lines and the bounty-page link. PASS.

## Not done

No repo created, no push, no submit — parent handles those.
