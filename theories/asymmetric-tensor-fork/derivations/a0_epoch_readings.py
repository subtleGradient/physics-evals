#!/usr/bin/env python3
"""Three readings of the epoch dependence of a0, scored on the lensing evals and on the KMOS3D speeds (not a fit; nothing is retuned).

K  a0/(1+z)   printed (P L1677, L1698; C L1255): the reading the row carries
C  a0         constant
R  a0 (1+z)   the time form of the same box, c/(2 pi t) with t = tau_0/(1+z) (C L187, L889)

Nothing in the repository is touched.  The script builds a scratch root in a temporary directory (copies of
harness/, sdk/ and the fork; links to evals/, data/ and tools/), edits one line of the COPY of modules/medium.py
for each reading and runs the fork there, so that results/ and the tracked module keep reading K throughout.
Run from the repository root:
    python3 theories/asymmetric-tensor-fork/derivations/a0_epoch_readings.py > theories/asymmetric-tensor-fork/derivations/a0_epoch_readings.out
"""
import pathlib
import re
import shutil
import subprocess
import tempfile

root = pathlib.Path(__file__).resolve().parents[3]
printed = "return ctx.constants[\"c\"] ** 2 / (2.0 * math.pi * hubble_radius * (1.0 + redshift))"
readings = {"K  a0/(1+z), printed": printed,
            "C  a0 constant": printed.replace(" * (1.0 + redshift))", ")"),
            "R  a0 (1+z), time form": printed.replace(" * (1.0 + redshift))", ") * (1.0 + redshift)")}
evals = ["galaxies/kids-lensing-rar", "galaxies/lensing-btfr", "galaxies/lensing-circular-velocity", "galaxies/lensing-rar-deprojected",
         "galaxies/kmos3d-peak-speed"]

with tempfile.TemporaryDirectory(prefix="a0-readings-") as scratch:
    scratch = pathlib.Path(scratch)
    for name in ("harness", "sdk"):
        shutil.copytree(root / name, scratch / name, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(root / "pe", scratch / "pe")
    for name in ("evals", "data", "tools"):
        (scratch / name).symlink_to(root / name)
    for name in ("asymmetric-tensor", "asymmetric-tensor-fork"):
        shutil.copytree(root / "theories" / name, scratch / "theories" / name, ignore=shutil.ignore_patterns("__pycache__"))
    medium = scratch / "theories/asymmetric-tensor-fork/modules/medium.py"
    original = medium.read_text()
    assert printed in original
    for label, line in readings.items():
        medium.write_text(original.replace(printed, line))
        print(label)
        for name in evals:
            out = subprocess.run(["python3", "pe", "run", "-t", "asymmetric-tensor-fork", "-e", name, "--no-probes", "--no-board", "-q", "-j", "1"],
                                 cwd=scratch, capture_output=True, text=True)
            rows = [row for row in out.stdout.splitlines() if "asymmetric-tensor-fork" in row]
            for row in rows or [out.stdout[-300:] + out.stderr[-300:]]:
                print("   ", re.sub(r"\s+", " ", row.strip()))
assert printed in (root / "theories/asymmetric-tensor-fork/modules/medium.py").read_text()
print("""
Tully-Fisher evolution, KMOS3D (evals/galaxies/prereg, PR-002): shift of log M_bar at fixed speed, z = 0.9 and 2.3
    measured (published)        -0.44  -0.27     tolerance registered: 0.15, 0.20 dex
    K  predicts +0.279 +0.519   misses by 0.72, 0.79
    C  predicts  0      0       misses by 0.44, 0.27
    R  predicts -0.279 -0.519   misses by 0.16, 0.25
All three fail as registered.""")
