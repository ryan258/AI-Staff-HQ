"""Render a silent launch demo from a captured Planning Swarm run.

Run with Pillow, FreeType with WOFF2 support, and ffmpeg with libx264:
    python3 -B docs/brand/source/build_planning_swarm_demo.py
"""

import json
import math
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw

from build_campaign import ASSETS, INK, TAB, font, lockup, paste_photo, typeset
from build_copywriter_demo import wrap_text

DEMO = ASSETS / "demo"
SIZE = (1600, 900)
LEFT, RIGHT = 72, 1528
STAGES = ("Brief", "Specialists", "Draft", "Review pass", "Revised plan")


@dataclass(frozen=True)
class Block:
    label: str
    text: str
    role: str = "body"


@dataclass(frozen=True)
class Scene:
    stage: str
    title: str
    caption: str
    blocks: tuple[Block, ...]


def title_frame() -> Image.Image:
    frame = Image.new("RGB", SIZE, INK)
    paste_photo(frame, "trays", (810, 72, RIGHT, 828), center=(0.62, 0.5))
    draw = ImageDraw.Draw(frame)
    lockup(frame, LEFT, 78, 290)
    typeset(draw, (LEFT, 245), ("PLANNING SWARM",), "mono", 26, 34, 650, TAB)
    typeset(draw, (LEFT, 311), ("One brief.", "A plan to review."), "display", 82, 92, 698)
    draw.line((LEFT, 550, 758, 550), fill=TAB, width=1)
    typeset(draw, (LEFT, 588), ("A live planning run with follow-up reviews.",), "body", 33, 45, 690)
    typeset(draw, (LEFT, 765), ("SILENT REPLAY · TIMING CONDENSED",), "mono", 22, 28, 690, TAB)
    return frame


def draw_scene(scene: Scene) -> Image.Image:
    frame = Image.new("RGB", SIZE, INK)
    draw = ImageDraw.Draw(frame)
    lockup(frame, LEFT, 49, 250)
    tab_width = 152
    tab_stride = 164
    for index, label in enumerate(STAGES):
        left = RIGHT - tab_width - tab_stride * (len(STAGES) - index - 1)
        selected = label == scene.stage
        if selected:
            draw.rectangle((left, 52, left + tab_width, 93), fill=TAB)
        draw.text((left + tab_width // 2, 73), label, font=font("mono", 19),
                  fill=INK if selected else TAB, anchor="mm")
    draw.line((LEFT, 120, RIGHT, 120), fill=TAB, width=1)
    title = wrap_text(draw, scene.title, "display", 64, RIGHT - LEFT)
    typeset(draw, (LEFT, 160), title, "display", 64, 72, RIGHT - LEFT)
    caption_top = 160 + len(title) * 72 + 20
    caption = wrap_text(draw, scene.caption, "body", 31, RIGHT - LEFT)
    typeset(draw, (LEFT, caption_top), caption, "body", 31, 40, RIGHT - LEFT)
    panel_top = caption_top + len(caption) * 40 + 28

    x = LEFT + 34
    top = panel_top + 32
    width = RIGHT - LEFT - 68
    for index, block in enumerate(scene.blocks):
        if index:
            draw.line((x, top - 13, x + width, top - 13), fill=TAB, width=1)
        typeset(draw, (x, top), (block.label,), "mono", 22, 30, width, TAB)
        top += 42
        size, leading = (27, 36) if block.role == "mono" else (34, 44)
        lines = wrap_text(draw, block.text, block.role, size, width)
        if top + len(lines) * leading > 803:
            raise ValueError(f"Captured text exceeds the frame in {scene.title!r}.")
        typeset(draw, (x, top), lines, block.role, size, leading, width)
        top += len(lines) * leading + 26

    draw.rectangle((LEFT, panel_top, RIGHT, max(panel_top + 170, top)),
                   outline=TAB, width=2)
    typeset(draw, (LEFT, 856), ("AI STAFF HQ  /  PLANNING SWARM",), "mono", 19, 24, width, TAB)
    return frame


def hold_seconds(scene: Scene) -> int:
    text = " ".join([scene.title, scene.caption, *(block.text for block in scene.blocks)])
    return max(6, math.ceil(len(text.split()) * 60 / 185))


def captured_excerpt(label: str, excerpt: str, output: str) -> Block:
    if not excerpt.strip() or excerpt not in output:
        raise ValueError(f"{label} must match the captured output.")
    return Block(label, excerpt)


def contribution_scenes(stage: str, tasks: list[dict]) -> list[Scene]:
    scenes = []
    by_id = {task["id"]: task for task in tasks}
    for task in tasks:
        blocks = [captured_excerpt(f"Captured contribution excerpt · {task['id']}",
                                   task["excerpt"], task["output"])]
        if task["depends_on"]:
            upstream = [by_id[task_id]["specialist"] for task_id in task["depends_on"]]
            blocks.append(Block("Input from earlier tasks", ", ".join(dict.fromkeys(upstream))))
        scenes.append(Scene(stage, task["specialist"], task["title"], tuple(blocks)))
    return scenes


def scene_specs(run: dict) -> list[Scene]:
    first_audit = run["first_audit"]
    audit = run["audit"]
    for label, capture in (("planning run", run), ("first review", first_audit), ("focused review", audit)):
        if capture["status"] != "COMPLETED" or capture["exit_code"] != 0:
            raise ValueError(f"The replay requires a completed {label}.")

    scenes = [Scene("Brief", "Rerun the original brief",
                    "From the project directory, pass the brief to Planning Swarm.", (
                        Block("Command entry point", "uv run workflows/planning_swarm.py", "mono"),
                        Block("Exact brief", run["brief"]),
                    ))]
    scenes.extend(contribution_scenes("Specialists", run["tasks"]))
    scenes.append(Scene("Draft", "Read the first synthesis",
                        "The first run combines the specialist contributions into a draft.", (
                            Block("Planning run status", f"{run['status']} · exit code {run['exit_code']}", "mono"),
                            captured_excerpt("First plan excerpt", run["draft_excerpt"], run["draft_output"]),
                        )))
    scenes.append(Scene("Review pass", "Send the draft back for review",
                        "A separate Planning Swarm run receives the draft and the original brief.", (
                            Block("Review focus", "Check the finished draft for conflicting visitor instructions. "
                                  "Make room for sign-in and turnover inside the same 90 minutes."),
                        )))
    scenes.append(Scene("Review pass", "Check the first revision",
                        "The first review adds sign-in and turnover. The notice still offers standby openings after early finishes.", (
                            captured_excerpt("First review notice excerpt", first_audit["notice_excerpt"],
                                             first_audit["final_output"]),
                            Block("Focused review request", "Give the waitlist only vacated full ten-minute slots. "
                                  "An early finish can leave less than a full appointment."),
                        )))
    scenes.extend(contribution_scenes("Review pass", audit["tasks"]))
    final_output = audit["final_output"]
    final_excerpts = run
    final_status = Block("Focused review status", f"{audit['status']} · exit code {audit['exit_code']}", "mono")
    if trim := run.get("trim"):
        if trim["status"] != "COMPLETED" or trim["exit_code"] != 0:
            raise ValueError("The replay requires a completed editing pass.")
        word_count = trim["word_count"]
        if not 0 < word_count < 200:
            raise ValueError("The edited plan must be under 200 words.")
        scenes.append(Scene("Revised plan", "Tighten the reviewed plan",
                            "A new Planning Swarm run edits the reviewed draft to under 200 words.", (
                                captured_excerpt("Verified schedule from the draft", run["final_excerpt"], final_output),
                                Block("Keep these rules", "Preserve the 90-minute schedule, the no-show-only waitlist, "
                                      "and the item-only visitor notice."),
                            )))
        scenes.extend(contribution_scenes("Revised plan", trim["tasks"]))
        final_output = trim["final_output"]
        final_excerpts = trim
        final_status = Block("Editing pass result",
                             f"{trim['status']} · exit code {trim['exit_code']} · {word_count} words", "mono")

    scenes.append(Scene("Revised plan", "Read the revised schedule",
                        "Compare the revised timings with the original 90-minute window.", (
                            final_status,
                            captured_excerpt("Revised schedule excerpt", final_excerpts["final_excerpt"], final_output),
                        )))
    notice_blocks = [captured_excerpt("Revised notice excerpt", final_excerpts["notice_excerpt"], final_output)]
    if owner_excerpt := final_excerpts.get("owner_excerpt"):
        notice_blocks.append(captured_excerpt("From the owner and first step section", owner_excerpt,
                                              final_output))
    scenes.append(Scene("Revised plan", "Read the revised visitor notice",
                        "Check that the notice matches the revised schedule and instructions.", tuple(notice_blocks)))
    review = tuple(Block(finding["title"], finding["finding"]) for finding in run["review"])
    if not review:
        raise ValueError("Include the checks of the revised plan.")
    for offset in range(0, len(review), 2):
        scenes.append(Scene("Revised plan", "Check the plan before using it",
                            "These checks compare the revised plan with the brief and task replies.",
                            review[offset:offset + 2]))
    return scenes


def encode(images: list[tuple[Image.Image, int]], output: Path) -> int:
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        raise RuntimeError("Install ffmpeg with libx264 to render the Planning Swarm demo.")
    duration = sum(seconds for _, seconds in images)

    with TemporaryDirectory(prefix=".planning-swarm-", dir=output.parent) as directory:
        temp = Path(directory)
        playlist = []
        for index, (frame, seconds) in enumerate(images):
            filename = f"frame-{index:02}.png"
            frame.save(temp / filename)
            playlist.extend((f"file '{filename}'", f"duration {seconds}"))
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
    return duration


def main() -> None:
    run = json.loads((DEMO / "planning-swarm-run.json").read_text(encoding="utf-8"))
    intro = title_frame()
    images = [(intro, 5)]
    images.extend((draw_scene(scene), hold_seconds(scene)) for scene in scene_specs(run))
    output = DEMO / "planning-swarm.mp4"
    duration = encode(images, output)
    intro.save(DEMO / "planning-swarm-poster.png", optimize=True)
    print(f"{output.name} · {duration} seconds")


if __name__ == "__main__":
    main()
