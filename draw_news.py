#!/usr/bin/env python3
"""Render 'The World in One Picture' - Sunday 6 December 2026.

Draws a one-page newspaper infographic (1024x1024 PNG) summing up the
day's world news: six verified stories, each with its own drawn pictogram.
Pure Pillow + DejaVu fonts; run:  python3 draw_news.py  -> entry.png
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (22, 22, 22)
SOFT_INK = (58, 58, 58)
GREY = (110, 108, 100)
RED = (166, 30, 34)
NAVY = (22, 50, 79)
NAVY_DARK = (16, 38, 60)
GOLD = (192, 138, 44)
CARD = (255, 253, 247)
BAND = (220, 231, 238)
TEAL = (18, 110, 105)
ORANGE = (214, 92, 24)
LINE = (201, 194, 178)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- icons
def icon_scales(d, cx, cy, s, color):
    """Scales of justice, centred at (cx, cy), size s."""
    d.line([(cx, cy - s), (cx, cy + s)], fill=color, width=max(3, s // 12))
    d.line([(cx - s, cy - s * 0.55), (cx + s, cy - s * 0.55)],
           fill=color, width=max(3, s // 12))
    d.ellipse([cx - s // 6, cy - s - s // 6, cx + s // 6, cy - s + s // 6],
              fill=color)
    for sx in (-1, 1):
        px = cx + sx * s
        d.line([(px, cy - s * 0.55), (px - s // 2, cy + s * 0.15)],
               fill=color, width=max(2, s // 16))
        d.line([(px, cy - s * 0.55), (px + s // 2, cy + s * 0.15)],
               fill=color, width=max(2, s // 16))
        d.polygon([(px - s // 2, cy + s * 0.15), (px + s // 2, cy + s * 0.15),
                   (px, cy + s * 0.75)], fill=color)


def icon_flame(d, cx, cy, s, c1, c2):
    d.polygon([(cx, cy - s), (cx + s * 0.62, cy - s * 0.05),
               (cx + s * 0.45, cy + s * 0.55), (cx + s * 0.18, cy + s * 0.9),
               (cx - s * 0.18, cy + s * 0.9), (cx - s * 0.45, cy + s * 0.55),
               (cx - s * 0.62, cy - s * 0.05)], fill=c1)
    d.polygon([(cx, cy - s * 0.35), (cx + s * 0.34, cy + s * 0.1),
               (cx + s * 0.22, cy + s * 0.62), (cx - s * 0.22, cy + s * 0.62),
               (cx - s * 0.34, cy + s * 0.1)], fill=c2)


def icon_mountain(d, cx, cy, s, color, accent):
    d.polygon([(cx - s, cy + s * 0.8), (cx - s * 0.1, cy - s),
               (cx + s * 0.35, cy - s * 0.25), (cx + s * 0.7, cy - s * 0.7),
               (cx + s, cy + s * 0.8)], fill=color)
    d.polygon([(cx - s * 0.1, cy - s), (cx + s * 0.12, cy - s * 0.62),
               (cx + s * 0.3, cy - s * 0.72), (cx + s * 0.05, cy - s * 0.4)],
              fill=(255, 253, 247))
    d.line([(cx - s * 0.9, cy - s * 0.55), (cx + s * 0.75, cy + s * 0.75)],
           fill=accent, width=max(3, s // 10))
    d.line([(cx - s * 0.9, cy + s * 0.55), (cx - s * 0.35, cy - s * 0.15)],
           fill=accent, width=max(3, s // 10))


def icon_jet(d, cx, cy, s, color):
    d.polygon([(cx - s, cy + s * 0.28), (cx + s * 0.15, cy - s * 0.1),
               (cx + s, cy - s * 0.55), (cx + s * 0.72, cy + s * 0.1),
               (cx + s * 0.85, cy + s * 0.55), (cx + s * 0.2, cy + s * 0.42),
               (cx - s * 0.45, cy + s * 0.62)], fill=color)
    d.polygon([(cx + s * 0.1, cy - s * 0.1), (cx + s * 0.45, cy - s * 0.75),
               (cx + s * 0.62, cy - s * 0.05)], fill=color)


def icon_shield(d, cx, cy, s, color, accent):
    d.polygon([(cx, cy - s), (cx + s * 0.85, cy - s * 0.55),
               (cx + s * 0.8, cy + s * 0.15), (cx, cy + s),
               (cx - s * 0.8, cy + s * 0.15), (cx - s * 0.85, cy - s * 0.55)],
              fill=color)
    d.line([(cx - s * 0.38, cy), (cx - s * 0.08, cy + s * 0.32),
            (cx + s * 0.45, cy - s * 0.32)], fill=accent,
           width=max(3, s // 9))


def icon_rain(d, cx, cy, s, color, accent):
    d.ellipse([cx - s, cy - s * 0.55, cx - s * 0.1, cy + s * 0.35],
              fill=color)
    d.ellipse([cx - s * 0.45, cy - s * 0.95, cx + s * 0.55, cy + s * 0.2],
              fill=color)
    d.ellipse([cx + s * 0.1, cy - s * 0.55, cx + s, cy + s * 0.35],
              fill=color)
    d.rectangle([cx - s, cy - s * 0.1, cx + s, cy + s * 0.35], fill=color)
    for i, dx in enumerate((-0.6, 0.0, 0.6)):
        x0 = cx + dx * s
        d.line([(x0, cy + s * 0.55), (x0 - s * 0.18, cy + s * 0.95)],
               fill=accent, width=max(3, s // 11))


# ---------------------------------------------------------------- cards
def story_card(d, box, kicker, kcolor, headline, body, icon_fn):
    x, y, w, h = box
    pad = 20
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2)
    d.rectangle([x, y, x + w, y + 7], fill=kcolor)
    d.text((x + pad, y + 18), kicker, font=font(SANS_B, 14), fill=kcolor)
    icon_fn(d, x + w - pad - 26, y + 52, 26)
    hl = wrap(d, headline, font(SANS_B, 23), w - 2 * pad - 66)
    yy = draw_lines(d, hl[:2], x + pad, y + 44, font(SANS_B, 23), INK, 28)
    bl = wrap(d, body, font(SANS, 16), w - 2 * pad)
    draw_lines(d, bl[:3], x + pad, yy + 6, font(SANS, 16), SOFT_INK, 21)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30  # side margin

    # ---- masthead ------------------------------------------------------
    title = "THE WORLD IN ONE PICTURE"
    tf = font(SERIF, 52)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 30), title, font=tf, fill=INK)
    d.rectangle([mx, 104, W - mx, 108], fill=RED)
    d.rectangle([mx, 112, W - mx, 114], fill=INK)
    date_f = font(SANS_B, 21)
    d.text((mx, 124), "SUNDAY, 6 DECEMBER 2026", font=date_f, fill=RED)
    right = "SIX STORIES  ·  ONE DAY"
    d.text((W - mx - d.textlength(right, font=date_f), 124), right,
           font=date_f, fill=INK)

    # ---- hero: Fort Hood execution ------------------------------------
    hx, hy, hw, hh = mx, 158, W - 2 * mx, 258
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=NAVY, outline=INK, width=2)
    d.rectangle([hx, hy, hx + 10, hy + hh], fill=GOLD)
    icon_scales(d, hx + 78, hy + hh // 2 + 6, 52, GOLD)
    d.line([(hx + 152, hy + 24), (hx + 152, hy + hh - 24)],
           fill=(120, 150, 180), width=2)
    tx = hx + 176
    d.text((tx, hy + 22), "UNITED STATES  —  FORT HOOD, TEXAS",
           font=font(SANS_B, 15), fill=GOLD)
    hero_hl = wrap(d, "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD",
                   font(SERIF, 37), hw - (tx - hx) - 28)
    yy = draw_lines(d, hero_hl[:2], tx, hy + 50, font(SERIF, 37),
                    (255, 253, 247), 44)
    hero_body = ("Former Army Maj. Nidal Hasan, who killed 13 people in "
                 "2009, is put to death — the US military's first "
                 "firing-squad execution since 1961.")
    bl = wrap(d, hero_body, font(SANS, 19), hw - (tx - hx) - 28)
    draw_lines(d, bl[:3], tx, yy + 8, font(SANS, 19), (214, 224, 234), 25)

    # ---- grid of four --------------------------------------------------
    gy = 432
    gw = (W - 2 * mx - 16) // 2
    gh = 176
    cards = [
        ((mx, gy, gw, gh), "CHINA", RED,
         "Tunnel blaze kills 26 in Fujian",
         "A truck catches fire inside an expressway tunnel in eastern "
         "China, trapping vehicles and passengers.",
         lambda dd, cx, cy, s: icon_flame(dd, cx, cy, s, ORANGE, GOLD)),
        ((mx + gw + 16, gy, gw, gh), "PAKISTAN", TEAL,
         "Militants storm gold mine; 8 killed",
         "Gunmen hit Barrick's Reko Diq site in Balochistan, killing "
         "eight — three of them foreigners — and seizing hostages.",
         lambda dd, cx, cy, s: icon_mountain(dd, cx, cy, s, TEAL, GOLD)),
        ((mx, gy + gh + 16, gw, gh), "THE GULF  —  US–IRAN TENSIONS", NAVY,
         "US F-16 down near Hormuz; pilot rescued",
         "The jet goes down near the Strait of Hormuz; an unmanned boat "
         "pulls the pilot to safety as tensions run high.",
         lambda dd, cx, cy, s: icon_jet(dd, cx, cy, s, NAVY)),
        ((mx + gw + 16, gy + gh + 16, gw, gh), "UKRAINE", RED,
         "600,000 Russian troops killed, MI6 chief says",
         "Britain's spy chief puts Russia's dead in Ukraine above "
         "600,000 — and warns AI risks could prove catastrophic.",
         lambda dd, cx, cy, s: icon_shield(dd, cx, cy, s, RED, (255, 253, 247))),
    ]
    for box, kicker, kc, hl, body, icon in cards:
        story_card(d, box, kicker, kc, hl, body, icon)

    # ---- bottom band: Gaza --------------------------------------------
    bx, by, bw, bh = mx, 812, W - 2 * mx, 112
    d.rectangle([bx, by, bx + bw, by + bh], fill=BAND, outline=INK, width=2)
    d.rectangle([bx, by, bx + 10, by + bh], fill=NAVY)
    icon_rain(d, bx + 62, by + 42, 26, NAVY, (70, 130, 180))
    d.line([(bx + 116, by + 16), (bx + 116, by + bh - 16)],
           fill=(140, 165, 185), width=2)
    tx = bx + 134
    d.text((tx, by + 14), "GAZA  —  WINTER STORMS",
           font=font(SANS_B, 15), fill=NAVY)
    gaza_hl = "Storms flood Gaza's tent camps"
    d.text((tx, by + 36), gaza_hl, font=font(SERIF, 26), fill=INK)
    gaza_body = ("Heavy rain swamps camps sheltering 1.4 million displaced "
                 "Palestinians — over 220,000 people affected, 103,000 "
                 "tents damaged.")
    bl = wrap(d, gaza_body, font(SANS, 16), bw - (tx - bx) - 24)
    draw_lines(d, bl[:2], tx, by + 68, font(SANS, 16), SOFT_INK, 20)

    # ---- ticker --------------------------------------------------------
    ty = 940
    d.rectangle([mx, ty, W - mx, ty + 34], fill=INK)
    pre = "ALSO TODAY:   "
    items = ("Nvidia delays filing  •  Bitcoin below $41,000  •  Waltz "
             "named press secretary  •  Bolton jailed 6 months")
    tf2 = font(SANS_B, 14)
    tf3 = font(SANS, 14)
    d.text((mx + 12, ty + 9), pre, font=tf2, fill=GOLD)
    px = mx + 12 + d.textlength(pre, font=tf2)
    d.text((px, ty + 9), items, font=tf3, fill=(255, 253, 247))

    # ---- footer --------------------------------------------------------
    foot = "Sources: AP  ·  Reuters  ·  BBC  ·  Al Jazeera     |     Events reported Sunday 6 December 2026"
    ff = font(SANS, 13)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 988), foot,
           font=ff, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
