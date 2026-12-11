"""Replay a captured Copywriter session as a silent MP4 with on-screen text.

Run with Pillow, FreeType with WOFF2 support, and ffmpeg with libx264:
    python3 docs/brand/source/build_copywriter_demo.py

The JSON input holds the sanitized CLI commands, status lines, and transcript.
The replay changes the layout and pacing of the original interaction.
"""

import json
import math
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw

from build_campaign import ASSETS, CAMPAIGN, INK, PAPER, TAB, font, lockup, typeset

DEMO = ASSETS / "demo"
SIZE = (1600, 900)
LEFT, RIGHT = 72, 1528
PANEL_TOP, PANEL_BOTTOM = 325, 820
STEPS = ("Start", "Pause", "Resume")


@dataclass(frozen=True)
class Block:
    label: str
    text: str
    role: str = "mono"


@dataclass(frozen=True)
class Slide:
    step: str
    heading: str
    caption: str
    blocks: tuple[Block, ...]


def wrap_text(draw, text, role, size, width):
    """Wrap captured text at word boundaries and preserve paragraph breaks."""
    face = font(role, size)
    lines = []
    for paragraph in text.splitlines():
        line = ""
        for word in paragraph.split():
            candidate = f"{line} {word}" if line else word
            if draw.textlength(candidate, font=face) <= width:
                line = candidate
            else:
                if not line or draw.textlength(word, font=face) > width:
                    raise ValueError(f"A {role} token is too wide for the replay: {word!r}")
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def scene_specs(session):
    """Pair the captured interaction with editorial labels and captions."""
    return (
        Slide("Start", "Start a Copywriter session",
              "Open the specialist from the project directory.", (
                  Block("Terminal command", session["start_command"]),
                  Block("CLI output", session["opening_status"]),
              )),
        Slide("Start", "Give it a small writing task",
              "Ask for a shorter notice and leave one edit for when you return.", (
                  Block("Prompt", session["initial_prompt"], "body"),
              )),
        Slide("Start", "Read the first draft",
              "The first reply gives you a draft to return to.", (
                  Block("Copywriter’s first reply", session["initial_reply"], "body"),
              )),
        Slide("Pause", "Pause the conversation",
              "Close Copywriter after leaving a request for the next edit.", (
                  Block("Command inside Copywriter", session["pause_command"]),
                  Block("CLI output", session["pause_status"]),
              )),
        Slide("Resume", "Reopen the saved conversation",
              "Start a new CLI process and resume Copywriter’s latest saved session.", (
                  Block("Terminal command", session["resume_command"]),
                  Block("CLI output", session["resume_status"]),
              )),
        Slide("Resume", "Make the next edit",
              "Ask Copywriter to apply the edit you left in the first session.", (
                  Block("Prompt after resuming", session["followup_prompt"], "body"),
                  Block("Copywriter’s reply after resuming", session["followup_reply"], "body"),
              )),
    )


def draw_intro():
    with Image.open(CAMPAIGN / "demo-title.png") as title:
        image = title.convert("RGB").resize(SIZE, Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(image)
    typeset(draw, (LEFT, 660), ("Actual CLI session replay", "Timing condensed"),
            "mono", 21, 34, 710, TAB)
    return image


def draw_slide(slide):
    image = Image.new("RGB", SIZE, INK)
    draw = ImageDraw.Draw(image)
    lockup(image, LEFT, 46, 250)
    for index, label in enumerate(STEPS):
        left = RIGHT - 326 + index * 112
        selected = label == slide.step
        if selected:
            draw.rectangle((left, 51, left + 100, 91), fill=TAB)
        draw.text((left + 50, 71), label, font=font("mono", 20),
                  fill=INK if selected else TAB, anchor="mm")
    draw.line((LEFT, 119, RIGHT, 119), fill=TAB, width=1)
    typeset(draw, (LEFT, 164), (slide.heading,), "display", 67, 81, RIGHT - LEFT)
    typeset(draw, (LEFT, 263), (slide.caption,), "body", 31, 40, RIGHT - LEFT)

    x = LEFT + 34
    top = PANEL_TOP + 33
    width = RIGHT - LEFT - 68
    for index, block in enumerate(slide.blocks):
        if index:
            draw.line((x, top - 11, x + width, top - 11), fill=TAB, width=1)
        typeset(draw, (x, top), (block.label,), "mono", 21, 26, width, TAB)
        top += 42
        size, leading = (30, 38) if block.role == "mono" else (36, 46)
        lines = wrap_text(draw, block.text, block.role, size, width)
        if top + len(lines) * leading > PANEL_BOTTOM - 24:
            raise ValueError(f"Captured text exceeds the frame in {slide.heading!r}.")
        typeset(draw, (x, top), lines, block.role, size, leading, width)
        top += len(lines) * leading + 26

    draw.rectangle((LEFT, PANEL_TOP, RIGHT, max(PANEL_TOP + 225, top)),
                   outline=TAB, width=2)

    typeset(draw, (LEFT, 850), ("COPYWRITER  /  ACTUAL CLI SESSION REPLAY",),
            "mono", 19, 24, RIGHT - LEFT, TAB)
    return image


def draw_end():
    image = Image.new("RGB", SIZE, INK)
    draw = ImageDraw.Draw(image)
    lockup(image, LEFT, 64, 310)
    draw.line((LEFT, 192, RIGHT, 192), fill=TAB, width=1)
    typeset(draw, (LEFT, 283), ("Give the work a place", "to come back to."),
            "display", 96, 112, RIGHT - LEFT)
    typeset(draw, (LEFT, 582), ("Try one specialist. The quickstart has both commands.",),
            "body", 41, 54, RIGHT - LEFT)
    typeset(draw, (LEFT, 740), (
        "Resume requires session saving. Model requests go to your configured provider.",
    ), "body", 28, 38, RIGHT - LEFT, TAB)
    return image


def hold_seconds(slide):
    visible_text = " ".join([slide.heading, slide.caption, *(block.text for block in slide.blocks)])
    return max(6, math.ceil(len(visible_text.split()) * 60 / 190))


def encode(session_path, output):
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        raise RuntimeError("Install ffmpeg with libx264 to render the Copywriter demo.")

    session = json.loads(session_path.read_text(encoding="utf-8"))
    slides = scene_specs(session)
    images = [(draw_intro(), 4)]
    images.extend((draw_slide(slide), hold_seconds(slide)) for slide in slides)
    images.append((draw_end(), 6))

    with TemporaryDirectory(prefix=".copywriter-demo-", dir=output.parent) as directory:
        temp = Path(directory)
        playlist = []
        duration = 0
        for index, (frame, seconds) in enumerate(images):
            filename = f"frame-{index:02}.png"
            frame.save(temp / filename)
            playlist.extend((f"file '{filename}'", f"duration {seconds}"))
            duration += seconds
        playlist.append(f"file '{filename}'")
        (temp / "playlist.txt").write_text("\n".join(playlist) + "\n", encoding="utf-8")
        subprocess.run([
            ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin",
            "-f", "concat", "-safe", "1", "-i", "playlist.txt",
            "-vf", "fps=24,format=yuv420p", "-t", str(duration),
            "-c:v", "libx264", "-preset", "medium", "-crf", "19",
            "-movflags", "+faststart", "-an", "demo.mp4",
        ], cwd=temp, check=True)
        (temp / "demo.mp4").replace(output)
    print(f"{output.name} · {duration} seconds")


if __name__ == "__main__":
    encode(DEMO / "copywriter-session.json", DEMO / "copywriter-start-resume.mp4")
