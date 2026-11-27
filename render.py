#!/usr/bin/env python3
"""Paint THE WORLD TODAY — a one-page newspaper front page for
Friday 27 November 2026. Build-time painter: run me once and I write
entry.png next to this file. Pillow only; the output is deterministic.
Pass 2: revised draft — wrapped lead headline, trimmed deck/body/shorts,
rocket panel shortened, middle row moved down (see render-notes.md).
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (20, 20, 20)
RED = (163, 18, 18)
BLUE = (28, 63, 110)
GREY = (110, 108, 100)
SKY = (16, 42, 84)
GOLD = (214, 164, 32)
ORANGE = (214, 96, 24)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, fill=INK, leading=None):
    """Draw a wrapped paragraph; returns the y just below the last line."""
    leading = leading or int(fnt.size * 1.35)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_rocket(draw, x, y, w, h):
    """A small stylised rocket climbing through stars, in a sky panel."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    # stars
    for sx, sy, r in [(0.12, 0.15, 3), (0.85, 0.10, 2), (0.70, 0.28, 3),
                      (0.20, 0.42, 2), (0.90, 0.55, 3), (0.08, 0.70, 2),
                      (0.55, 0.08, 2), (0.38, 0.60, 2)]:
        cx, cy = x + w * sx, y + h * sy
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    cx = x + w * 0.5
    top = y + h * 0.16
    bot = y + h * 0.72
    bw = w * 0.16
    # flame
    draw.polygon([(cx - bw * 0.45, bot + 6), (cx + bw * 0.45, bot + 6),
                  (cx, bot + h * 0.20)], fill=ORANGE)
    draw.polygon([(cx - bw * 0.25, bot + 6), (cx + bw * 0.25, bot + 6),
                  (cx, bot + h * 0.13)], fill=GOLD)
    # fins
    draw.polygon([(cx - bw, bot - 4), (cx - bw, bot - h * 0.16),
                  (cx - bw * 1.9, bot + 2)], fill=RED)
    draw.polygon([(cx + bw, bot - 4), (cx + bw, bot - h * 0.16),
                  (cx + bw * 1.9, bot + 2)], fill=RED)
    # body
    draw.rectangle([cx - bw, top + h * 0.10, cx + bw, bot], fill=(240, 240, 235))
    draw.polygon([(cx - bw, top + h * 0.10), (cx + bw, top + h * 0.10),
                  (cx, top)], fill=RED)
    # window
    wy = top + h * 0.30
    draw.ellipse([cx - bw * 0.45, wy, cx + bw * 0.45, wy + bw * 0.9],
                 fill=SKY, outline=(200, 200, 200), width=2)
    # ground
    draw.line([(x + 12, y + h - 10), (x + w - 12, y + h - 10)],
              fill=(255, 255, 255), width=2)


def draw_flame(draw, x, y, s):
    """A small flame mark, s = height in px."""
    draw.polygon([(x, y + s), (x + s * 0.28, y + s * 0.45),
                  (x + s * 0.18, y + s * 0.62), (x + s * 0.50, y),
                  (x + s * 0.62, y + s * 0.38), (x + s * 0.82, y + s * 0.30),
                  (x + s, y + s)], fill=ORANGE)


def draw_eu_stars(draw, x, y, s):
    """A ring of twelve small gold stars on a blue disc."""
    import math
    draw.ellipse([x, y, x + s, y + s], fill=BLUE)
    cx, cy, r = x + s / 2, y + s / 2, s * 0.36
    for i in range(12):
        a = math.pi * 2 * i / 12 - math.pi / 2
        px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        draw.ellipse([px - 2.5, py - 2.5, px + 2.5, py + 2.5], fill=GOLD)


def draw_percent(draw, x, y, s):
    """A big red per-cent mark for the tariff story."""
    draw.ellipse([x, y, x + s, y + s], outline=RED, width=4)
    draw.text((x + s * 0.18, y + s * 0.14), "%", font=SERIF_B(int(s * 0.62)),
              fill=RED)


def paint():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36                      # side margin
    right = W - mx

    # ---- masthead ----
    title = "THE WORLD TODAY"
    tf = SERIF_B(84)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 26), title, font=tf, fill=INK)
    rule(d, mx, right, 128, 3)
    rule(d, mx, right, 134, 1)
    dl = SANS_B(21)
    d.text((mx, 144), "FRIDAY, 27 NOVEMBER 2026", font=dl, fill=INK)
    tag = "THE WORLD IN ONE PAGE"
    d.text((right - d.textlength(tag, font=dl), 144), tag, font=dl, fill=RED)

    # ---- lead story ----
    y = 182
    d.text((mx, y), "AMERICA  ·  SPACE  ·  AN $18 BILLION GIVEAWAY",
           font=SANS_B(19), fill=RED)
    y += 30
    head = SERIF_B(54)
    for line in wrap(d, "TWO SHARES FOR EVERY CHILD", head, 580):
        d.text((mx, y), line, font=head, fill=INK)
        y += 58
    y += 6
    deck = ("Musk pledges a SpaceX share from the company and one of his "
            "own to every American child — and one more every year.")
    y = para(d, mx, y, 580, deck, SERIF(19), leading=26) + 6
    body = ("SpaceX shares closed at $127.44, valuing the gift at nearly "
            "$18 billion. The company share lands next month; Musk's own "
            "follows when his lock-up ends in June.")
    y = para(d, mx, y, 580, body, SERIF(18), leading=25)
    # rocket panel, right of the lead text
    px, py, pw, ph = 640, 182, 312, 250
    draw_rocket(d, px, py, pw, ph)
    d.text((px, py + ph + 8), "One share per child, matched by Musk.",
           font=SANS(15), fill=GREY)

    rule(d, mx, right, 500, 2)

    # ---- three stories across ----
    col_w = (right - mx - 2 * 24) // 3
    stories = [
        ("TRADE", "25% TARIFF LOOMS OVER INDIA",
         "Washington proposes 25% duties on Indian goods after a "
         "Section 301 probe — 17% if a deal is struck.",
         "percent"),
        ("EUROPE", "EU SPLIT OVER $49BN LOAN TO KYIV",
         "Leaders in Brussels fail to agree the bloc's budget and a "
         "$49bn loan for Ukraine.",
         "stars"),
        ("EGYPT", "31 KILLED IN CAIRO TANKER FIRE",
         "A fuel tanker crashes on the capital's Ring Road and sets cars "
         "alight, killing 31 and injuring 21.",
         "flame"),
    ]
    y0 = 520
    for i, (kick, head_txt, body_txt, icon) in enumerate(stories):
        cx = mx + i * (col_w + 24)
        if icon == "percent":
            draw_percent(d, cx, y0, 44)
        elif icon == "stars":
            draw_eu_stars(d, cx, y0, 44)
        else:
            draw_flame(d, cx, y0 + 4, 40)
        d.text((cx + 56, y0 + 6), kick, font=SANS_B(18), fill=RED)
        d.text((cx + 56, y0 + 28), "27 NOV", font=SANS(15), fill=GREY)
        hy = y0 + 56
        hy = para(d, cx, hy, col_w, head_txt, SERIF_B(24), leading=29)
        hy = para(d, cx, hy + 4, col_w, body_txt, SERIF(16), leading=23)
        if i < 2:
            d.line([(cx + col_w + 12, y0), (cx + col_w + 12, 740)],
                   fill=(200, 196, 184), width=1)

    rule(d, mx, right, 748, 2)

    # ---- three short items ----
    shorts = [
        ("BANGKOK", "Bangkok refinery blast",
         "Nine hurt in a fire at Bangchak's Phra Khanong refinery; all "
         "units shut."),
        ("LONDON", "Migration at a 30-year low",
         "Net migration falls to 77,000 — the lowest since 1997 outside "
         "Covid."),
        ("SPACE", "First foreigner aboard Tiangong",
         "Shenzhou-24 takes Pakistan's Zeeshan Ali to China's space "
         "station."),
    ]
    y0 = 768
    for i, (kick, head_txt, body_txt) in enumerate(shorts):
        cx = mx + i * (col_w + 24)
        d.text((cx, y0), kick, font=SANS_B(17), fill=RED)
        hy = para(d, cx, y0 + 26, col_w, head_txt, SERIF_B(20), leading=24)
        para(d, cx, hy + 2, col_w, body_txt, SERIF(15), leading=21)

    # ---- ticker ----
    ty = 906
    d.rectangle([mx, ty, right, ty + 44], fill=INK)
    tick = ("ALSO TODAY   ·   Kim vows a bigger nuclear arsenal   ·   Court "
            "throws out the report behind the Ramaphosa impeachment push   ·   "
            "Ebola in DR Congo passes 12,000 cases")
    tf2 = SANS_B(17)
    while d.textlength(tick, font=tf2) > (right - mx - 24):
        tf2 = SANS_B(tf2.size - 1)
    d.text((mx + 12, ty + 12), tick, font=tf2, fill=(248, 244, 232))

    # ---- footer ----
    foot = "Sources: Reuters · AP · BBC · CNN · CNA · Dawn · ONS — Friday 27 November 2026"
    ff = SANS(14)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 966), foot, font=ff,
           fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    return out


if __name__ == "__main__":
    print(paint())
