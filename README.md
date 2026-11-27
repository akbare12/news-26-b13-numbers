# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b13-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b13-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026** — 50 stories
across 15+ regions, drawn as a newspaper front page.

## Layout (V11 — cards first)

Masthead, then a two-line DATE CHECK, then the 10 story cards in a 2×5 grid
**before** the heroes: three heroes in one horizontal row below the cards, a
numbered-pin world map at bottom left, 37 more stories ("ALSO TODAY") at
bottom right, a thin timeline strip, and a sources footer.

## The three heroes

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather
   postponement in parade history; gusts to 60 mph ground the balloons.
   Rescheduled to Saturday 28 Nov, 08:30 ET.
2. **IRGC claims 2 tankers hit by mines in the Strait of Hormuz** — one a
   supertanker carrying over 2 million barrels. The claim is unverified;
   UKMTO-confirmed projectile incidents are listed separately.
3. **Global markets rebound as the tariff salvo lands soft** — STOXX 600
   +1.6%; the new levies cover 14 partners (China 20%) and will not stack
   on the July tariffs.

## How the image is built

- `gen.py` (Pillow, build time only) renders `entry.png` at 1024×1024.
  Every string is measured with PIL font metrics and asserted to fit its
  box; every scene is drawn on its own layer sized to its box, then pasted,
  so no art can cover text. No text sits on scene art — all labels live on
  solid bands below or beside the art, and each card's number badge is a
  solid circle in the corner of its art.
- `main.py` is standard-library only (`os`/`shutil`): it copies `entry.png`
  into `MAKEFUN_OUTPUT_DIR` and checks the output is a whole PNG/JPEG under
  1 MiB. The grader runs with no network and no Pillow, so the entry must
  not import anything beyond the standard library.
- `C` = confirmed, `R` = reported, `CL` = claim, not independently verified.
  Each card and each ALSO item carries one of these marks literally.

## DATE CHECK

Stories that are deliberately **not** shown as 26 November news: the COP31
collapse (22 Nov), the Shenzhou-24 launch (25 Nov), the Cairo tanker blast
with 31 dead (25 Nov), the Cartagena hostages freed (25 Nov), the UK energy
price rise of 26% (announced 25 Nov), and the Huawei verdict (24 Nov).

## Verification

- `entry.png`: 1024×1024 px, 157126 bytes
- sha256: `866716d7076996927d1499ba7b9879c3e73349c96d239f305905b7934316e107`
- Stories: 3 heroes + 10 cards + 37 ALSO = 50
- Stdlib-venv simulation (venv without Pillow, different cwd, read-only repo
  copy, empty output dir): 2 runs, exit 0, output sha256 identical.

## Sources

Reuters, AP, BBC, CNN, NPR, UKMTO, ONS, KCNA, FCC, The Verge.

## License

MIT — see `LICENSE`.
