#!/usr/bin/env python3
"""Regenerate the 27 November 2026 world-news poster as entry.png.

The picture is a 1024x1024 newspaper-style front page: a black date bar,
a masthead, one big hero story about the EU summit, two mid-size stories,
three small stories, an "Also" strip and a source footer. Every story on
it was reported on Friday 27 November 2026.

All layout lives in the tables further down (STORIES plus the painters for
the header, hero, Also strip and footer). The helpers above them turn
those tables into pixels. To move or reword a story, edit a table entry;
no drawing code needs to change.

Usage:  python3 render.py        # writes entry.png next to this file
Needs:  Pillow, plus the DejaVu fonts bundled with most Linux systems.
"""
from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024
BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PLAIN_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PALETTE = {
    "paper": (247, 242, 231),
    "ink": (17, 17, 17),
    "navy": (30, 58, 138),
    "darkred": (127, 29, 29),
    "amber": (180, 83, 9),
    "teal": (13, 116, 128),
    "green": (21, 101, 52),
    "blue": (29, 78, 216),
    "grey": (87, 83, 78),
    "white": (255, 255, 255),
    "gold": (251, 191, 36),
    "sky": (147, 197, 253),
    "edge": (210, 205, 192),
}


def typeface(size, bold=True):
    """Load a DejaVu face at the requested size."""
    return ImageFont.truetype(BOLD_PATH if bold else PLAIN_PATH, size)


def flow(draw, text, face, width):
    """Greedy word wrap: pack as many words per line as fit in width."""
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=face) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def paragraph(draw, x, y, text, face, colour, width, step):
    """Draw wrapped text starting at (x, y); return y below the last line."""
    for line in flow(draw, text, face, width):
        draw.text((x, y), line, font=face, fill=colour)
        y += step
    return y


def tag(draw, x, y, label, colour):
    """Small coloured label pill; returns its pixel width."""
    face = typeface(21)
    pill = int(draw.textlength(label, font=face)) + 22
    draw.rounded_rectangle([x, y, x + pill, y + 32], radius=4, fill=colour)
    draw.text((x + 11, y + 4), label, font=face, fill=PALETTE["white"])
    return pill


def card(draw, x, y, w, h):
    """White story panel with a soft outline."""
    draw.rounded_rectangle(
        [x, y, x + w, y + h], radius=10,
        fill=PALETTE["white"], outline=PALETTE["edge"], width=2,
    )


# ---------------------------------------------------------------------------
# Layout tables — every number is a pixel position on the 1024 canvas.
# A story spec: box (x, y, w, h), pad (inner margin), tag (label, colour),
# tag_dy (label offset from the panel top), heads [(text, size, y-offset)],
# body (text, size, line step, y-offset); body width is w minus 2 * pad.
# ---------------------------------------------------------------------------

DATE_LINE = "FRIDAY, 27 NOVEMBER 2026"
DATE_NOTE = "ONE DAY  •  ONE IMAGE"
TITLE = "THE WORLD IN ONE IMAGE"
SUBTITLE = "Seven stories that defined the day — from Brussels to the Black Sea."

HERO_BODY = (
    "EU leaders end 12+ hours of talks with no deal on the "
    "2028–2034 budget or a €45bn loan for Ukraine. 24 of 27 "
    "states back the loan; Hungary, Slovakia and Italy "
    "oppose it. A decision is pushed to December."
)

STORIES = [
    {
        "box": (24, 426, 476, 218), "pad": 18, "tag_dy": 16,
        "tag": ("WAR  •  UKRAINE", "darkred"),
        "heads": [("155 DRONES", 38, 58), ("OVERNIGHT", 38, 100)],
        "body": (
            "Russia fires 155 drones at Ukraine — 83 jet-powered "
            "Shaheds. Defences down 110; hits at 27 sites. Estonia "
            "scrambles NATO jets.", 19, 23, 148,
        ),
    },
    {
        "box": (524, 426, 476, 218), "pad": 18, "tag_dy": 16,
        "tag": ("ENERGY  •  SAUDI ARABIA", "amber"),
        "heads": [("ARAMCO REFINERY", 38, 58), ("HIT IN JAZAN", 38, 100)],
        "body": (
            "A Houthi strike on the Jazan refinery kills one worker "
            "and halts part of the plant; Brent crude nears $98 a "
            "barrel.", 19, 23, 148,
        ),
    },
    {
        "box": (24, 660, 312, 196), "pad": 16, "tag_dy": 14,
        "tag": ("USA", "teal"),
        "heads": [("THANKSGIVING", 27, 54), ("IN THE DARK", 27, 86)],
        "body": (
            "Storms knock out power across the US on Thanksgiving "
            "Day.", 18, 23, 124,
        ),
    },
    {
        "box": (356, 660, 312, 196), "pad": 16, "tag_dy": 14,
        "tag": ("NEW ZEALAND", "green"),
        "heads": [("HUNG", 30, 54), ("PARLIAMENT", 30, 86)],
        "body": (
            "The ruling coalition falls one seat short of a "
            "majority in the final count: 65 of 130 seats.", 18, 23, 124,
        ),
    },
    {
        "box": (688, 660, 312, 196), "pad": 16, "tag_dy": 14,
        "tag": ("GAZA", "blue"),
        "heads": [("10 KILLED", 30, 54), ("IN STRIKES", 30, 86)],
        "body": (
            "Israeli strikes kill 10 in Gaza, including a senior "
            "Hamas official in Deir al-Balah.", 18, 23, 124,
        ),
    },
]

ALSO_LINES = [
    ("Karachi collapse toll reaches 7, 14 missing; Cairo tanker fire kills 31.", 21, True),
    ("Congo Ebola passes 12,000 cases; Brent $97.71, first weekly gain in four weeks.", 18, False),
]

FOOT_LINES = [
    "Sources: AP, Reuters, Ukrinform, Kyiv Post, Europe Says, Open Chronicle",
    "All stories reported on Friday 27 November 2026.",
]


def paint_header(draw):
    """Black date bar, masthead title, subtitle and the rule below it."""
    draw.rectangle([0, 0, CANVAS, 62], fill=PALETTE["ink"])
    draw.text((24, 12), DATE_LINE, font=typeface(32), fill=PALETTE["white"])
    note = typeface(24)
    draw.text(
        (CANVAS - 24 - draw.textlength(DATE_NOTE, font=note), 18),
        DATE_NOTE, font=note, fill=PALETTE["gold"],
    )
    draw.text((24, 74), TITLE, font=typeface(58), fill=PALETTE["ink"])
    draw.text((24, 140), SUBTITLE, font=typeface(24, bold=False),
              fill=PALETTE["grey"])
    draw.line([24, 178, CANVAS - 24, 178], fill=PALETTE["ink"], width=3)


def paint_hero(draw):
    """The big EU-summit panel: navy figure block on the left, story right."""
    x, y, w, h = 24, 192, 976, 218
    card(draw, x, y, w, h)
    navy = PALETTE["navy"]
    draw.rounded_rectangle([x, y, x + 320, y + h], radius=10, fill=navy)
    draw.rounded_rectangle([x + 300, y, x + 320, y + h], radius=0, fill=navy)
    draw.text((x + 26, y + 24), "€45bn", font=typeface(68),
              fill=PALETTE["white"])
    draw.text((x + 26, y + 124), "NO DEAL", font=typeface(33),
              fill=PALETTE["white"])
    draw.text((x + 26, y + 166), "IN BRUSSELS", font=typeface(33),
              fill=PALETTE["sky"])
    tag(draw, x + 350, y + 18, "EUROPE  •  UKRAINE", navy)
    draw.text((x + 350, y + 62), "SUMMIT ENDS EMPTY-HANDED",
              font=typeface(34), fill=PALETTE["ink"])
    paragraph(draw, x + 350, y + 118, HERO_BODY,
              typeface(20, bold=False), PALETTE["ink"], 600, 25)


def paint_story(draw, spec):
    """One panel from a STORIES entry: tag, headline lines, wrapped body."""
    x, y, w, h = spec["box"]
    pad = spec["pad"]
    card(draw, x, y, w, h)
    label, colour = spec["tag"]
    tag(draw, x + pad, y + spec["tag_dy"], label, PALETTE[colour])
    for text, size, dy in spec["heads"]:
        draw.text((x + pad, y + dy), text, font=typeface(size),
                  fill=PALETTE["ink"])
    body, size, step, dy = spec["body"]
    paragraph(draw, x + pad, y + dy, body, typeface(size, bold=False),
              PALETTE["ink"], w - 2 * pad, step)


def paint_also(draw):
    """The wide 'Also' strip with the two remaining headlines."""
    card(draw, 24, 872, 976, 104)
    tag(draw, 42, 886, "ALSO", PALETTE["green"])
    y = 924
    for text, size, bold in ALSO_LINES:
        colour = PALETTE["ink"] if bold else PALETTE["grey"]
        draw.text((42, y), text, font=typeface(size, bold=bold), fill=colour)
        y += 30


def paint_footer(draw):
    """Rule plus the two source/attribution lines at the bottom."""
    draw.line([24, 980, CANVAS - 24, 980], fill=PALETTE["edge"], width=2)
    foot = typeface(13, bold=False)
    y = 986
    for line in FOOT_LINES:
        draw.text((24, y), line, font=foot, fill=PALETTE["grey"])
        y += 17


def build():
    sheet = Image.new("RGB", (CANVAS, CANVAS), PALETTE["paper"])
    pen = ImageDraw.Draw(sheet)
    paint_header(pen)
    paint_hero(pen)
    for spec in STORIES:
        paint_story(pen, spec)
    paint_also(pen)
    paint_footer(pen)
    sheet.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", sheet.size)


if __name__ == "__main__":
    build()
