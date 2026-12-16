"""One case per white dwarf with a dynamical mass.  Skipped (DataMissing) until data/white-dwarfs/measured.yaml exists.

The file is typed from published tables by the procedure in data/white-dwarfs/TEMPLATE.yaml.  Nothing in
this directory or in data/ holds a measured value today.  The error model below was written before any
did; see theory_laden in eval.yaml.
"""
import math
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from harness.evalspec import DataMissing, EvalError  # noqa: E402

FILE = "white-dwarfs/measured.yaml"
REQUIRED = ("name", "mass_msun", "mass_sigma_msun", "radius_rsun", "radius_sigma_rsun", "effective_temperature_k",
            "source", "where", "typed_by")
MINIMUM_STARS = 3          # fewer cannot give a slope and a check of it


def log_slope(masses, radii):
    """Least-squares slope of ln R on ln M, unweighted."""
    x, y = [math.log(mass) for mass in masses], [math.log(radius) for radius in radii]
    mean_x, mean_y = sum(x) / len(x), sum(y) / len(y)
    return sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y)) / sum((a - mean_x) ** 2 for a in x)


def build(ctx):
    try:
        path = ctx.data(FILE)
    except EvalError:
        raise DataMissing(f"no measured white-dwarf masses and radii on this machine: data/{FILE} is absent "
                          f"(see data/white-dwarfs/TEMPLATE.yaml for what to supply)") from None
    stars = yaml.safe_load(Path(path).read_text(encoding="utf-8"))["stars"]
    for star in stars:
        missing = [key for key in REQUIRED if star.get(key) in (None, "")]
        if missing:
            raise EvalError(f"data/{FILE}: {star.get('name', '?')} lacks {', '.join(missing)}")
    if len(stars) < MINIMUM_STARS:
        raise EvalError(f"data/{FILE}: {len(stars)} stars; the error model needs at least {MINIMUM_STARS}")
    slope = log_slope([star["mass_msun"] for star in stars], [star["radius_rsun"] for star in stars])
    cases = []
    for star in stars:
        mass, radius = star["mass_msun"], star["radius_rsun"]
        from_mass = abs(slope) * radius * star["mass_sigma_msun"] / mass
        cases.append({
            "id": star["name"].lower().replace(" ", "-"),
            "inputs": {"mass_msun": mass, "nucleons_per_electron": star.get("nucleons_per_electron", 2.0),
                       "effective_temperature_k": star["effective_temperature_k"]},
            "targets": {"radius_rsun": radius},
            "sigma": {"radius_rsun": math.hypot(star["radius_sigma_rsun"], from_mass)},
            "meta": {"radius_sigma_published_rsun": star["radius_sigma_rsun"], "radius_sigma_from_mass_rsun": from_mass,
                     "slope_of_the_data": slope, "source": star["source"], "where": star["where"],
                     "typed_by": star["typed_by"], "reread_by": star.get("reread_by") or "NOT RE-READ"},
        })
    return {"cases": cases}
