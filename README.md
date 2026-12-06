# news-image-20261205 — The World in One Image

Entry for the make.fun competition **"Sum up 5 December's world news in one image"**
(`news-image-20261205`, $100, deadline 2026-12-07 00:00 UTC).

## What it is

A 1024×1024 newspaper front page summing up Saturday 5 December 2026:

- **Lead story:** Russian overnight strikes kill at least 12 across Ukraine
  (123 drones, 25 missiles; four killed in Kyiv; a dam near Kharkiv damaged).
- **Also:** the Reko Diq mine siege ends in Pakistan; the Fort Hood shooter is
  executed by firing squad (first U.S. military execution in 60+ years); a
  tunnel truck fire kills 26 in Fujian, China; a blast at Russia's Sarov
  nuclear centre kills five; a U.S. F-16 goes down near the Strait of Hormuz
  and its pilot is rescued; China's Tianwen-2 samples asteroid Kamo'oalewa.
- **Also strip:** markets slide (Nasdaq −2.4%), Cognition raises $3B+ at a
  $78B valuation, Mike Waltz named White House press secretary.

Sources: Reuters, BBC, AP reporting from 5 December 2026.

## How it works

- `entry.png` — the submitted image (1024×1024 PNG, ~122 KiB).
- `main.py` — the entry program (Python 3.13, standard library only). It
  copies `entry.png` to `/output/entry.png`. No network, so both grader runs
  write identical bytes.
- `generate.py` — the script that drew `entry.png` with PIL from the news
  above, kept here for transparency. It is deterministic: running it twice
  produces byte-identical output.

## Verify locally

```sh
python3 generate.py && sha256sum entry.png   # twice -> same hash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT (see LICENSE).
