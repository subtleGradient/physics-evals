"""Two integrals over the quark content of the proton, from three global fits of parton distributions.

Targets are read from data/lhapdf-moments/moments.yaml, which data/lhapdf-moments/reduce.py computes from
the LHAPDF grids in the owner's upload.

Error model (fixed before the numbers were computed, see README): the target is the unweighted mean of
the three independent global fits (CT18, MSHT20, NNPDF4.0).  Its variance is the mean of the three
variances that the fits quote (each by its own prescription, CT18 rescaled from 90% to 68%) plus the
sample variance of the three central values.  The PDF4LHC21 combination is shown in meta and not used,
because it is built from earlier versions of the same three fits.
"""
import numpy as np
import yaml

INDEPENDENT = ["CT18NNLO", "MSHT20nnlo_as118", "NNPDF40_nnlo_as_01180"]


def combine(sets, key):
    central = np.array([sets[name][key]["central"] for name in INDEPENDENT])
    sigma = np.array([sets[name][key]["sigma"] for name in INDEPENDENT])
    return float(central.mean()), float(np.sqrt(np.mean(sigma ** 2) + np.var(central, ddof=1)))


def build(ctx):
    moments = yaml.safe_load(ctx.data("lhapdf-moments/moments.yaml").read_text())
    sets = moments["sets"]

    def shown(key):
        return {name: f"{entry[key]['central']:.4f} +- {entry[key]['sigma']:.4f}" for name, entry in sets.items()}

    momentum, momentum_sigma = combine(sets, "quark_momentum")
    sea, sea_sigma = combine(sets, "sea_asymmetry")
    low, high = moments["x_range_sea"]
    cases = [
        {"id": "quark-momentum", "inputs": {"scale_gev": moments["q_momentum_gev"]},
         "targets": {"quark_momentum_fraction": momentum}, "sigma": {"quark_momentum_fraction": momentum_sigma},
         "meta": {"per_set": shown("quark_momentum"), "gluon_momentum_per_set": shown("gluon_momentum")}},
        {"id": "sea-asymmetry", "inputs": {"scale_gev": moments["q_sea_gev"], "x_min": low, "x_max": high},
         "targets": {"dbar_minus_ubar": sea}, "sigma": {"dbar_minus_ubar": sea_sigma},
         "meta": {"per_set": shown("sea_asymmetry")}},
    ]
    return {"cases": cases}
