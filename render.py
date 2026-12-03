#!/usr/bin/env python3
"""Render the front page for news-image-20261203.

Draws "The World in One Day": a one-page world newspaper front page for
Thursday 3 December 2026, with six verified stories from that day.
Deterministic: fixed layout, fixed fonts, fixed text, no randomness,
no clock, no network. Run it twice and the PNG bytes are identical.

Output: entry.png, 1024x1024, next to this script.
Requires: Pillow (PIL) and the DejaVu fonts shipped with most Linux distros.
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (26, 26, 26)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
TEAL = (13, 116, 128)
GREEN = (21, 101, 52)
PURPLE = (109, 40, 217)
AMBER = (146, 64, 14)
GREY = (90, 90, 90)
RULE = (180, 172, 150)
PANEL = (255, 253, 247)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_REG = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_BOLD = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, max_w):
    lines = []
    cur = ""
    for word in text.split():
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


def draw_center(draw, y, text, fnt, fill):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


def tag(draw, x, y, label, color):
    fnt = font(SANS_BOLD, 19)
    w = int(draw.textlength(label, font=fnt)) + 24
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=4, fill=color)
    draw.text((x + 12, y + 5), label, font=fnt, fill=(255, 255, 255))
    return w


def panel(draw, x, y, w, h, label, color, headline, body, head_size=30):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=RULE, width=2)
    tag(draw, x + 16, y + 14, label, color)
    hf = font(SERIF, head_size)
    lines = wrap(draw, headline, hf, w - 32)
    cy = y + 56
    for line in lines:
        draw.text((x + 16, cy), line, font=hf, fill=INK)
        cy += head_size + 6
    bf = font(SANS, 20)
    blines = wrap(draw, body, bf, w - 32)
    cy += 6
    for line in blines:
        draw.text((x + 16, cy), line, font=bf, fill=(52, 52, 52))
        cy += 26
    return cy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # ---- Masthead ----
    draw_center(d, 30, "THE WORLD FRONT PAGE", font(SANS_BOLD, 20), GREY)
    draw_center(d, 56, "The World in One Day", font(SERIF, 66), INK)
    d.line([(48, 138), (W - 48, 138)], fill=RED, width=4)
    draw_center(d, 150, "THURSDAY  -  3 DECEMBER 2026", font(SANS_BOLD, 32), RED)
    draw_center(
        d, 192,
        "Six stories that shaped the world today, from Beijing to Washington.",
        font(SERIF_REG, 22), GREY,
    )
    d.line([(48, 226), (W - 48, 226)], fill=INK, width=2)

    # ---- Lead story: Kim in Beijing ----
    panel(
        d, 36, 244, 952, 196,
        "ASIA  -  DIPLOMACY", RED,
        "Kim Jong Un arrives in Beijing for his first state visit to China in 15 years",
        "North Korea's leader travelled by armoured train to meet President Xi Jinping, "
        "in a high-profile visit watched closely in Seoul, Washington and Moscow.",
        head_size=30,
    )

    # ---- Middle grid: four stories ----
    panel(
        d, 36, 456, 466, 218,
        "BUSINESS  -  OBITUARY", BLUE,
        "Warren Buffett dies at 96",
        "The Berkshire Hathaway chairman, known as the Oracle of Omaha, "
        "is mourned by investors and world leaders.",
        head_size=28,
    )
    panel(
        d, 522, 456, 466, 218,
        "AFRICA  -  TRAGEDY", TEAL,
        "224 migrants dead as boat capsizes off Mauritania",
        "One of the deadliest migrant boat disasters of the year, "
        "on a route toward the Canary Islands.",
        head_size=28,
    )
    panel(
        d, 36, 690, 466, 200,
        "EUROPE  -  WAR", AMBER,
        "Russian strikes kill 24 across Ukraine",
        "The barrage hit cities nationwide and damaged Germany's embassy in Kyiv.",
        head_size=28,
    )
    panel(
        d, 522, 690, 466, 200,
        "UNITED STATES  -  POLITICS", PURPLE,
        "House votes 419-4 to force release of Epstein files",
        "The bipartisan bill now heads to the Senate.",
        head_size=28,
    )

    # ---- Bottom strip: word of the year ----
    d.rectangle([36, 902, 988, 962], fill=(232, 226, 208), outline=RULE, width=2)
    tag_w = tag(d, 52, 916, "LANGUAGE & CULTURE", GREEN)
    d.text(
        (52 + tag_w + 18, 923),
        "Oxford names 'slopaganda' its Word of the Year 2026.",
        font=font(SERIF, 20), fill=INK,
    )

    # ---- Footer ----
    draw_center(
        d, 976,
        "Sources: Reuters  -  BBC  -  AP  -  CNN  -  Oxford University Press  -  3 December 2026",
        font(SANS, 17), GREY,
    )

    img.save(OUT, format="PNG", optimize=True)
    with open(OUT, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    size = os.path.getsize(OUT)
    print(f"wrote {OUT} ({size} bytes) sha256={digest}")
    if size > 1048576:
        print("ERROR: entry.png exceeds 1 MiB", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
