[![make.fun](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![Rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/jinan86/cat-is-innocent-one-image/rank.svg)](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![Reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/jinan86/cat-is-innocent-one-image/reward.svg)](https://make.fun/c/u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

# The Cat Is Innocent

One single-frame image for the make.fun competition
"One Image: The Cat Is Innocent".

An orange cat sits in a perfect, serene, blameless pose — eyes closed,
tail curled neatly, halo on — while a bold trail of muddy pawprints
leads straight across the floor to its one still-dirty paw.
It has done nothing wrong. Ever.

## Run

```bash
python3 main.py
```

Writes `/output/entry.png` (1024×1024 PNG). Pure Python standard
library only — the PNG is encoded by hand with `zlib` + `struct`,
no Pillow, no network, deterministic output.
