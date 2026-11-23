from pathlib import Path

import cadquery as cq
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure

from .adapter import (
    DRIVE_HOLE_PITCH_X,
    DRIVE_HOLE_PITCH_Y,
    DRIVE_HOLE_X,
    DRIVE_HOLE_Y,
    DRIVE_TAP_HOLE_DIAMETER,
    DRIVE_THREAD,
    SHEET_THICKNESS,
)

A4_LANDSCAPE_INCHES = (11.69, 8.27)
EDGE_SAMPLES = 48
VIEW_MARGIN = 42.0
CALLOUT_OFFSET = 14.0
DIMENSION_OFFSET = 34.0


def draw_top_view(axes: Axes, shape: cq.Shape) -> None:
    parameters = np.linspace(0, 1, EDGE_SAMPLES)
    for edge in shape.Edges():
        points = edge.positions(parameters)
        axes.plot(
            [p.x for p in points], [p.y for p in points], color="black", linewidth=0.4
        )


def call_out_drive_threads(axes: Axes) -> None:
    label = f"Ø{DRIVE_TAP_HOLE_DIAMETER:g} THRU\n{DRIVE_THREAD} Thread"
    for x in (-DRIVE_HOLE_X, DRIVE_HOLE_X):
        for y in (-DRIVE_HOLE_Y, DRIVE_HOLE_Y):
            axes.annotate(
                label,
                xy=(x, y),
                xytext=(
                    x + np.sign(x) * CALLOUT_OFFSET,
                    y - np.sign(y) * CALLOUT_OFFSET,
                ),
                ha="center",
                va="center",
                fontsize=8,
                arrowprops={"arrowstyle": "->", "linewidth": 0.6},
            )


def dimension(
    axes: Axes, start: tuple[float, float], end: tuple[float, float], text: str
) -> None:
    axes.annotate(
        "", xy=end, xytext=start, arrowprops={"arrowstyle": "<->", "linewidth": 0.6}
    )
    horizontal = start[1] == end[1]
    axes.text(
        (start[0] + end[0]) / 2,
        (start[1] + end[1]) / 2,
        text,
        ha="center",
        va="bottom" if horizontal else "center",
        rotation=0 if horizontal else 90,
        fontsize=8,
        backgroundcolor="white",
    )


def dimension_drive_thread_pitches(axes: Axes) -> None:
    y = DRIVE_HOLE_Y + DIMENSION_OFFSET
    x = -DRIVE_HOLE_X - DIMENSION_OFFSET
    for hole_x in (-DRIVE_HOLE_X, DRIVE_HOLE_X):
        axes.plot([hole_x, hole_x], [DRIVE_HOLE_Y, y], color="black", linewidth=0.3)
    for hole_y in (-DRIVE_HOLE_Y, DRIVE_HOLE_Y):
        axes.plot([-DRIVE_HOLE_X, x], [hole_y, hole_y], color="black", linewidth=0.3)
    dimension(axes, (-DRIVE_HOLE_X, y), (DRIVE_HOLE_X, y), f"{DRIVE_HOLE_PITCH_X:.2f}")
    dimension(axes, (x, -DRIVE_HOLE_Y), (x, DRIVE_HOLE_Y), f"{DRIVE_HOLE_PITCH_Y:.2f}")


def render_drawing(shape: cq.Shape, title: str, path: Path) -> None:
    """Write a PDF drawing of `shape` seen from +Z that specifies the drive mounting threads, their pitches and the sheet thickness."""
    bb = shape.BoundingBox()
    figure = Figure(figsize=A4_LANDSCAPE_INCHES)
    axes = figure.add_subplot()
    draw_top_view(axes, shape)
    call_out_drive_threads(axes)
    dimension_drive_thread_pitches(axes)
    axes.set_xlim(bb.xmin - VIEW_MARGIN, bb.xmax + VIEW_MARGIN)
    axes.set_ylim(bb.ymin - VIEW_MARGIN, bb.ymax + VIEW_MARGIN)
    axes.set_aspect("equal")
    axes.set_axis_off()
    figure.suptitle(title)
    figure.text(
        0.5,
        0.04,
        f"Dimensions in mm. Sheet thickness {SHEET_THICKNESS:g}. "
        f"Tap the four Ø{DRIVE_TAP_HOLE_DIAMETER:g} holes {DRIVE_THREAD} through the sheet.",
        ha="center",
        fontsize=9,
    )
    figure.savefig(path)
