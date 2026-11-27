#!/usr/bin/env python3
"""Draw a 1024x1024 editorial poster summing up the world news of
Friday 27 November 2026. Deterministic: no network, no randomness.
Saves image.png beside this file.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "image.png")

CREAM = (247, 243, 233)
INK = (24, 24, 24)
GREY = (105, 102, 95)
RED = (190, 30, 35)
NAVY = (27, 42, 74)
NAVY_LIGHT = (52, 74, 116)
GOLD = (214, 164, 32)
GREEN = (28, 110, 62)
TEAL = (16, 105, 115)
CARD = (255, 253, 248)
NUMBG = (250, 238, 199)

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------------- icons (drawn shapes inside a circle) ----------------

def icon_missile(d, cx, cy, r, col):
    ang = -50
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    L, wd = r * 1.25, r * 0.46
    nose = (cx + ux * L / 2, cy + uy * L / 2)
    tail = (cx - ux * L / 2, cy - uy * L / 2)
    body = [
        (nose[0] + px * wd * 0.35, nose[1] + py * wd * 0.35),
        (tail[0] + px * wd / 2, tail[1] + py * wd / 2),
        (tail[0] - px * wd / 2, tail[1] - py * wd / 2),
        (nose[0] - px * wd * 0.35, nose[1] - py * wd * 0.35),
    ]
    d.polygon(body, fill=col)
    d.ellipse([nose[0] - 5, nose[1] - 5, nose[0] + 5, nose[1] + 5], fill=col)
    for s in (1, -1):
        fin = [
            (tail[0] + px * wd / 2 * s, tail[1] + py * wd / 2 * s),
            (tail[0] - ux * r * 0.38 + px * wd * 1.3 * s,
             tail[1] - uy * r * 0.38 + py * wd * 1.3 * s),
            (tail[0] - ux * r * 0.34, tail[1] - uy * r * 0.34),
        ]
        d.polygon(fin, fill=col)
    fl = [
        (tail[0] + px * wd * 0.32, tail[1] + py * wd * 0.32),
        (tail[0] - ux * r * 0.6, tail[1] - uy * r * 0.6),
        (tail[0] - px * wd * 0.32, tail[1] - py * wd * 0.32),
    ]
    d.polygon(fl, fill=(230, 90, 30))


def icon_barrel(d, cx, cy, r, col):
    bw, bh = r * 0.95, r * 1.25
    x0, y0, x1, y1 = cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, outline=col, width=4)
    for frac in (0.22, 0.5, 0.78):
        yy = y0 + bh * frac
        d.line([x0 + 3, yy, x1 - 3, yy], fill=col, width=3)
    ax, ay = cx + bw * 0.62, cy - bh * 0.52
    d.line([ax - r * 0.3, ay + r * 0.3, ax + r * 0.18, ay - r * 0.18], fill=RED, width=4)
    d.polygon([(ax + r * 0.30, ay - r * 0.30), (ax - r * 0.02, ay - r * 0.26),
               (ax + r * 0.26, ay + r * 0.02)], fill=RED)


def icon_ballot(d, cx, cy, r, col):
    bw, bh = r * 1.15, r * 0.95
    x0, y0 = cx - bw / 2, cy - bh / 2 + r * 0.18
    x1, y1 = cx + bw / 2, cy + bh / 2 + r * 0.18
    d.rounded_rectangle([x0, y0, x1, y1], radius=5, outline=col, width=4)
    d.line([x0 + bw * 0.28, y0, x1 - bw * 0.28, y0], fill=col, width=4)
    pw = bw * 0.52
    px0, py0 = cx - pw / 2, cy - bh / 2 - r * 0.42
    px1, py1 = cx + pw / 2, y0 + 4
    d.rectangle([px0, py0, px1, py1], fill=(255, 255, 255), outline=col, width=3)
    d.line([cx - r * 0.22, (py0 + py1) / 2, cx - r * 0.04, (py0 + py1) / 2 + r * 0.2],
           fill=RED, width=4)
    d.line([cx - r * 0.04, (py0 + py1) / 2 + r * 0.2, cx + r * 0.26, (py0 + py1) / 2 - r * 0.22],
           fill=RED, width=4)


def icon_chip(d, cx, cy, r, col):
    s = r * 0.95
    x0, y0, x1, y1 = cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, outline=col, width=4)
    d.rounded_rectangle([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22],
                        radius=2, fill=col)
    for i in range(3):
        off = -s * 0.3 + i * s * 0.3
        d.line([cx + off, y0, cx + off, y0 - r * 0.28], fill=col, width=4)
        d.line([cx + off, y1, cx + off, y1 + r * 0.28], fill=col, width=4)
        d.line([x0, cy + off, x0 - r * 0.28, cy + off], fill=col, width=4)
        d.line([x1, cy + off, x1 + r * 0.28, cy + off], fill=col, width=4)


def icon_bolt(d, cx, cy, r, col):
    d.ellipse([cx - r * 0.62, cy - r * 0.55, cx - r * 0.02, cy - r * 0.05], fill=col)
    d.ellipse([cx - r * 0.28, cy - r * 0.72, cx + r * 0.34, cy - r * 0.08], fill=col)
    d.ellipse([cx + r * 0.05, cy - r * 0.55, cx + r * 0.62, cy - r * 0.05], fill=col)
    d.rectangle([cx - r * 0.5, cy - r * 0.35, cx + r * 0.5, cy - r * 0.08], fill=col)
    bolt = [
        (cx + r * 0.12, cy - r * 0.05),
        (cx - r * 0.28, cy + r * 0.42),
        (cx + r * 0.02, cy + r * 0.42),
        (cx - r * 0.14, cy + r * 0.85),
        (cx + r * 0.34, cy + r * 0.28),
        (cx + r * 0.04, cy + r * 0.28),
    ]
    d.polygon(bolt, fill=(240, 170, 20))


def icon_cricket(d, cx, cy, r, col):
    # bat: blade + handle, diagonal from bottom-left to top-right
    ang = math.radians(-55)
    ux, uy = math.cos(ang), math.sin(ang)
    px, py = -uy, ux
    base = (cx - ux * r * 0.55, cy - uy * r * 0.55)
    shoulder = (cx + ux * r * 0.18, cy + uy * r * 0.18)
    bw = r * 0.30
    blade = [
        (base[0] + px * bw / 2, base[1] + py * bw / 2),
        (shoulder[0] + px * bw / 2, shoulder[1] + py * bw / 2),
        (shoulder[0] - px * bw / 2, shoulder[1] - py * bw / 2),
        (base[0] - px * bw / 2, base[1] - py * bw / 2),
    ]
    d.polygon(blade, fill=col)
    top = (cx + ux * r * 0.72, cy + uy * r * 0.72)
    d.line([shoulder, top], fill=col, width=6)
    # ball
    bx, by, br = cx + r * 0.48, cy + r * 0.58, r * 0.20
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=RED)
    d.arc([bx - br, by - br, bx + br, by + br], start=200, end=340,
          fill=(255, 255, 255), width=2)


# ---------------- poster ----------------

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 36

    d.rectangle([0, 0, W, 10], fill=INK)

    f_mast = font(SERIF_BLACK, 60)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 22), title, font=f_mast, fill=INK)

    f_date = font(SANS_BOLD, 44)
    date = "Friday 27 November 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 94), date, font=f_date, fill=RED)

    d.line([M, 154, W - M, 154], fill=INK, width=3)
    d.line([M, 161, W - M, 161], fill=INK, width=1)

    f_strap = font(SANS, 20)
    strap = "Six stories that made the day  •  World  •  Markets  •  Tech  •  Sport"
    sw = d.textlength(strap, font=f_strap)
    d.text(((W - sw) / 2, 170), strap, font=f_strap, fill=GREY)

    # Lead story
    lead_y0, lead_y1 = 204, 420
    d.rectangle([M, lead_y0, W - M, lead_y0 + 8], fill=RED)
    d.rectangle([M, lead_y0 + 8, W - M, lead_y1], fill=NAVY)
    f_kick = font(SANS_BOLD, 19)
    d.text((M + 22, lead_y0 + 20), "ASIA  •  LEAD STORY", font=f_kick, fill=(245, 200, 90))
    f_lead_h = font(SERIF_BOLD, 48)
    d.multiline_text((M + 22, lead_y0 + 46), "Kim orders bigger\nnuclear arsenal",
                     font=f_lead_h, fill=(255, 255, 255), spacing=2)
    f_lead_s = font(SANS, 20)
    lead_sub = ("North Korea vows to expand its nuclear programme "
                "despite Trump's diplomatic overture.")
    lines = wrap(d, lead_sub, f_lead_s, 610)
    draw_lines(d, M + 22, lead_y0 + 162, lines, f_lead_s, (205, 214, 232), 25)
    ccx, ccy, cr = W - M - 105, (lead_y0 + lead_y1) / 2 + 6, 78
    d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], outline=(255, 255, 255), width=3)
    icon_missile(d, ccx, ccy, 52, (255, 255, 255))

    stories = [
        ("MARKETS • ENERGY", RED, icon_barrel,
         "Brent nears $97 on Hormuz attacks",
         "Tanker strikes and Saudi refinery hits lift oil to a month high; first weekly gain in four."),
        ("POLITICS • NEW ZEALAND", NAVY, icon_ballot,
         "New Zealand coalition loses majority",
         "Final count leaves PM Luxon one seat short, reliant on the centrist Opportunity Party."),
        ("TECH • NVIDIA", TEAL, icon_chip,
         "Trump backs Huang's Nvidia return",
         "President defends Jensen Huang's second stint as CEO, insists he is no security threat."),
        ("WEATHER • UNITED STATES", NAVY_LIGHT, icon_bolt,
         "Storm blacks out 724,000 at Thanksgiving",
         "Nearly 400 US flights cancelled and 2,000 delayed as the storm hits the East."),
        ("SPORT • CRICKET", GREEN, icon_cricket,
         "Latham fifty lifts New Zealand",
         "Skipper's half-century on day one of the second Test against India at Hagley Oval."),
    ]

    grid_y0 = 436
    gap = 16
    card_w = (W - 2 * M - gap) / 2
    card_h = 150
    f_card_k = font(SANS_BOLD, 16)
    f_card_h = font(SANS_BOLD, 25)
    f_card_s = font(SANS, 18)

    positions = []
    for row in range(3):
        for col in range(2):
            x = M + col * (card_w + gap)
            y = grid_y0 + row * (card_h + gap)
            positions.append((x, y))

    for i, (kicker, accent, icon, head, sub) in enumerate(stories):
        x, y = positions[i]
        d.rectangle([x, y, x + card_w, y + card_h], fill=CARD, outline=INK, width=2)
        d.rectangle([x, y, x + card_w, y + 7], fill=accent)
        icx, icy, ir = x + 50, y + card_h / 2 + 4, 33
        d.ellipse([icx - ir, icy - ir, icx + ir, icy + ir], outline=accent, width=3)
        icon(d, icx, icy, 23, accent)
        tx = x + 96
        d.text((tx, y + 14), kicker, font=f_card_k, fill=accent)
        hlines = wrap(d, head, f_card_h, card_w - 112)[:2]
        yy = draw_lines(d, tx, y + 36, hlines, f_card_h, INK, 29)
        slines = wrap(d, sub, f_card_s, card_w - 112)[:2]
        draw_lines(d, tx, yy + 3, slines, f_card_s, GREY, 22)

    # Day in numbers cell
    x, y = positions[5]
    d.rectangle([x, y, x + card_w, y + card_h], fill=NUMBG, outline=INK, width=2)
    d.rectangle([x, y, x + card_w, y + 7], fill=GOLD)
    d.text((x + 20, y + 14), "THE DAY IN NUMBERS", font=f_card_k, fill=(140, 105, 10))
    nums = [
        ("$96.57", "Brent settle, highest since Nov 6"),
        ("724,000", "US homes without power"),
        ("400", "flights cancelled in the storm"),
    ]
    f_num = font(SANS_BOLD, 28)
    f_num_s = font(SANS, 17)
    yy = y + 42
    for num, label in nums:
        d.text((x + 20, yy), num, font=f_num, fill=INK)
        d.text((x + 168, yy + 7), label, font=f_num_s, fill=GREY)
        yy += 33

    fy = grid_y0 + 3 * card_h + 2 * gap + 12
    d.line([M, fy, W - M, fy], fill=INK, width=2)
    f_foot = font(SANS_BOLD, 20)
    foot = "Friday 27 November 2026  •  The World in One Day"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, fy + 9), foot, font=f_foot, fill=INK)
    f_src = font(SANS, 16)
    src = "Sources: Reuters, NDTV, Economic Times, Qatar Tribune — reported 27 November 2026"
    sww = d.textlength(src, font=f_src)
    d.text(((W - sww) / 2, fy + 36), src, font=f_src, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
