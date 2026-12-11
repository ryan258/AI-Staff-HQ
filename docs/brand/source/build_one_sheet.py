"""Build the US Letter one-sheet with ReportLab and Pillow.

Run from any directory with Python, ReportLab, and Pillow installed:
    python /path/to/AI-Staff-HQ/docs/brand/source/build_one_sheet.py
"""

from io import BytesIO
from pathlib import Path

from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


BRAND = Path(__file__).resolve().parents[1]
ASSETS = BRAND / "assets"
INK = HexColor("#121212")
PAPER = HexColor("#EBD2BE")
LAVENDER = HexColor("#A6ACCD")
WIDTH, HEIGHT = letter
MARGIN = 48
CONTENT_WIDTH = WIDTH - 2 * MARGIN
REPO = "github.com/ryan258/AI-Staff-HQ"


def register_type() -> str:
    pdfmetrics.registerFont(
        TTFont("IBM Plex Mono", ASSETS / "fonts" / "ibm-plex-mono-400.ttf")
    )
    georgia = Path("/System/Library/Fonts/Supplemental/Georgia Bold.ttf")
    if georgia.is_file():
        pdfmetrics.registerFont(TTFont("Georgia Bold", georgia))
        return "Georgia Bold"
    return "Times-Bold"


def text(canvas, x, top, value, font="Helvetica", size=12, color=INK):
    canvas.setFillColor(color)
    canvas.setFont(font, size)
    canvas.drawString(x, HEIGHT - top, value)


def paragraph(canvas, x, top, value, width, size=11.5, leading=15):
    for index, line in enumerate(simpleSplit(value, "Helvetica", size, width)):
        text(canvas, x, top + index * leading, line, size=size)


def rule(canvas, top):
    canvas.setStrokeColor(INK)
    canvas.setLineWidth(0.65)
    canvas.line(MARGIN, HEIGHT - top, WIDTH - MARGIN, HEIGHT - top)


def draw_art(canvas, top, height):
    encoded = BytesIO()
    with Image.open(ASSETS / "art" / "folios.webp") as artwork:
        artwork.convert("RGB").save(encoded, format="JPEG", quality=91)
    encoded.seek(0)
    image = ImageReader(encoded)
    source_width, source_height = image.getSize()
    image_height = CONTENT_WIDTH * source_height / source_width
    y = HEIGHT - top - height

    canvas.saveState()
    clip = canvas.beginPath()
    clip.rect(MARGIN, y, CONTENT_WIDTH, height)
    canvas.clipPath(clip, stroke=0)
    canvas.drawImage(
        image,
        MARGIN,
        y - (image_height - height) / 2,
        width=CONTENT_WIDTH,
        height=image_height,
    )
    canvas.restoreState()


def build() -> None:
    display_font = register_type()
    canvas = Canvas(str(BRAND / "one-sheet.pdf"), pagesize=letter, lang="en-US")
    canvas.setTitle("AI Staff HQ | Product overview")
    canvas.setAuthor("AI Staff HQ")
    canvas.setCreator("AI Staff HQ brand kit")
    canvas.setSubject("A local toolkit for working with reusable AI specialists")
    canvas.setFillColor(PAPER)
    canvas.rect(0, 0, WIDTH, HEIGHT, fill=1, stroke=0)

    logo_width = 176
    logo_height = logo_width * 192 / 1040
    canvas.drawImage(
        str(ASSETS / "marks" / "lockup-mono-ink.png"),
        MARGIN,
        HEIGHT - 41 - logo_height,
        width=logo_width,
        height=logo_height,
        mask="auto",
    )
    canvas.setFillColor(INK)
    canvas.setFont("IBM Plex Mono", 10)
    canvas.drawRightString(WIDTH - MARGIN, HEIGHT - 61, "PRODUCT OVERVIEW")
    rule(canvas, 88)

    text(canvas, MARGIN, 142, "Give the work a place", display_font, 40)
    text(canvas, MARGIN, 187, "to come back to.", display_font, 40)
    paragraph(
        canvas,
        MARGIN,
        220,
        "AI Staff HQ is a local toolkit for working with reusable AI specialists. "
        "Start with one role and return to its saved conversation when you're ready.",
        483,
        size=13.5,
        leading=17,
    )
    draw_art(canvas, top=259, height=178)

    benefits = [
        ("Choose a specialist", "Use Copywriter for a draft or Software Architect to plan a change."),
        ("Resume a conversation", "With saving enabled, open the latest conversation with the same role."),
        ("Plan a larger brief", "Use the Planning Swarm when a brief needs several kinds of work or has dependencies."),
    ]
    gap = 20
    column_width = (CONTENT_WIDTH - 2 * gap) / 3
    for index, (heading, copy) in enumerate(benefits):
        x = MARGIN + index * (column_width + gap)
        text(canvas, x, 471, heading, "Helvetica-Bold", 13)
        paragraph(canvas, x, 490, copy, column_width)

    rule(canvas, 551)
    text(canvas, MARGIN, 573, "Start and resume with Copywriter", "Helvetica-Bold", 13)

    canvas.setFillColor(INK)
    canvas.rect(MARGIN, HEIGHT - 657, CONTENT_WIDTH, 71, fill=1, stroke=0)
    steps = [
        ("Start", "uv run tools/activate.py copywriter"),
        ("Pause", "/exit"),
        ("Resume", "uv run tools/activate.py copywriter --resume last"),
    ]
    for index, (label, command) in enumerate(steps):
        baseline = 605 + index * 19
        text(canvas, MARGIN + 13, baseline, label, "IBM Plex Mono", 10.5, LAVENDER)
        text(canvas, MARGIN + 72, baseline, command, "IBM Plex Mono", 10.5, PAPER)

    paragraph(
        canvas,
        MARGIN,
        681,
        "Setup requires Python 3.12 or later, uv, and a supported model provider key. "
        "Chat and workflow requests go to your configured provider.",
        CONTENT_WIDTH,
    )
    text(canvas, MARGIN, 731, "Explore the repository", "Helvetica-Bold", 12)
    text(canvas, MARGIN, 750, REPO, "IBM Plex Mono", 11)
    link_width = pdfmetrics.stringWidth(REPO, "IBM Plex Mono", 11)
    canvas.linkURL(
        "https://" + REPO,
        (MARGIN, HEIGHT - 755, MARGIN + link_width, HEIGHT - 717),
        relative=0,
        thickness=0,
    )
    canvas.showPage()
    canvas.save()


if __name__ == "__main__":
    build()
