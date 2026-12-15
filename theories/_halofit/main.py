#!/usr/bin/env python3
"""Reference fixture: a dark halo fitted to each galaxy beforehand.

It carries a table (halos.json) of three numbers per SPARC galaxy, fitted
offline to the WHOLE observed rotation curve: the amplitude and scale radius
of an NFW halo and a scale of the stellar mass-to-light ratio.  A galaxy is
recognised by inputs that identify it (distance, inclination, disk scale
length, type).  The prediction is then computed from the inputs:

    V^2(r) = V_gas^2 + s (V_disk^2 + V_bulge^2) + A mu(r / r_s) / (r / r_s),   mu(y) = ln(1 + y) - y / (1 + y).

It is the ceiling of galaxies/sparc-rotation-curves for smooth per-galaxy
models, and the reference for what that ceiling costs: every number in the
table is counted as a knob.  It abstains for galaxies it has not been fitted
to and when calibration data are offered (its numbers were fitted to the data
that eval scores).
"""
import json
import math
import sys
from pathlib import Path

TABLE = json.loads((Path(__file__).resolve().parent / "halos.json").read_text())


def key_of(inputs):
    return "|".join(str(inputs[name]) for name in ("distance_mpc", "inclination_deg", "disk_scale_length_kpc", "hubble_type"))


def signed_square(value):
    return value * abs(value)


def answer(request):
    if request["observable"] != "galaxy.rotation_curve":
        return {"id": request["id"], "abstain": "this fixture only knows rotation curves"}
    if request.get("calibration"):
        return {"id": request["id"], "abstain": "fitted beforehand to the very points this eval scores; not a fair entry here"}
    inputs = request["inputs"]
    row = TABLE.get(key_of(inputs))
    if row is None:
        return {"id": request["id"], "abstain": "no halo was fitted to this galaxy"}
    amplitude, scale_radius, stellar_scale = (10.0 ** value for value in row)
    speeds = []
    for radius, gas, disk, bulge in zip(inputs["radius_kpc"], inputs["v_gas_kms"], inputs["v_disk_kms"], inputs["v_bulge_kms"]):
        y = radius / scale_radius
        halo = amplitude * (math.log1p(y) - y / (1.0 + y)) / y
        stars = inputs["upsilon_disk"] * signed_square(disk) + inputs["upsilon_bulge"] * signed_square(bulge)
        speeds.append(math.sqrt(max(signed_square(gas) + stellar_scale * stars + halo, 1.0)))
    return {"id": request["id"], "outputs": {"v_circ_kms": speeds}}


for line in sys.stdin:
    request = json.loads(line)
    if request["type"] == "hello":
        print(json.dumps({"type": "ready"}), flush=True)
    elif request["type"] == "predict":
        print(json.dumps(answer(request)), flush=True)
    elif request["type"] == "bye":
        break
