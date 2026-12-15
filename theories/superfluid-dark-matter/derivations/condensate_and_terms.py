#!/usr/bin/env python3
"""Numbers behind the README of superfluid-dark-matter (nothing is fitted; dev split only where data are used).

    python3 theories/superfluid-dark-matter/derivations/condensate_and_terms.py > theories/superfluid-dark-matter/derivations/condensate_and_terms.out

1. The coupling alpha implied by the declared a0 and Lambda, and the condensate (radius, central
   density) of a 1e12 Msun halo, for the declared (m, Lambda) and for (1 eV, 1 meV).  These are
   the cross-checks against the formulas recalled from the paper: alpha = 0.86 (Lambda/meV)^(-2/3) and
   R = 45 kpc (M/1e12 Msun)^(1/5) (m/eV)^(-6/5) (Lambda/meV)^(-2/5).
2. galaxies/sparc-rotation-curves, dev split, with the eval's own chi-squared: all three terms
   (as implemented), without the condensate's gravity, and without the phonon force.
3. Share of V^2 that each term supplies at the last measured radius (median over dev galaxies).
4. galaxies/kids-lensing-rar: predicted over measured 4 G DeltaSigma along radius, and the edge of the
   condensate for each of the four lens samples.  (This eval is one case with no holdout; the
   table is a description of the misfit, not a fit.)

Run from the repository root.
"""
import importlib.util
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(ROOT / "theories" / "superfluid-dark-matter" / "modules"))
os.environ.setdefault("PE_THEORIES", str(ROOT / "theories"))

from harness import constants, evalspec, scoring  # noqa: E402
from harness import theory as theory_module  # noqa: E402
import medium  # noqa: E402
import galaxies  # noqa: E402

MANIFEST = theory_module.load_manifest("superfluid-dark-matter")


class Ctx:
    constants = constants.select(MANIFEST["constants"])
    parameters = {entry["name"]: entry["value"] for entry in MANIFEST["parameters"]}
    calibration = None
    outputs = {}


KPC = 1e3 * Ctx.constants["pc"]
MSUN_PER_KPC3 = Ctx.constants["GM_sun"] / Ctx.constants["G"] / KPC ** 3


def part_one():
    print("1. numbers of the medium")
    print(f"   reduced Planck energy = {medium.reduced_planck_energy_ev(Ctx):.4e} eV")
    print(f"   alpha = (a0 M_Pl / Lambda^2)^(1/3) = {medium.phonon_coupling(Ctx):.3f}   for a0 = {Ctx.parameters['a0_m_s2']:.1e} m/s^2, Lambda = {Ctx.parameters['Lambda_meV']} meV")
    print(f"   Lane-Emden n = 1/2: surface at x_1 = {medium.SURFACE:.4f}, central over mean density = {medium.SURFACE ** 3 / (3 * medium._MASS_AT_SURFACE):.4f}")
    declared = dict(Ctx.parameters)
    for m_ev, scale in ((declared["m_eV"], declared["Lambda_meV"]), (1.0, 1.0)):
        Ctx.parameters = dict(declared, m_eV=m_ev, Lambda_meV=scale)
        alpha = medium.phonon_coupling(Ctx)
        radius, central = medium.condensate(1e12 * Ctx.constants["GM_sun"], Ctx)
        recalled = 45.0 * m_ev ** (-6 / 5) * scale ** (-2 / 5)
        print(f"   m = {m_ev} eV, Lambda = {scale} meV:  alpha = {alpha:.3f} (recalled formula {0.86 * scale ** (-2 / 3):.3f});"
              f"  1e12 Msun condensate: R = {radius / KPC:.1f} kpc (recalled formula {recalled:.0f} kpc, ratio {recalled / (radius / KPC):.4f};"
              f" pi^(1/5) = {np.pi ** 0.2:.4f}),  rho_c = {central:.2e} kg/m^3 = {central / (Ctx.constants['GM_sun'] / Ctx.constants['G']) * KPC ** 3:.2e} Msun/kpc^3")
    Ctx.parameters = declared


def variants(inputs):
    kilometre = 1e3
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) * kilometre for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    squared = gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * KPC
    gm_halo = galaxies.halo_gm(Ctx, galaxies.standard.stellar_mass(inputs))
    edge, _ = medium.condensate(gm_halo, Ctx)
    phonon = (radius < edge) * galaxies.phonon_acceleration(squared / radius, Ctx) * radius
    halo = gm_halo * medium.enclosed_fraction(radius / edge) / radius
    return squared, phonon, halo, edge, gm_halo


def part_two_three():
    evaluation = evalspec.load("galaxies/sparc-rotation-curves")
    prior = evaluation.spec["outputs"]["v_circ_kms"]["prior"]
    dev = [case for case in evaluation.cases if case["split"] == "dev"]
    print(f"\n2. galaxies/sparc-rotation-curves, dev split ({len(dev)} galaxies): pooled chi2/n and median galaxy chi2/n")
    shares, edges, halos = [], [], []
    for label, use in (("baryons + phonon force + condensate gravity (as implemented)", (1, 1)), ("baryons + phonon force", (1, 0)),
                       ("baryons + condensate gravity", (0, 1))):
        total, n, per_case = 0.0, 0, []
        for case in dev:
            squared, phonon, halo, edge, gm_halo = variants(case["inputs"])
            model = np.sqrt(np.maximum(squared + use[0] * phonon + use[1] * halo, 1e6)) / 1e3
            target = np.asarray(case["targets"]["v_circ_kms"], dtype=float)
            block = scoring.score_block(target, scoring.case_covariance(case, "v_circ_kms", target), model, prior)
            total, n = total + block["chi2"], n + block["n"]
            per_case.append(block["chi2"] / block["n"])
            if use == (1, 1):
                whole = squared[-1] + phonon[-1] + halo[-1]
                shares.append((squared[-1] / whole, phonon[-1] / whole, halo[-1] / whole))
                edges.append(edge / KPC)
                halos.append(gm_halo / Ctx.constants["GM_sun"])
        print(f"   {label:62s} pooled {total / n:6.2f}   median {np.median(per_case):5.2f}")
    shares = np.array(shares)
    print("\n3. share of V^2 at the last measured radius, median over dev galaxies (10th-90th percentile)")
    for name, column in zip(("baryons", "phonon force", "condensate gravity"), shares.T):
        print(f"   {name:20s} {np.median(column):.2f}  ({np.percentile(column, 10):.2f}-{np.percentile(column, 90):.2f})")
    print(f"   condensate edge: median {np.median(edges):.0f} kpc ({np.min(edges):.0f}-{np.max(edges):.0f});  halo mass: median {np.median(halos):.1e} Msun"
          f" ({np.min(halos):.1e}-{np.max(halos):.1e})")


def part_four():
    evaluation = evalspec.load("galaxies/kids-lensing-rar")
    case = evaluation.cases[0]
    inputs = case["inputs"]
    Ctx.outputs = {"g_lens_m_s2": {}}
    answer = galaxies.lensing_acceleration(inputs, Ctx)["g_lens_m_s2"]
    target = np.asarray(case["targets"]["g_lens_m_s2"], dtype=float)
    g_bar = np.asarray(inputs["g_bar_m_s2"], dtype=float)
    baryons = np.asarray(inputs["baryonic_mass_msun"], dtype=float)
    stars = np.asarray(inputs["stellar_mass_msun"], dtype=float)
    print("\n4. galaxies/kids-lensing-rar: predicted / measured 4 G DeltaSigma")
    for mass in np.unique(baryons):
        chosen = baryons == mass
        radius = np.sqrt(Ctx.constants["GM_sun"] * mass / g_bar[chosen]) / KPC
        gm_halo = galaxies.halo_gm(Ctx, float(stars[chosen][0]), inputs["redshift_lens"])
        edge, _ = medium.condensate(gm_halo, Ctx)
        order = np.argsort(radius)
        ratio = (answer[chosen] / target[chosen])[order]
        print(f"   baryons {mass:.2e} Msun, halo {gm_halo / Ctx.constants['GM_sun']:.2e} Msun, condensate edge {edge / KPC:.0f} kpc:")
        print("      R [kpc]   " + " ".join(f"{value:6.0f}" for value in radius[order]))
        print("      pred/meas " + " ".join(f"{value:6.2f}" for value in ratio))


if __name__ == "__main__":
    part_one()
    part_two_three()
    part_four()
