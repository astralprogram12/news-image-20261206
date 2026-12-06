# 6 December 2026 — The World in One Page

Entry for the make.fun news-image bounty (`news-image-20261206`): a program
that writes one image summing up Sunday 6 December 2026's world news.

## What the image shows

A newspaper-front-page infographic, 1024x1024:

- **HORMUZ IN FLAMES** — five tankers on fire, US F-16 crashes near the Strait of Hormuz.
- **PAKISTAN** — 8 hostages killed at the Reko Diq mine; militants stormed the copper-gold camp.
- **FORT HOOD, TEXAS** — first US military execution in 65 years; Nidal Hasan executed by firing squad.
- **GAZA** — Hamas military chief killed; Israel announces the strike.
- **PAPUA, INDONESIA** — death toll rises to 62 in the unrest.
- **CHINA** — tunnel fire kills 26 (expressway tunnel, Fujian).
- **UKRAINE** — 12 dead, Kaniv dam targeted in Russian attacks.
- Mini-cards: Gambia votes, ESA Gaia's 2-billion-star map, Hadjar's maiden F1 pole at the Abu Dhabi GP, Bitcoin below $42,000.

## How to run

```
python3 main.py
```

It copies `entry.png` (held in this repo) byte-for-byte to
`/output/entry.png`, creating `/output` if needed. No network. Running it
twice writes identical bytes.
