#!/usr/bin/env python3
"""Reads two lengths off Fig. 2 of Bach et al. (arXiv:1210.6243): the spacing of the fringes with both slits open
(panel P12) and the full width at half maximum of the pattern with one slit open (panels P1 and P2).

    python3 data/quantum-lab/digitise_bach_fig2.py      (needs pdfimages, Pillow, numpy and the uploads root)

The thirteen panels of Fig. 2 are thirteen bitmaps on PDF page 7, all 384 pixels wide and on one scale (one
detector, one setting of the magnifying lens).  The paper gives no scale in angle, so only the ratio of the two
lengths means anything.  The panels are false-colour images that saturate in the middle of the stripe; the
script therefore builds each profile from the image rows whose brightest pixel is between 30 and 90 per cent
of full scale (the upper and lower skirts of the stripe).  It prints what bach2013.yaml holds under
'figure_2'; the YAML is typed from this output, and the reading error stated there is ours.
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

PDF = "18_arxiv-quantum-foundations-papers/matter-wave-double-slit/Bach-2013_controlled-double-slit-electrons_1210.6243.pdf"
PANELS = {"P1": 3, "P12": 6, "P2": 9}       # fourth, seventh and tenth panel from the top (mask at 2500, -140, -2500 nm)
FULL = 3 * 255.0


def profile(image):
    gray = image.sum(axis=2)
    gray[44:, 300:] = 0.0                     # the printed label of the mask position
    peak = gray.max(axis=1)
    rows = np.where((peak > 0.3 * FULL) & (peak < 0.9 * FULL))[0]
    line = gray[rows].sum(axis=0)
    line = line - np.median(np.sort(line)[:40])
    smooth = np.convolve(line, np.ones(3) / 3.0, mode="same")
    return smooth / smooth.max(), len(rows)


def crossing(x, y, level, start, step):
    """First crossing of 'level' going from index 'start' in direction 'step', linearly interpolated."""
    i = start
    while y[i + step] > level:
        i += step
    return x[i] + step * (y[i] - level) / (y[i] - y[i + step])


def main():
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["pdfimages", "-f", "7", "-l", "7", "-png", str(paths.uploads_root() / PDF), f"{folder}/fig"], check=True)
        files = sorted(Path(folder).glob("fig*.png"))
        images = {name: np.asarray(Image.open(files[index]).convert("RGB")).astype(float) for name, index in PANELS.items()}
    x = np.arange(384.0)
    widths = {}
    for name in ("P1", "P2"):
        y, rows = profile(images[name])
        centre = int(np.argmax(np.convolve(y, np.ones(31) / 31.0, mode="same")))
        widths[name] = crossing(x, y, 0.5, centre, +1) - crossing(x, y, 0.5, centre, -1)
        print(f"{name}: {rows} unsaturated rows, full width at half maximum {widths[name]:.1f} pixels")
    y, rows = profile(images["P12"])
    maxima = [i for i in range(8, 376) if y[i] == y[i - 7:i + 8].max() and y[i] > 0.3]
    spacings = np.diff(maxima)
    print(f"P12: {rows} unsaturated rows, maxima at pixels {maxima}, spacings {list(spacings)}")
    spacing = (maxima[-1] - maxima[0]) / (len(maxima) - 1)
    width = 0.5 * (widths["P1"] + widths["P2"])
    print(f"fringe spacing {spacing:.2f} pixels over {len(maxima)} maxima; mean single-slit width {width:.1f} pixels; ratio {width / spacing:.2f}")


if __name__ == "__main__":
    main()
