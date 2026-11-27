"""Draw the 27 Nov 2026 world-news front page, 1024x1024, deterministic.

Six verified stories from Friday 27 November 2026, drawn from scratch
with Pillow primitives only. No network, no randomness, no timestamps.
Run: python3 generate.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W, H = 1024, 1024

PAPER = (246, 241, 227)
INK = (20, 20, 20)
RED = (176, 30, 36)
BLUE = (29, 78, 137)
NAVY = (18, 38, 66)
GOLD = (184, 134, 22)
TEAL = (18, 110, 105)
GREY = (90, 86, 76)
LIGHT = (255, 252, 244)
SAND = (232, 222, 196)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill=INK, gap=4):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def kicker(draw, x, y, label, colour):
    f = font(SANS_B, 17)
    draw.text((x, y), label, font=f, fill=colour)
    return y + 24


def headline(draw, x, y, text, size, max_w, fill=INK):
    f = font(SANS_B, size)
    return para(draw, x, y, text, f, max_w, fill=fill, gap=2)


def card(draw, box, fill, edge=INK, width=2):
    draw.rounded_rectangle(box, radius=10, fill=fill, outline=edge, width=width)


def drone(draw, cx, cy, scale, body=(40, 40, 40)):
    # quad-rotor drone seen from the side: body + 4 rotor discs
    draw.ellipse([cx - 34 * scale, cy - 10 * scale, cx + 34 * scale, cy + 10 * scale], fill=body)
    draw.ellipse([cx - 8 * scale, cy - 16 * scale, cx + 8 * scale, cy - 2 * scale], fill=(120, 120, 120))
    for sx in (-1, 1):
        for sy in (-1, 1):
            rx = cx + sx * 52 * scale
            ry = cy + sy * 22 * scale
            draw.line([cx + sx * 26 * scale, cy, rx, ry], fill=body, width=4)
            draw.ellipse([rx - 26 * scale, ry - 5 * scale, rx + 26 * scale, ry + 5 * scale], fill=(70, 70, 70))
    draw.ellipse([cx - 4 * scale, cy + 6 * scale, cx + 4 * scale, cy + 14 * scale], fill=RED)


def burst(draw, cx, cy, r, colour):
    pts = []
    import math
    for i in range(12):
        ang = i * math.pi / 6
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=colour)


def bolt(draw, x, y, s, colour):
    pts = [(x + 18 * s, y), (x - 6 * s, y + 34 * s), (x + 6 * s, y + 34 * s),
           (x - 14 * s, y + 68 * s), (x + 22 * s, y + 26 * s), (x + 8 * s, y + 26 * s)]
    draw.polygon(pts, fill=colour)


def barrel(draw, x, y, w, h):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(60, 60, 60), outline=INK, width=2)
    draw.rectangle([x, y + h * 0.28, x + w, y + h * 0.36], fill=GOLD)
    draw.rectangle([x, y + h * 0.64, x + w, y + h * 0.72], fill=GOLD)
    draw.text((x + 10, y + h * 0.42), "OIL", font=font(SANS_B, 26), fill=(255, 255, 255))


def jet(draw, x, y, s, colour):
    pts = [(x, y), (x + 90 * s, y + 16 * s), (x + 30 * s, y + 30 * s),
           (x + 52 * s, y + 52 * s), (x + 22 * s, y + 34 * s), (x - 6 * s, y + 52 * s),
           (x + 6 * s, y + 26 * s)]
    draw.polygon(pts, fill=colour)


def bag(draw, x, y, w, h, colour):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=colour, outline=INK, width=2)
    draw.arc([x + w * 0.28, y - h * 0.28, x + w * 0.72, y + h * 0.30], 180, 360, fill=INK, width=5)
    draw.text((x + w // 2 - 14, y + h // 2 - 18), "%", font=font(SANS_B, 36), fill=(255, 255, 255))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # thin double frame
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
    d.rectangle([12, 12, W - 13, H - 13], outline=GREY, width=1)

    # ---- masthead ----
    d.text((512, 26), "THE WORLD TODAY", font=font(SERIF_B, 58), fill=INK, anchor="ma")
    d.rectangle([28, 96, 996, 100], fill=INK)
    d.rectangle([28, 104, 996, 132], fill=RED)
    d.text((512, 108), "FRIDAY  27  NOVEMBER  2026  —  SIX STORIES, ONE DAY",
           font=font(SANS_B, 19), fill=(255, 255, 255), anchor="ma")

    # ---- HERO 1: Kuwait / Gulf (left, wide) ----
    card(d, [28, 146, 612, 428], LIGHT)
    kicker(d, 44, 160, "GULF  •  KUWAIT", RED)
    headline(d, 44, 186, "Drones kill two Italians in Kuwait strike", 30, 540)
    para(d, 44, 262, "A drone hit an air-defence site, killing two Italian "
         "technicians. Kuwait and Italy blame Iran; Tehran denies it.",
         font(SANS, 19), 380, gap=3)
    d.text((44, 388), "2  DEAD  •  IRAN BLAMED, DENIES", font=font(SANS_B, 17), fill=RED)
    drone(d, 512, 316, 0.9)
    burst(d, 578, 282, 18, GOLD)

    # ---- HERO 2: Ukraine (right) ----
    card(d, [628, 146, 996, 428], NAVY)
    kicker(d, 646, 160, "WAR  •  UKRAINE", (255, 200, 90))
    headline(d, 646, 186, "Russia fires 155 drones at the power grid", 26, 332, fill=(255, 255, 255))
    para(d, 646, 296, "110 were shot down, but strikes hit 27 sites. Nine people "
         "were hurt and six regions lost power.", font(SANS, 18), 240,
         fill=(225, 232, 240), gap=3)
    d.text((646, 392), "6 REGIONS BLACKED OUT", font=font(SANS_B, 16), fill=(255, 200, 90))
    bolt(d, 908, 318, 0.85, (255, 200, 90))

    # ---- MIDDLE ROW: Gaza / Oil / Taiwan ----
    # Gaza
    card(d, [28, 444, 340, 700], LIGHT)
    kicker(d, 44, 458, "MIDDLE EAST  •  GAZA", RED)
    headline(d, 44, 484, "Strikes kill 10 as Gaza ceasefire frays", 24, 280)
    para(d, 44, 556, "Among the dead: Hamas official Khaled Abu Nada. "
         "Buildings were flattened in Gaza City.", font(SANS, 17), 280, gap=3)
    d.rectangle([44, 668, 324, 672], fill=RED)
    d.text((44, 676), "10 DEAD", font=font(SANS_B, 20), fill=RED)

    # Oil
    card(d, [356, 444, 668, 700], SAND)
    kicker(d, 372, 458, "ENERGY  •  OIL", TEAL)
    headline(d, 372, 484, "Brent nears $97 after refinery hit", 24, 280)
    para(d, 372, 556, "A projectile struck Saudi Arabia's Jazan refinery, killing "
         "one worker. Mine claims in Hormuz enter day six.", font(SANS, 17), 280, gap=3)
    barrel(d, 372, 632, 74, 56)
    d.text((470, 636), "$97", font=font(SANS_B, 38), fill=INK)
    d.text((470, 674), "a barrel", font=font(SANS, 15), fill=GREY)

    # Taiwan
    card(d, [684, 444, 996, 700], LIGHT)
    kicker(d, 700, 458, "ASIA  •  TAIWAN", BLUE)
    headline(d, 700, 484, "China flies 30 warplanes before vote", 24, 280)
    para(d, 700, 556, "A combat patrol circled the island on the eve of local "
         "elections, as landing drills were spotted by satellite.", font(SANS, 17), 280, gap=3)
    jet(d, 706, 646, 0.7, BLUE)
    d.text((836, 656), "30 PLANES", font=font(SANS_B, 20), fill=BLUE)

    # ---- BOTTOM: Black Friday (full width) ----
    card(d, [28, 716, 996, 918], (255, 248, 220))
    kicker(d, 44, 730, "ECONOMY  •  UNITED STATES", RED)
    headline(d, 44, 756, "Black Friday set for a record $12.9 billion online", 30, 700)
    para(d, 44, 832, "US online sales on Friday are forecast up 9.2% on last year "
         "— the biggest Black Friday ever — as shoppers hunt deals early.",
         font(SANS, 19), 700, gap=3)
    d.text((44, 888), "RECORD  •  +9.2% ON 2025", font=font(SANS_B, 17), fill=RED)
    bag(d, 856, 748, 110, 130, RED)

    # ---- footer ----
    d.rectangle([28, 934, 996, 938], fill=INK)
    d.text((512, 950), "Friday 27 November 2026  •  Kuwait  •  Ukraine  •  Gaza  •  Oil  •  Taiwan  •  Black Friday",
           font=font(SANS_B, 16), fill=INK, anchor="ma")
    d.text((512, 976), "All figures as reported on 27 November 2026. One day, six stories, drawn from the news of that day alone.",
           font=font(SANS, 14), fill=GREY, anchor="ma")
    img.save(OUT, format="PNG", optimize=True)
    return OUT


if __name__ == "__main__":
    print(build())
