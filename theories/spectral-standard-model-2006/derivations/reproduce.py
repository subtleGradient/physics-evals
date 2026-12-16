#!/usr/bin/env python3
"""Run the module outside the harness and print the quantities the paper prints, side by side.

    python3 derivations/reproduce.py        (from theories/spectral-standard-model-2006)

The right-hand column is typed from arXiv:hep-th/0610241, pp. 54-59.
"""
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import yaml

here = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(here.parent.parent / "sdk" / "python"))
sys.path.insert(0, str(here.parent.parent))
sys.path.insert(0, str(here / "modules"))
import spectral_action  # noqa: E402
from harness.constants import CONSTANTS  # noqa: E402

manifest = yaml.safe_load((here / "theory.yaml").read_text())
ctx = SimpleNamespace(parameters={p["name"]: p["value"] for p in manifest["parameters"]},
                      constants={name: CONSTANTS[name][0] for name in manifest["constants"]})
bare, preferred = spectral_action.run_down(ctx, False), spectral_action.run_down(ctx, True)
y_in = ctx.parameters["top_yukawa_mz_in_higgs_run"]
bare_in, preferred_in = spectral_action.run_down(ctx, False, y_in), spectral_action.run_down(ctx, True, y_in)
rows = [("t = log(Lambda / M_Z)", bare["t"], "34.6 (5.28)"),
        ("g = g2(Lambda)", bare["g"], "0.517 (p. 58)"),
        ("top only: y_t(Lambda)", bare["y_top"], "0.597 (5.28)"),
        ("top only: lambda(Lambda)", bare["lambda_top"], "0.356 (p. 54)"),
        ("top only: lambda(M_Z), own y_t", bare["lambda_low"], "0.241 (p. 55)"),
        ("top only: m_H, own y_t", bare["m_higgs_gev"], "'of the order of 170' (p. 55)"),
        ("top only: lambda(M_Z), y_t(M_Z) = 1", bare_in["lambda_low"], "0.241 (p. 55)"),
        ("top only: m_H, y_t(M_Z) = 1", bare_in["m_higgs_gev"], "'of the order of 170' (p. 55)"),
        ("top only: y_t(M_Z)", bare["y_low"], "1.102 (p. 58)"),
        ("top only: m_top, GeV", bare["m_top_gev"], "173.683 x 1.102 = 191.4 (p. 58)"),
        ("with nu_tau: m_H, own y_t", preferred["m_higgs_gev"], "'around 168' (p. 56)"),
        ("with nu_tau: m_H, y_t(M_Z) = 1", preferred_in["m_higgs_gev"], "'around 168' (p. 56)"),
        ("with nu_tau: y_t(M_Z)", preferred["y_low"], "1.04 (p. 59)"),
        ("with nu_tau: m_top, GeV", preferred["m_top_gev"], "173.683 x 1.04 = 180.6 (p. 59)"),
        ("v = 2 M_W / g2(M_Z), GeV", bare["vev_gev"], "173.683 x sqrt 2 = 245.6 (p. 58)")]
for label, value, printed in rows:
    print(f"{label:38s} {value:10.4f}    paper: {printed}")
