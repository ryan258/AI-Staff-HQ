"""Rebuild social cards, mood boards, and demo assets with Pillow."""

import json
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ASSETS = Path(__file__).resolve().parents[1] / "assets"
COLORS = json.loads((ASSETS / "tokens.json").read_text())["color"]
INK, PAPER, TAB = (COLORS[key] for key in ("background", "text", "accent"))
CAMPAIGN = ASSETS / "campaign"
ART = ASSETS / "art"
FONTS = {
    "display": ("fraunces-latin-variable.woff2", 650),
    "body": ("atkinson-hyperlegible-next-latin-variable.woff2", 400),
    "bold": ("atkinson-hyperlegible-next-latin-variable.woff2", 700),
    "mono": ("ibm-plex-mono-400.ttf", None),
}
TAGLINE = ("Give the work", "a place to", "come back to.")


@lru_cache(maxsize=16)
def font(role, size):
    file, weight = FONTS[role]
    face = ImageFont.truetype(ASSETS / "fonts" / file, size)
    if weight is not None:
        face.set_variation_by_axes([weight])
    return face


def paste_photo(canvas, photo, box, center=(0.5, 0.5)):
    left, top, right, bottom = box
    with Image.open(ART / f"{photo}-master.png") as image:
        canvas.paste(ImageOps.fit(image.convert("RGB"), (right - left, bottom - top),
                                 centering=center), (left, top))


def lockup(canvas, x, y, width):
    with Image.open(ASSETS / "marks" / "lockup-primary.png") as source:
        height = round(source.height * width / source.width)
        stamp = source.convert("RGBA").resize((width, height), Image.Resampling.LANCZOS)
        canvas.paste(stamp, (x, y), stamp)


def typeset(draw, position, lines, role, size, leading, limit, fill=PAPER):
    left, top = position
    face = font(role, size)
    for index, line in enumerate(lines):
        if draw.textlength(line, font=face) > limit:
            raise ValueError(f"Text exceeds {limit}px: {line!r}")
        draw.text((left, top + index * leading), line, font=face, fill=fill, anchor="lt")


def social(filename, size, photo_box, title_position, title_size, leading, title_width, line_y):
    width, height = size
    canvas = Image.new("RGB", size, INK)
    paste_photo(canvas, "folios", photo_box, center=(0.73, 0.5))
    draw = ImageDraw.Draw(canvas)
    margin = 48 if width == 1200 else 62
    lockup(canvas, margin, 38 if width == 1200 else 48, 244 if width == 1200 else 286)
    draw.line((margin, line_y, title_position[0] + title_width, line_y), fill=TAB, width=2)
    typeset(draw, title_position, TAGLINE, "display", title_size, leading, title_width)
    typeset(draw, (margin, height - (68 if width == 1200 else 77)),
            ("A LOCAL TOOLKIT FOR REUSABLE AI SPECIALISTS",),
            "mono", 15 if width == 1200 else 19, 30, width - margin * 2, TAB)
    canvas.save(CAMPAIGN / filename, optimize=True)


def demo():
    size = 1920, 1080
    canvas = Image.new("RGB", size, INK)
    paste_photo(canvas, "folios", (922, 85, 1834, 995), center=(0.73, 0.52))
    draw = ImageDraw.Draw(canvas)
    lockup(canvas, 86, 94, 324)
    typeset(draw, (86, 360), ("Start a session.", "Pick it back up."), "display", 83, 101, 806)
    draw.line((86, 628, 865, 628), fill=TAB, width=2)
    typeset(draw, (86, 679), ("A walkthrough with one specialist",), "body", 34, 42, 779)
    typeset(draw, (86, 956), ("AI STAFF HQ  /  DEMO",), "mono", 22, 30, 780, TAB)
    canvas.save(CAMPAIGN / "demo-title.png", optimize=True)


def workflow():
    canvas = Image.new("RGB", (1600, 900), INK)
    draw = ImageDraw.Draw(canvas)
    lockup(canvas, 64, 51, 305)
    typeset(draw, (64, 157), ("One specialist. One saved conversation.",), "display", 64, 75, 1472)
    typeset(draw, (64, 260), ("ILLUSTRATED WORKFLOW  /  COPYWRITER",), "mono", 22, 30, 1472, TAB)
    steps = (
        ("Start", ("Open Copywriter", "and give it one", "small writing task."), "copywriter"),
        ("Pause", ("Choose the next step", "before leaving", "the conversation."), "/exit"),
        ("Resume", ("Reopen the latest", "saved conversation", "with Copywriter."), "--resume last"),
    )
    for index, (heading, body, command) in enumerate(steps):
        x = 64 + index * 510
        draw.rectangle((x, 346, x + 452, 706), outline=TAB, width=2)
        typeset(draw, (x + 28, 380), (heading,), "display", 53, 60, 396)
        typeset(draw, (x + 29, 472), body, "body", 29, 38, 396)
        draw.line((x + 28, 613, x + 424, 613), fill=TAB, width=1)
        typeset(draw, (x + 28, 649), (command,), "mono", 24, 32, 396, TAB)
        if index < len(steps) - 1:
            tip = x + 494
            draw.line((tip - 25, 526, tip, 526), fill=TAB, width=3)
            draw.line((tip - 9, 517, tip, 526, tip - 9, 535), fill=TAB, width=3)
    typeset(draw, (64, 758), (
        "Resume requires session saving. Chat requests go to your configured model provider.",
    ), "body", 29, 40, 1472)
    canvas.save(CAMPAIGN / "illustrated-workflow.png", optimize=True)


def board(filename, photo, heading, description, specimen, cues):
    canvas = Image.new("RGB", (1440, 1000), INK)
    paste_photo(canvas, photo, (62, 247, 838, 886), center=(0.61, 0.5))
    draw = ImageDraw.Draw(canvas)
    typeset(draw, (62, 51), ("AI STAFF HQ  /  MOOD BOARD",), "mono", 19, 28, 770, TAB)
    typeset(draw, (62, 109), (heading,), "display", 78, 88, 1316)
    typeset(draw, (65, 204), (description,), "body", 24, 30, 1314)
    left, right = 890, 1378
    for index, (name, color) in enumerate((("INK", INK), ("PAPER", PAPER), ("TAB", TAB))):
        x = left + index * 166
        draw.rectangle((x, 247, x + 155, 357), fill=color, outline=PAPER if index == 0 else color, width=1)
        typeset(draw, (x, 373), (name, color), "mono", 16, 22, 155, TAB)
    draw.line((left, 442, right, 442), fill=TAB, width=1)
    typeset(draw, (left, 478), specimen, "display", 53, 61, right - left)
    draw.line((left, 642, right, 642), fill=TAB, width=1)
    typeset(draw, (left, 678), ("WHAT TO BORROW",), "mono", 18, 22, right - left, TAB)
    typeset(draw, (left, 729), cues, "body", 23, 37, right - left)
    draw.line((62, 927, 1378, 927), fill=TAB, width=1)
    typeset(draw, (62, 947), ("CANDLELITE  /  EDITORIAL ART DIRECTION",), "mono", 17, 24, 1300, TAB)
    canvas.save(ART / filename, optimize=True)


if __name__ == "__main__":
    social("social-preview.png", (1200, 630), (580, 36, 1152, 548),
           (48, 192), 64, 75, 492, 153)
    social("social-square.png", (1080, 1080), (570, 155, 1018, 950),
           (62, 316), 63, 83, 485, 260)
    social("social-portrait.png", (1080, 1350), (62, 560, 1018, 1210),
           (62, 181), 91, 104, 956, 143)
    demo()
    workflow()
    board("mood-folios.png", "folios", "The working folio",
          "Lead direction for editorial, launch, and documentation covers.",
          ("A place to", "come back to."),
          ("Paper grain and folded edges", "One tab worth noticing",
           "Warm type and unhurried margins", "Room for a short headline"))
    board("mood-trays.png", "trays", "The instrument drawer",
          "Supporting direction for explaining roles, states, and handoffs.",
          ("The right role", "for this task."),
          ("Clear compartments and straight edges", "Repeating modules with one active tab",
           "Short labels tied to an action", "Space between separate steps"))
