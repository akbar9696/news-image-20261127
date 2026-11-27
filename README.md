# The World Today — 27 Nov 2026

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/news-image-20261127)
[![news-image-20261127](https://make.fun/badge-news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)

One image summing up the world's news of Friday 27 November 2026.

## The six stories

- **Kuwait** — A drone strike on an air-defence site killed two Italian technicians. Kuwait and Italy blame Iran; Tehran denies it.
- **Ukraine** — Russia launched 155 drones overnight at the power grid; 110 were shot down, 9 people hurt, 6 regions lost power.
- **Gaza** — Israeli strikes killed at least 10 people, including Hamas official Khaled Abu Nada, as the ceasefire frays.
- **Oil** — Brent crude neared $97 a barrel after a projectile hit Saudi Arabia's Jazan refinery, killing one worker.
- **Taiwan** — China flew 30 warplanes in a combat patrol on the eve of local elections.
- **Black Friday** — US online sales were forecast at a record $12.9 billion, up 9.2% on last year.

## How it works

`generate.py` draws `entry.png` (1024x1024, Pillow + DejaVu fonts, deterministic — two runs are byte-identical). `main.py` (Python 3.13, stdlib only) validates the PNG (magic, IHDR, ≤1 MiB, 1024x1024) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`.

```bash
python3 generate.py   # rebuild entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Entry for the [make.fun news-image-20261127](https://make.fun/bounty/news-image-20261127) competition ($100 pot, top 50 share).
