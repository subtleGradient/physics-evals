#!/usr/bin/env python3
"""Reads the positions of the first diffraction orders off Fig. 4c and 4d of Juffmann et al. (arXiv:1402.1867).

    python3 data/quantum-lab/digitise_juffmann_fig4.py      (needs pdfimages, Pillow, numpy and the uploads root)

The figure is one embedded bitmap on PDF page 11.  The script finds the horizontal axis of each panel and its
major tick marks (labelled -60, -30, 0, 30, 60 micrometres), fits pixel -> micrometre, and locates the maxima of
the drawn curve (orange in c, green in d) as the columns where the topmost coloured pixel is highest.  It prints
what juffmann2012.yaml holds under 'figure_4'; the YAML is typed from this output, and the reading error stated
there is ours.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness import paths  # noqa: E402

PDF = "18_arxiv-quantum-foundations-papers/matter-wave-double-slit/Juffmann-2012_single-molecule-buildup_1402.1867.pdf"
TICKS_UM = [-60.0, -30.0, 0.0, 30.0, 60.0]


def runs(mask):
    """Centres of the runs of True in a 1-D boolean array."""
    centres, start = [], None
    for index, value in enumerate(list(mask) + [False]):
        if value and start is None:
            start = index
        elif not value and start is not None:
            centres.append(0.5 * (start + index - 1))
            start = None
    return centres


def main():
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["pdfimages", "-f", "11", "-l", "11", "-png", str(paths.uploads_root() / PDF), f"{folder}/fig"], check=True)
        image = np.asarray(Image.open(sorted(Path(folder).glob("fig*.png"))[0]).convert("RGB")).astype(int)
    red, green, blue = image[..., 0], image[..., 1], image[..., 2]
    dark = (red < 90) & (green < 90) & (blue < 90)
    height, width = dark.shape
    first = int(0.7 * height)                                      # the two curve panels are in the lower third
    # the horizontal axis: the row there with the most dark pixels (one line under both panels)
    axis_row = first + int(np.argmax(dark[first:].sum(axis=1)))
    gap = int(np.argmin(dark[axis_row - 40:axis_row - 5].sum(axis=0)[width // 2:width // 2 + 120])) + width // 2   # not used for the fit
    one_below = [x for x in runs(dark[axis_row + 1]) if x > 0.19 * width]      # all tick marks (panel c has major ticks only)
    two_below = [x for x in runs(dark[axis_row + 2]) if x > 0.19 * width]      # panel d: the major ticks are one pixel longer
    ticks = one_below[:5] + two_below[-5:]
    print("axis row", axis_row, "tick columns", [round(t, 1) for t in ticks])
    assert len(ticks) == 10 and ticks[4] < ticks[5], "tick marks not found as expected"
    orange = (red > 180) & (green < 140) & (blue < 110)
    greenish = (green > 100) & (red < 120) & (blue < 110)
    results = {}
    for name, mask, panel_ticks in (("c", orange, ticks[:5]), ("d", greenish, ticks[-5:])):
        slope, intercept = np.polyfit(panel_ticks, TICKS_UM, 1)
        residual = np.max(np.abs(np.polyval([slope, intercept], panel_ticks) - TICKS_UM))
        region = mask[int(0.58 * height):axis_row - 3].copy()
        edge = 0.5 * (ticks[4] + ticks[5])                              # between the two panels
        region[:, :int(edge)] &= name == "c"
        region[:, int(edge):] &= name == "d"
        columns = np.where(region.any(axis=0))[0]
        top = np.array([np.argmax(region[:, x]) for x in columns])      # first coloured row from the top
        position = slope * columns + intercept
        # local maxima of the curve: columns whose top is the highest within 4 micrometres on either side
        half = int(round(4.0 / slope))
        maxima = [i for i in range(half, len(columns) - half) if top[i] == top[i - half:i + half + 1].min()]
        groups = runs(np.isin(np.arange(len(columns)), maxima))           # a flat top is one maximum: take its centre
        found = sorted((float(np.interp(g, np.arange(len(columns)), position)) for g in groups), key=abs)
        side = [x for x in found if abs(x) > 4.0]                          # drop the central maximum
        peaks = sorted(side[:2])                                           # the two nearest the centre: the first orders
        results[name] = peaks
        print(f"panel {name}: {slope:.4f} um per pixel, tick residual {residual:.2f} um, first orders at {peaks[0]:.1f} and {peaks[1]:.1f} um,"
              f" half-separation {0.5 * (peaks[1] - peaks[0]):.1f} um")
    return results


if __name__ == "__main__":
    main()
