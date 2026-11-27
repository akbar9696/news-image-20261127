"""Draw the front page for Friday 27 November 2026.

A single 1024x1024 newspaper page, "THE WORLD TODAY", with six verified
stories from that day. Everything is drawn from scratch with Pillow and
the DejaVu fonts; no network, no randomness, no timestamps, so two runs
write byte-identical PNG files.
"""

import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = 1024
H = 1024
MARGIN = 36
RIGHT = W - MARGIN
CONTENT = RIGHT - MARGIN

PAPER = (248, 244, 233)
INK = (22, 21, 18)
RED = (158, 27, 27)
GREY = (107, 101, 90)
PANEL = (29, 27, 24)
PANEL_LINE = (232, 226, 210)
SOFT_RED = (216, 138, 138)

FONTS = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, width):
    """Split text into lines that fit inside width pixels."""
    lines = []
    current = ""
    for word in text.split(" "):
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def block(draw, x, y, width, text, fnt, fill, leading):
    """Draw wrapped text, return the y just below the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, weight=1, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=weight)


def draw_radar(draw, cx, cy):
    """Concentric sweep arcs with a small quadcopter at the centre."""
    for radius in (34, 62, 90):
        draw.arc(
            [cx - radius, cy - radius, cx + radius, cy + radius],
            start=200, end=340, fill=PANEL_LINE, width=2,
        )
    draw.line([(cx, cy), (cx + 62, cy - 62)], fill=PANEL_LINE, width=2)
    # quadcopter: body + four arms + rotors
    draw.ellipse([cx - 12, cy - 8, cx + 12, cy + 8], fill=PANEL_LINE)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        draw.line([(cx, cy), (cx + sx * 26, cy + sy * 18)], fill=PANEL_LINE, width=3)
        draw.ellipse(
            [cx + sx * 26 - 9, cy + sy * 18 - 4, cx + sx * 26 + 9, cy + sy * 18 + 4],
            outline=PANEL_LINE, width=2,
        )
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)


def draw_shield(draw, x, y, s):
    """Shield outline with three dots above it (incoming drones)."""
    pts = [(x + s // 2, y + s), (x, y + s // 3), (x, y + 6),
           (x + s // 2, y), (x + s - 1, y + 6), (x + s - 1, y + s // 3)]
    draw.polygon(pts, outline=INK, width=3)
    for dx, dy in ((12, -14), (30, -20), (48, -14)):
        draw.ellipse([x + dx - 3, y + dy - 3, x + dx + 3, y + dy + 3], fill=RED)


def draw_blocks(draw, x, y, s):
    """Three damaged building bars with a crack running through."""
    widths = (16, 20, 14)
    tops = (18, 6, 26)
    cx = x
    for w, top in zip(widths, tops):
        draw.rectangle([cx, y + top, cx + w, y + s], outline=INK, width=2)
        cx += w + 5
    draw.line([(x + 8, y + 2), (x + 22, y + 24), (x + 14, y + 44),
               (x + 30, y + s)], fill=RED, width=2)


def draw_barrel(draw, x, y, s):
    """Oil barrel with a flame above it."""
    draw.rounded_rectangle([x + 8, y + 18, x + s - 8, y + s], radius=4,
                           outline=INK, width=3)
    draw.line([(x + 8, y + 30), (x + s - 8, y + 30)], fill=INK, width=2)
    draw.line([(x + 8, y + 44), (x + s - 8, y + 44)], fill=INK, width=2)
    flame = [(x + s // 2, y), (x + s // 2 + 8, y + 12),
             (x + s // 2 + 3, y + 16), (x + s // 2 - 3, y + 16),
             (x + s // 2 - 8, y + 12)]
    draw.polygon(flame, fill=RED)


def draw_jet(draw, x, y, s):
    """Paper-plane silhouette pointing up and right."""
    draw.polygon([(x + 4, y + s - 4), (x + s - 4, y + 4),
                  (x + s - 22, y + s - 2)], fill=INK)
    draw.line([(x + s - 4, y + 4), (x + 20, y + s - 16)],
              fill=PAPER, width=2)
    draw.polygon([(x + 4, y + s - 4), (x + 20, y + s - 16),
                  (x + 12, y + s - 2)], fill=RED)


def draw_bag(draw, x, y, s):
    """Shopping bag outline in paper colour on the dark band."""
    draw.rounded_rectangle([x, y + 14, x + s, y + s], radius=5,
                           outline=PANEL_LINE, width=3)
    draw.arc([x + s // 4, y - 6, x + 3 * s // 4, y + 26],
             start=180, end=360, fill=PANEL_LINE, width=3)
    draw.text((x + s // 2 - 11, y + 34), "$", font=font(SANS_B, 34),
              fill=PANEL_LINE)


def story_cell(draw, x, y, w, h, kicker, headline, body, icon):
    rule(draw, x, x + w, y, weight=2)
    draw.text((x, y + 10), kicker, font=font(SANS_B, 15), fill=RED)
    icon(draw, x + w - 58, y + 34, 58)
    text_w = w - 72
    ny = block(draw, x, y + 34, text_w, headline, font(SERIF_B, 24),
               INK, 29)
    block(draw, x, ny + 4, text_w, body, font(SANS, 16), INK, 20)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    rule(d, MARGIN, RIGHT, 34, weight=3)
    rule(d, MARGIN, RIGHT, 40, weight=1)
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 78)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 52), title, font=tf, fill=INK)
    rule(d, MARGIN, RIGHT, 152, weight=1)
    d.text((MARGIN, 162), "FRIDAY, 27 NOVEMBER 2026",
           font=font(SANS_B, 21), fill=INK)
    tag = "SIX STORIES FROM ONE DAY"
    d.text((RIGHT - d.textlength(tag, font=font(SANS, 18)), 164), tag,
           font=font(SANS, 18), fill=GREY)
    rule(d, MARGIN, RIGHT, 194, weight=2)

    # Lead story: Kuwait, with a dark radar panel on the right.
    lead_y = 208
    d.text((MARGIN, lead_y), "KUWAIT \u00b7 DRONE STRIKE",
           font=font(SANS_B, 19), fill=RED)
    block(d, MARGIN, lead_y + 30, 600,
          "Drones kill two Italians at air-defence site",
          font(SERIF_B, 43), INK, 50)
    block(d, MARGIN, lead_y + 136, 600,
          "Two technicians died when drones hit a detection station. "
          "Kuwait and Italy blame Iran; Tehran denies it and calls the "
          "attack a false flag.",
          font(SANS, 20), INK, 26)
    d.rectangle([660, lead_y - 4, RIGHT, lead_y + 200], fill=PANEL)
    draw_radar(d, 824, lead_y + 98)
    rule(d, MARGIN, RIGHT, 428, weight=2)

    # Four stories in a 2x2 grid.
    cells = [
        ("UKRAINE \u00b7 WAR", "Russia fires 155 drones at power grid",
         "110 were shot down overnight. Nine people were hurt and six "
         "regions lost power.", draw_shield),
        ("GAZA \u00b7 CEASEFIRE", "Strikes kill at least 10 as truce frays",
         "Among the dead was Hamas official Khaled Abu Nada. The "
         "ceasefire is under strain.", draw_blocks),
        ("OIL \u00b7 MARKETS", "Brent nears $97 after refinery hit",
         "A projectile struck Saudi Arabia\u2019s Jazan refinery, killing "
         "one worker. Tanker attacks add to supply fears.", draw_barrel),
        ("TAIWAN \u00b7 STRAIT", "China flies 30 warplanes near Taiwan",
         "The combat patrol came on the eve of local elections on the "
         "island.", draw_jet),
    ]
    gx = [MARGIN, 522]
    gy = [444, 610]
    cw, ch = 466, 150
    for i, (kick, head, body, icon) in enumerate(cells):
        story_cell(d, gx[i % 2], gy[i // 2], cw, ch, kick, head, body, icon)

    # Black Friday band.
    band_y = 776
    d.rectangle([MARGIN, band_y, RIGHT, band_y + 146], fill=PANEL)
    draw_bag(d, 66, band_y + 36, 72)
    d.text((180, band_y + 18), "BLACK FRIDAY \u00b7 SHOPPING",
           font=font(SANS_B, 18), fill=SOFT_RED)
    d.text((180, band_y + 46), "Online sales set for a record $12.9bn",
           font=font(SERIF_B, 36), fill=PANEL_LINE)
    block(d, 180, band_y + 98, 780,
          "US shoppers are forecast to spend a record sum online, "
          "up 9.2% on last year.",
          font(SANS, 19), (216, 210, 194), 24)

    # Footer.
    rule(d, MARGIN, RIGHT, 940, weight=1)
    d.text((MARGIN, 954), "FRIDAY 27 NOVEMBER 2026",
           font=font(SANS, 14), fill=GREY)
    mid = "THE WORLD TODAY"
    d.text(((W - d.textlength(mid, font=font(SANS_B, 14))) / 2, 954), mid,
           font=font(SANS_B, 14), fill=INK)
    tail = "SIX STORIES \u00b7 PAGE 1"
    d.text((RIGHT - d.textlength(tail, font=font(SANS, 14)), 954), tail,
           font=font(SANS, 14), fill=GREY)

    img.save(OUT, format="PNG")
    raw = open(OUT, "rb").read()
    print("entry.png %d bytes sha256 %s" % (len(raw), hashlib.sha256(raw).hexdigest()))


if __name__ == "__main__":
    main()
