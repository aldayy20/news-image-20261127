#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news poster (1024x1024 PNG).

Run:  python3 render.py            -> writes entry.png beside this file
Needs only Pillow and the DejaVu fonts that ship with most Linux systems.
The graded entrypoint is main.ts, which copies the finished entry.png
into $MAKEFUN_OUTPUT_DIR/entry.png. This script stays in the repo so
the picture can be regenerated from source at any time.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (185, 28, 28)
DARKRED = (127, 29, 29)
BLUE = (29, 78, 216)
NAVY = (30, 58, 138)
TEAL = (13, 116, 128)
AMBER = (180, 83, 9)
GREEN = (21, 101, 52)
GREY = (87, 83, 78)
LIGHT = (255, 255, 255)
PANEL = (255, 255, 255)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def kicker(draw, x, y, label, colour):
    f = font(FB, 21)
    w = int(draw.textlength(label, font=f)) + 22
    draw.rounded_rectangle([x, y, x + w, y + 32], radius=4, fill=colour)
    draw.text((x + 11, y + 4), label, font=f, fill=LIGHT)
    return w


def panel(draw, x, y, w, h):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=PANEL, outline=(210, 205, 192), width=2)


def main():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)

    # ---- top black bar: the date, unmissable -------------------------------
    d.rectangle([0, 0, W, 62], fill=INK)
    d.text((24, 12), "FRIDAY, 27 NOVEMBER 2026", font=font(FB, 32), fill=LIGHT)
    d.text((W - 24 - d.textlength("ONE DAY  •  ONE IMAGE", font=font(FB, 24)), 18),
           "ONE DAY  •  ONE IMAGE", font=font(FB, 24), fill=(251, 191, 36))

    # ---- masthead ------------------------------------------------------------
    d.text((24, 74), "THE WORLD IN ONE IMAGE", font=font(FB, 58), fill=INK)
    d.text((24, 140), "Seven stories that defined the day — from Brussels to the Black Sea.",
           font=font(FR, 24), fill=GREY)
    d.line([24, 178, W - 24, 178], fill=INK, width=3)

    # ---- HERO: EU summit ends with no deal on Ukraine cash -------------------
    x, y, w, h = 24, 192, 976, 218
    panel(d, x, y, w, h)
    d.rounded_rectangle([x, y, x + 320, y + h], radius=10, fill=NAVY)
    d.rounded_rectangle([x + 300, y, x + 320, y + h], radius=0, fill=NAVY)
    d.text((x + 26, y + 24), "€45bn", font=font(FB, 68), fill=LIGHT)
    d.text((x + 26, y + 124), "NO DEAL", font=font(FB, 33), fill=LIGHT)
    d.text((x + 26, y + 166), "IN BRUSSELS", font=font(FB, 33), fill=(147, 197, 253))
    kicker(d, x + 350, y + 18, "EUROPE  •  UKRAINE", NAVY)
    d.text((x + 350, y + 62), "SUMMIT ENDS EMPTY-HANDED",
           font=font(FB, 34), fill=INK)
    text_block(d, x + 350, y + 118,
               "EU leaders end 12+ hours of talks with no deal on the "
               "2028–2034 budget or a €45bn loan for Ukraine. 24 of 27 "
               "states back the loan; Hungary, Slovakia and Italy "
               "oppose it. A decision is pushed to December.",
               font(FR, 20), INK, 600, leading=25)

    # ---- Row 2: drones over Ukraine | Aramco refinery hit --------------------
    y2, h2 = 426, 218
    # Drones
    x, w = 24, 476
    panel(d, x, y2, w, h2)
    kicker(d, x + 18, y2 + 16, "WAR  •  UKRAINE", DARKRED)
    d.text((x + 18, y2 + 58), "155 DRONES", font=font(FB, 38), fill=INK)
    d.text((x + 18, y2 + 100), "OVERNIGHT", font=font(FB, 38), fill=INK)
    text_block(d, x + 18, y2 + 148,
               "Russia fires 155 drones at Ukraine — 83 jet-powered "
               "Shaheds. Defences down 110; hits at 27 sites. Estonia "
               "scrambles NATO jets.",
               font(FR, 19), INK, w - 36, leading=23)
    # Aramco
    x, w = 524, 476
    panel(d, x, y2, w, h2)
    kicker(d, x + 18, y2 + 16, "ENERGY  •  SAUDI ARABIA", AMBER)
    d.text((x + 18, y2 + 58), "ARAMCO REFINERY", font=font(FB, 38), fill=INK)
    d.text((x + 18, y2 + 100), "HIT IN JAZAN", font=font(FB, 38), fill=INK)
    text_block(d, x + 18, y2 + 148,
               "A Houthi strike on the Jazan refinery kills one worker "
               "and halts part of the plant; Brent crude nears $98 a "
               "barrel.",
               font(FR, 19), INK, w - 36, leading=23)

    # ---- Row 3: Thanksgiving | New Zealand | Gaza ----------------------------
    y3, h3, w3 = 660, 196, 312
    # Thanksgiving
    x = 24
    panel(d, x, y3, w3, h3)
    kicker(d, x + 16, y3 + 14, "USA", TEAL)
    d.text((x + 16, y3 + 54), "THANKSGIVING", font=font(FB, 27), fill=INK)
    d.text((x + 16, y3 + 86), "IN THE DARK", font=font(FB, 27), fill=INK)
    text_block(d, x + 16, y3 + 124,
               "Storms knock out power across the US on Thanksgiving "
               "Day.",
               font(FR, 18), INK, w3 - 32, leading=23)
    # New Zealand
    x = 356
    panel(d, x, y3, w3, h3)
    kicker(d, x + 16, y3 + 14, "NEW ZEALAND", GREEN)
    d.text((x + 16, y3 + 54), "HUNG", font=font(FB, 30), fill=INK)
    d.text((x + 16, y3 + 86), "PARLIAMENT", font=font(FB, 30), fill=INK)
    text_block(d, x + 16, y3 + 124,
               "The ruling coalition falls one seat short of a "
               "majority in the final count: 65 of 130 seats.",
               font(FR, 18), INK, w3 - 32, leading=23)
    # Gaza
    x = 688
    panel(d, x, y3, w3, h3)
    kicker(d, x + 16, y3 + 14, "GAZA", BLUE)
    d.text((x + 16, y3 + 54), "10 KILLED", font=font(FB, 30), fill=INK)
    d.text((x + 16, y3 + 86), "IN STRIKES", font=font(FB, 30), fill=INK)
    text_block(d, x + 16, y3 + 124,
               "Israeli strikes kill 10 in Gaza, including a senior "
               "Hamas official in Deir al-Balah.",
               font(FR, 18), INK, w3 - 32, leading=23)

    # ---- Also strip ------------------------------------------------------------
    y4, h4 = 872, 104
    panel(d, 24, y4, 976, h4)
    kicker(d, 42, y4 + 14, "ALSO", GREEN)
    d.text((42, y4 + 52), "Karachi collapse toll reaches 7, 14 missing; Cairo tanker fire kills 31.",
           font=font(FB, 21), fill=INK)
    d.text((42, y4 + 82), "Congo Ebola passes 12,000 cases; Brent $97.71, first weekly gain in four weeks.",
           font=font(FR, 18), fill=GREY)

    # ---- footer ------------------------------------------------------------------
    d.line([24, 980, W - 24, 980], fill=(210, 205, 192), width=2)
    d.text((24, 986), "Sources: AP, Reuters, Ukrinform, Kyiv Post, Europe Says, Open Chronicle",
           font=font(FR, 13), fill=GREY)
    d.text((24, 1003), "All stories reported on Friday 27 November 2026.",
           font=font(FR, 13), fill=GREY)

    im.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", im.size)


if __name__ == "__main__":
    main()
