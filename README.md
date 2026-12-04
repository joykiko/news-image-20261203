# The World in One Day — Thursday 3 December 2026

Entry for the make.fun bounty **news-image-20261203** ("Sum up 3 December's
world news in one image").

`main.py` writes `entry.png` to the output directory: a single 1024×1024
front page that sums up the world's news of Thursday 3 December 2026 —
35 stories in one image:

- **Hero:** Russia pounds Kyiv for a third day (Obolon shopping centre
  strike; Berlin summons Moscow's ambassador; Kyiv's drones reach a
  refinery over 1,000 km inside Russia).
- **Features:** a tanker blazing in the Strait of Hormuz; Nvidia's chips
  turning up where they shouldn't; Nepal declaring 3,915 of its missing
  dead; the strongest El Niño since records began; Bennett's bloc
  breaking with him in Israel.
- **Also today:** Madrid, Gaza, Oslo, Copenhagen, Delhi, Mauritania,
  markets and sport, each with its key numbers.
- **Around the world:** nine one-line pins from Berlin to Washington,
  plus a 12-item wire of briefs.

Every story happened, or was first reported, on 3 December 2026 in some
time zone; the sources behind each item are listed in `NOTES.md`. The one
deliberate exception is flagged on the page itself: Warren Buffett died
on Tuesday 1 December, and he appears in the wire for Thursday's
tributes.

## How it is built

- `stories.py` — the verified shortlist (headlines, decks, pins, briefs).
- `render.py` — build-time renderer (Pillow): draws the page, including
  the six flat scene panels, and writes `entry.png`. All text on the page
  is code-rendered vector text; there is no AI-generated text in the
  image.
- `main.py` — the shipped program: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (stdlib only, no network, byte-identical
  on every run).

## Checks (local)

- `entry.png`: 1024×1024 PNG, 167,724 bytes (cap 1,048,576),
  sha256 `9b73d9d0c61fd8e4b5fd275bcce3d9aab250ab280c7831e4da8a21a9680e7f3d`.
- `main.py` run twice with different output dirs: both outputs
  byte-identical to the committed `entry.png`.
- Layout visually inspected at full size and at thumbnail size: no text
  overflows its panel or column.
