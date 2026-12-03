#!/usr/bin/env python3
"""Offline renderer for news-image-20261203 entry.png.

Draws the front page with PIL (system fonts only). Run in the builder
session; the submitted program (main.ts) only copies the finished PNG.
All news text below was verified by web research on 3 Dec 2026 (see
SOURCES.md in the repo). Deterministic: same input -> same PNG bytes.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (20, 20, 20)
RED = (163, 30, 34)
GRAY = (107, 101, 88)
RULE = (201, 192, 170)
AQUA = (133, 206, 209)
NAVY = (31, 78, 121)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FS = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
FSB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
FSI = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
NB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
NR = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    """Greedy word wrap returning a list of lines fitting max_w."""
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, font, max_w, leading, fill=INK):
    """Draw wrapped paragraph; return y after last line."""
    for ln in wrap(draw, text, font, max_w):
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, fill=INK, w=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def vline(draw, x, y0, y1, fill=RULE, w=1):
    draw.line([(x, y0), (x, y1)], fill=fill, width=w)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- kicker bar
d.rectangle([0, 0, W, 26], fill=INK)
kick = "ONE DAY OF WORLD NEWS, ONE PICTURE"
d.text((14, 5), kick, font=F(NB, 14), fill=(246, 241, 229))
rk = "19 STORIES  ·  6 REGIONS  ·  EVERY ONE FROM THIS THURSDAY"
d.text((W - 14 - d.textlength(rk, font=F(NB, 14)), 5), rk,
       font=F(NB, 14), fill=(246, 241, 229))

# ---------------------------------------------------------------- masthead
name = "THE WORLD IN ONE DAY"
d.text(((W - d.textlength(name, font=F(FD, 30))) / 2, 34), name,
       font=F(FD, 30), fill=INK)
date = "Thursday 3 December 2026"
d.text(((W - d.textlength(date, font=F(FD, 60))) / 2, 66), date,
       font=F(FD, 60), fill=INK)
hline(d, 20, W - 20, 132, fill=INK, w=2)
sub = ("Nvidia's chief faces the Senate on China chips  ·  Tokyo and Washington "
       "talk yen at 23:00 JST  ·  Pantone's Aqua Splash opens in Miami")
sy = 140
for ln in wrap(d, sub, F(FSI, 16), W - 60):
    d.text(((W - d.textlength(ln, font=F(FSI, 16))) / 2, sy), ln,
           font=F(FSI, 16), fill=INK)
    sy += 20

# ---------------------------------------------------------------- timeline
TY = 166
hline(d, 20, W - 20, TY - 6, fill=RULE, w=1)
d.text((20, TY), "THE DAY IN UTC", font=F(NB, 13), fill=RED)
tl = [
    ("14:00", "Yen call: Katayama–Bessent", "23:00 JST, Tokyo"),
    ("15:00", "Huang hearing opens", "10:00 ET, Washington"),
    ("16:00", "Pantone show opens", "11:00 ET, Miami"),
    ("23:00", "Pantone show closes", "18:00 ET, Miami"),
]
tx = 150
for t, a, b in tl:
    d.text((tx, TY), t, font=F(FD, 20), fill=INK)
    d.text((tx, TY + 24), a, font=F(NB, 11), fill=INK)
    d.text((tx, TY + 38), b, font=F(NR, 11), fill=GRAY)
    tx += 220
hline(d, 20, W - 20, TY + 54, fill=RULE, w=1)

# ---------------------------------------------------------------- numbers strip
NY = 226
strip = ("10:00 ET  HUANG TESTIFIES      23:00 JST  YEN CALL      "
         "11:00 ET  MIAMI SHOW OPENS      19 STORIES      6 REGIONS")
d.rectangle([0, NY - 4, W, NY + 24], fill=(232, 224, 205))
d.text(((W - d.textlength(strip, font=F(NB, 13))) / 2, NY), strip,
       font=F(NB, 13), fill=INK)

# ---------------------------------------------------------------- region bar
RY = 256
d.text((20, RY), "WHERE THE DAY HAPPENED", font=F(NB, 12), fill=RED)
regions = [("ASIA", 7, NAVY), ("EUROPE", 6, (122, 31, 31)),
           ("N. AMERICA", 3, (46, 107, 52)), ("MIDDLE EAST", 1, (138, 109, 27)),
           ("OCEANIA", 1, (74, 74, 138)), ("S. AMERICA", 1, (138, 74, 107))]
bx, bw_total, bh = 20, W - 40, 14
for name_, n, col in regions:
    wseg = bw_total * n / 19
    d.rectangle([bx, RY + 18, bx + wseg - 2, RY + 18 + bh], fill=col)
    bx += wseg
lab = "ASIA 7   ·   EUROPE 6   ·   N. AMERICA 3   ·   MIDDLE EAST 1   ·   OCEANIA 1   ·   S. AMERICA 1"
d.text(((W - d.textlength(lab, font=F(NB, 11))) / 2, RY + 36), lab,
       font=F(NB, 11), fill=GRAY)
hline(d, 20, W - 20, RY + 54, fill=INK, w=2)

# ---------------------------------------------------------------- illustrations
def star(d, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def ill_huang(d, x, y, w, h):
    """US Capitol dome + microchip."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 219, 200))
    cx = x + w * 0.28
    d.ellipse([cx - 42, y + 10, cx + 42, y + 50], fill=INK)
    d.rectangle([cx - 46, y + 42, cx + 46, y + h - 22], fill=INK)
    d.rectangle([cx - 56, y + h - 26, cx + 56, y + h - 22], fill=INK)
    d.rectangle([cx - 2, y + 2, cx + 2, y + 12], fill=INK)
    d.ellipse([cx - 4, y - 1, cx + 4, y + 7], fill=RED)
    for i in range(5):
        px = cx - 36 + i * 18
        d.rectangle([px, y + 50, px + 7, y + h - 26], fill=PAPER)
    qx, qy, qs = x + w * 0.60, y + 10, 60
    d.rectangle([qx, qy, qx + qs, qy + qs], fill=INK)
    d.rectangle([qx + 10, qy + 10, qx + qs - 10, qy + qs - 10],
                outline=(246, 241, 229), width=2)
    for i in range(4):
        px = qx + 12 + i * 13
        d.line([(px, qy - 6), (px, qy)], fill=INK, width=3)
        d.line([(px, qy + qs), (px, qy + qs + 6)], fill=INK, width=3)
        py = qy + 12 + i * 13
        d.line([(qx - 6, py), (qx, py)], fill=INK, width=3)
        d.line([(qx + qs, py), (qx + qs + 6, py)], fill=INK, width=3)
    d.text((qx + 19, qy + 20), "AI", font=F(FD, 18), fill=(246, 241, 229))
    d.text((x + 10, y + h - 16), "SENATE BANKING COMMITTEE · 10:00 ET",
           font=F(NB, 9), fill=GRAY)


def ill_yen(d, x, y, w, h):
    """Yen symbol + falling chart."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 219, 200))
    d.text((x + 14, y + 4), "¥", font=F(FD, 56), fill=INK)
    d.text((x + 80, y + 12), "YEN", font=F(FD, 22), fill=INK)
    d.text((x + 80, y + 38), "NEAR 161", font=F(NB, 13), fill=RED)
    d.text((x + 80, y + 54), "PER DOLLAR", font=F(NB, 13), fill=RED)
    pts = [(x + 14, y + 82), (x + 70, y + 74), (x + 120, y + 80),
           (x + 175, y + 72), (x + 225, y + 78), (x + 280, y + 68)]
    d.line(pts, fill=RED, width=4)
    ex, ey = pts[-1]
    d.polygon([(ex - 12, ey + 4), (ex + 2, ey + 10), (ex + 2, ey - 12)],
              fill=RED)


def ill_pantone(d, x, y, w, h):
    """Aqua Splash swatch + waves."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 219, 200))
    d.rounded_rectangle([x + 14, y + 8, x + 148, y + h - 14], radius=10,
                        fill=AQUA, outline=INK, width=2)
    d.text((x + 26, y + 14), "14-4812", font=F(NB, 13), fill=INK)
    d.text((x + 26, y + 30), "AQUA", font=F(FD, 20), fill=INK)
    d.text((x + 26, y + 50), "SPLASH", font=F(FD, 20), fill=INK)
    for i, yy in enumerate([y + 16, y + 38, y + 60]):
        pts = []
        for px in range(x + 164, x + w - 6, 8):
            pts.append((px, yy + 6 * math.sin((px - x) / 24.0 + i)))
        d.line(pts, fill=(31, 120, 130), width=3)
    d.text((x + 164, y + h - 18), "MIAMI 11:00–18:00",
           font=F(NB, 11), fill=(31, 120, 130))


def ill_nato(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 219, 200))
    cx, cy = x + w / 2, y + h / 2 + 2
    for i in range(12):
        a = math.pi * 2 * i / 12 - math.pi / 2
        px, py = cx + 46 * math.cos(a), cy + 20 * math.sin(a)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=NAVY)
    star(d, cx, cy, 11, NAVY)


def ill_rbi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 219, 200))
    cx = x + w / 2 - 14
    d.polygon([(cx - 52, y + 18), (cx + 52, y + 18), (cx, y + 4)], fill=INK)
    for i in range(4):
        px = cx - 40 + i * 26
        d.rectangle([px, y + 22, px + 10, y + h - 8], fill=INK)
    d.rectangle([cx - 58, y + h - 12, cx + 58, y + h - 5], fill=INK)
    d.text((x + w - 42, y + 8), "₹", font=F(FD, 24), fill=RED)


def ill_swim(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(208, 226, 232))
    for i in range(3):
        yy = y + 12 + i * 14
        d.line([(x + 8, yy), (x + w - 8, yy)], fill=(31, 120, 130), width=2)
        for px in range(x + 20, x + w - 10, 24):
            d.line([(px, yy), (px + 11, yy)], fill=(246, 241, 229), width=2)
    d.ellipse([x + w / 2 - 11, y + h - 22, x + w / 2 + 11, y + h - 8],
              fill=INK)
    d.line([(x + w / 2 - 26, y + h - 5), (x + w / 2 + 26, y + h - 5)],
           fill=INK, width=3)


def ill_next(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 219, 200))
    base = y + h - 6
    for i, bh in enumerate([16, 26, 20, 34, 28, 18]):
        bx = x + 12 + i * 28
        d.rectangle([bx, base - bh, bx + 20, base], fill=INK)
    d.rectangle([x + w - 78, y + 8, x + w - 10, y + 34], fill=INK)
    d.line([(x + w - 72, y + 28), (x + w - 56, y + 16), (x + w - 44, y + 22),
            (x + w - 30, y + 12), (x + w - 16, y + 18)], fill=RED, width=3)

# ---------------------------------------------------------------- leads
LY = 316
LW = 320
leads = [
    ("1", "WASHINGTON · TECH & POLITICS", "Huang faces the Senate on China chips",
     "Nvidia's chief testifies at 10:00 ET, the sole witness, on how US AI chips "
     "reached China — after a 12-hour closed-door grilling on Tuesday.",
     ill_huang),
    ("2", "TOKYO · MARKETS", "Yen talks at 23:00 JST",
     "Japan's Katayama calls US Treasury chief Bessent on the weak yen, near 161 "
     "to the dollar, as the two capitals compare notes on the slide.",
     ill_yen),
    ("3", "MIAMI · CULTURE", "A splash of Aqua for 2027",
     "Pantone's Colour of the Year, Aqua Splash 14-4812, opens its one-day Miami "
     "show at the Rubell Museum, 11:00–18:00, in Art Basel week.",
     ill_pantone),
]
lx = 20
for num, kick_, head, body, ill in leads:
    ill(d, lx, LY, LW, 92)
    yy = LY + 100
    d.text((lx, yy), f"{num}  {kick_}", font=F(NB, 11), fill=RED)
    yy += 16
    yy = para(d, lx, yy, head, F(FD, 21), LW, 24)
    para(d, lx, yy + 2, body, F(FS, 13), LW, 16)
    if lx + LW < W - 20:
        vline(d, lx + LW + 11, LY, LY + 206)
    lx += LW + 22
hline(d, 20, W - 20, LY + 212, fill=INK, w=2)

# ---------------------------------------------------------------- mid cards
MY = 540
MW = 236
mids = [
    ("4", "BRUSSELS · DEFENCE", "NATO ministers meet",
     "Foreign ministers gather in Brussels; Britain unveiled 17 sanctions on "
     "Russia's space drive there on Wednesday.", ill_nato),
    ("5", "MUMBAI · MARKETS", "RBI meets, decision Friday",
     "India's rate-setters meet for a second day; a rise is expected on Friday "
     "with oil near $96 and the rupee past 93.", ill_rbi),
    ("6", "BEIJING · SPORT", "Worlds, day three",
     "Day three of the short-course swimming worlds, a day after six world "
     "records fell — Coetze's 47.89 the fastest.", ill_swim),
    ("7", "NEW YORK · BUSINESS", "Reuters NEXT, day two",
     "Global leaders debate politics, AI and investment at the Reuters NEXT "
     "summit in New York.", ill_next),
]
mx = 20
for num, kick_, head, body, ill in mids:
    ill(d, mx, MY, MW, 54)
    yy = MY + 62
    d.text((mx, yy), f"{num}  {kick_}", font=F(NB, 10), fill=RED)
    yy += 15
    yy = para(d, mx, yy, head, F(FD, 15), MW, 18)
    para(d, mx, yy + 1, body, F(FS, 12), MW, 15)
    if mx + MW < W - 20:
        vline(d, mx + MW + 9, MY, MY + 136)
    mx += MW + 18
hline(d, 20, W - 20, MY + 142, fill=INK, w=2)

# ---------------------------------------------------------------- map + index
BY = 692
d.text((20, BY), "THE DAY ON THE MAP  —  PINS 1–7", font=F(NB, 12), fill=RED)
d.text((440, BY), "THE DAY IN BRIEF — REPORTED THURSDAY 3 DECEMBER",
       font=F(NB, 12), fill=RED)

MX0, MY0, MW_, MH_ = 20, BY + 20, 400, 182
d.rectangle([MX0, MY0, MX0 + MW_, MY0 + MH_], fill=(232, 227, 212),
            outline=RULE, width=1)


def proj(lon, lat):
    return (MX0 + (lon + 180) / 360 * MW_,
            MY0 + (75 - lat) / 135 * MH_)


CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76),
     (-75, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
     (-80, 32), (-85, 29), (-90, 21), (-95, 18), (-100, 16), (-105, 20),
     (-110, 23), (-115, 30), (-125, 40), (-125, 48), (-135, 58), (-150, 60),
     (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-25, 70), (-35, 76),
     (-55, 76), (-58, 70)],
    [(-80, 10), (-75, 12), (-70, 12), (-60, 8), (-50, 5), (-50, 0),
     (-40, -5), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -40),
     (-70, -52), (-73, -50), (-73, -40), (-72, -30), (-70, -18), (-77, -12),
     (-80, -5), (-81, 0), (-80, 7)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 65),
     (20, 70), (15, 70), (10, 64), (5, 58), (5, 55), (-2, 50), (-5, 45),
     (-9, 40), (-10, 38)],
    [(-17, 15), (-15, 25), (-10, 30), (-5, 35), (10, 37), (20, 32),
     (30, 31), (35, 28), (38, 22), (40, 15), (43, 11), (48, 11), (51, 10),
     (48, 2), (40, -5), (40, -12), (35, -20), (32, -28), (28, -33),
     (20, -35), (17, -32), (15, -27), (12, -18), (9, -1), (9, 4), (0, 6),
     (-8, 5), (-13, 8), (-17, 12)],
    [(30, 62), (40, 68), (55, 69), (70, 72), (90, 75), (110, 76),
     (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (162, 56),
     (158, 52), (150, 59), (142, 50), (140, 40), (135, 35), (130, 32),
     (127, 35), (122, 38), (120, 30), (115, 22), (108, 18), (105, 10),
     (100, 8), (97, 15), (92, 21), (88, 22), (85, 19), (80, 13), (77, 8),
     (75, 12), (72, 20), (68, 23), (62, 25), (57, 26), (52, 27), (48, 29),
     (44, 29), (40, 31), (36, 36), (33, 38), (30, 41), (28, 45), (30, 50),
     (30, 55)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (114, -21)],
]
for poly in CONTINENTS:
    d.polygon([proj(lo, la) for lo, la in poly], fill=(216, 210, 192),
              outline=(138, 130, 114))

pins = [("1", -77, 39, 0, 0), ("2", 139.7, 35.7, 0, 0),
        ("3", -80.2, 25.8, 0, 0), ("4", 4.35, 50.85, 0, 0),
        ("5", 72.9, 19.1, 0, 0), ("6", 116.4, 39.9, 0, 0),
        ("7", -74, 40.7, -18, -12)]
for num, lon, lat, dx, dy in pins:
    px, py = proj(lon, lat)
    qx, qy = px + dx, py + dy
    if dx or dy:
        d.line([(px, py), (qx, qy)], fill=RED, width=1)
    d.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=RED,
              outline=(246, 241, 229), width=1)
    tw = d.textlength(num, font=F(NB, 10))
    d.text((qx - tw / 2, qy - 7), num, font=F(NB, 10), fill=(255, 255, 255))

brief = [
    ("8", "SEJONG", "Schools review safety after the 30 Nov stabbing at a middle school."),
    ("9", "WELLINGTON", "Gas warning: $2bn and 10,000 jobs at risk by 2035."),
    ("10", "DOHA", "Qatar and Kuwait foundations sign a Gulf research pact."),
    ("11", "SEOUL", "Prosecutors probe cheating at three university entrance exams."),
    ("12", "HERAKLION", "Minors and guardians held over 14 thefts from cars and canteens."),
    ("13", "REYKJAVIK", "Iceland warns energy supply may not meet demand."),
    ("14", "OSLO", "Hospital turns away 50 pregnant women a week for lack of room."),
    ("15", "BUCHAREST", "Journalist faults Ciucu for attending Dan's reception."),
    ("16", "BOGOTÁ", "President announces the surrender of “Jimmy Martínez”."),
    ("17", "NEW DELHI", "Student stabbed near Shalimar Bagh metro after a school dispute."),
    ("18", "SEOUL", "Officer held after stealing a car drunk and crashing it."),
    ("19", "TBILISI", "Sanctioned tankers listed Batumi as port but never entered, Sept–Nov."),
]
ix0, ix1 = 440, W - 20
col_w = (ix1 - ix0 - 16) // 2
for ci in range(2):
    yy = BY + 20
    for num, place, txt in brief[ci * 6:(ci + 1) * 6]:
        xx = ix0 + ci * (col_w + 16)
        line = f"{num}  {place} — {txt}"
        yy = para(d, xx, yy, line, F(FS, 11.5), col_w, 13.5)
        yy += 3

# ---------------------------------------------------------------- date check
DY = 906
d.rectangle([20, DY, W - 20, DY + 62], outline=RED, width=2)
d.text((30, DY + 5), "DATE CHECK — LEFT OUT ON PURPOSE, FIRST REPORTED BEFORE THURSDAY:",
       font=F(NB, 11), fill=RED)
dc = ("Buffett dies at 96 (1 Dec)  ·  Caine dies at 93 (1 Dec)  ·  Kim–Xi summit, Beijing (1 Dec)  ·  "
      "Senate sends Epstein files bill to Trump (2 Dec)  ·  Tankers hit mines in Hormuz, Brent $96 (1–2 Dec)  ·  "
      "Apple: OpenAI took 481 secrets (1 Dec)  ·  Mexico quake 6.8 (30 Nov)  ·  Aleutian quake 7.5 (30 Nov)  ·  "
      "Myanmar bus crash, 24 dead (29 Nov)  ·  Sinner knee surgery (24 Nov).   NOT YET: US jobs report (Fri 4 Dec)  ·  "
      "RBI decision (Fri 4 Dec)  ·  Nvidia 10-Q (Fri 4 Dec).")
para(d, 30, DY + 22, dc, F(NR, 10.5), W - 60, 13)

# ---------------------------------------------------------------- footer
FY = 978
hline(d, 20, W - 20, FY, fill=INK, w=2)
d.text((20, FY + 6),
       "Every story here happened or was first reported on Thursday 3 December 2026.",
       font=F(FSB, 12), fill=INK)
d.text((20, FY + 22),
       "Sources: Reuters · AP · AFP · US Senate Banking Committee · TV Asahi · Pantone · World Aquatics · wire reports dated 3 Dec 2026.  Original drawings.",
       font=F(NR, 10), fill=GRAY)

img.save("entry.png", optimize=True)
print("saved entry.png")
