"""Shared pieces for this video's scenes: measured numbers and the pipeline strip."""

import json
from pathlib import Path

from kit.scene import *

_A = Path(__file__).parent / "analysis"
MEASURED = json.loads((_A / "measured.json").read_text())
SHOTS = [line.strip() for line in (_A / "shot-list-qwen3.8.txt").read_text().splitlines() if line.strip()]

STAGES = ["script", "characters", "shots", "voices", "lip sync", "music", "edit"]
LOCAL, CLOUD = C_TEAL, C_GOLD
# where each stage ends up in the plan: local, cloud, or split
WHERE = {"script": LOCAL, "characters": LOCAL, "shots": C_RED, "voices": LOCAL, "lip sync": CLOUD,
         "music": LOCAL, "edit": LOCAL}


def stage_box(name, color=C_BLUE, w=1.7, h=0.75, size=24):
    box = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=color, stroke_width=2,
                           fill_color=color, fill_opacity=0.08)
    return VGroup(box, T(name, size, color).move_to(box))


def strip(active=None, scale=0.62):
    """The seven stages as a small row, with one highlighted."""
    boxes = VGroup(*[stage_box(s, C_YELLOW if s == active else C_DIM) for s in STAGES]).arrange(RIGHT, buff=0.18)
    return boxes.scale(scale).to_edge(UP, buff=0.35)


def card(lines, color=C_BLUE, width=None, size=24, title=None, mono=False):
    make = M if mono else T
    body = VGroup(*[make(s, size, WHITE if i or not title else color) for i, s in enumerate(
        ([title] if title else []) + list(lines))]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    box = RoundedRectangle(width=width or body.width + 0.6, height=body.height + 0.5, corner_radius=0.15,
                           stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.06)
    body.move_to(box)
    return VGroup(box, body)


def hbar(value, vmax, length, color, height=0.42, op=0.85):
    w = max(length * value / vmax, 0.03)
    return Rectangle(width=w, height=height, stroke_width=0, fill_color=color, fill_opacity=op)


def note(text, size=18):
    return T(text, size, C_GREY).to_edge(DOWN, buff=0.3)
