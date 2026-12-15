#!/usr/bin/env python3
"""Cross-checks of the reductions in _shared.py against the papers.  Run from the repository root:

    python3 evals/lorentz/check_reductions.py

Prints every number quoted in the READMEs of this pack and exits non-zero if a check fails.
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402

from harness import evalspec  # noqa: E402

ctx = evalspec.BuildContext(Path(__file__).resolve().parent / "light-speed-isotropy")
shared = ctx.pack_module()
failures = []


def check(label, condition, detail):
    print(f"{'ok  ' if condition else 'FAIL'} {label}: {detail}")
    if not condition:
        failures.append(label)


print("== rotating cavities (1002.1284, 1412.6954)")
as_printed, mirrored = shared.check_table_iii()
check("amplitude model = printed Table III at the opposite declination", mirrored < 1e-12,
      f"largest difference {mirrored:.1e} (as printed: {as_printed:.2f}, all of it in the four amplitudes odd in declination)")
published = shared.load(ctx, "herrmann2009")["rms_fit"]
for printed_table in (False, True):
    refit = shared.herrmann_cmb_refit(ctx, printed_table=printed_table)
    check(f"refit of the ten amplitudes, {'printed table' if printed_table else 'geometry'}, RA as printed",
          abs(refit["P"] - published["value"]) < refit["sigma_P"] and abs(refit["sigma_P"] / published["sigma"] - 1.0) < 0.15,
          f"({refit['P'] * 1e12:+.1f} +- {refit['sigma_P'] * 1e12:.1f})e-12, chi2 {refit['chi2']:.1f}/{refit['dof']}; published ({published['value'] * 1e12:+.1f} +- {published['sigma'] * 1e12:.1f})e-12")
scan = [shared.herrmann_cmb_refit(ctx, ra_deg=ra)["P"] for ra in range(0, 360, 5)]
print(f"     refit over all right ascensions: {min(scan) * 1e12:+.1f}e-12 to {max(scan) * 1e12:+.1f}e-12")
rows = {"herrmann2009-cmb": shared.herrmann_cmb(ctx), "nagel2015-cmb": shared.nagel_cmb(ctx), "nagel2015-sun": shared.nagel_sun(ctx),
        "herrmann2009-earth": shared.herrmann_earth(ctx)}
for name, row in rows.items():
    beta2 = (row["speed_kms"] / shared.C_KMS) ** 2
    print(f"     {name:20s} v = {row['speed_kms']:9.4f} km/s  A = {row['A']:+.2e} +- {row['sigma_A']:.2e}   dc/c = {row['A'] * beta2:+.2e} +- {row['sigma_A'] * beta2:.2e}"
          f"   rigid ether at {(0.5 - row['A']) / row['sigma_A']:.1e} sigma")
nagel = rows["nagel2015-cmb"]
print(f"     nagel2015-cmb at the printed direction: A = {nagel['at_printed_direction'][0]:+.2e} +- {nagel['at_printed_direction'][1]:.2e}; largest |A/sigma| over right ascension {nagel['max_abs_z_over_ra']:.2f}")
sun = shared.herrmann_sun(ctx, shared.load(ctx, "nagel2015")["experiment"]["earth_orbital_beta"], shared.load(ctx, "nagel2015")["experiment"]["obliquity_deg"])
print(f"     herrmann2009 in the sun frame (not scored): A = {sun['A']:+.1e} +- {sun['sigma_A']:.1e}, chi2 {sun['chi2']:.1f}/{sun['dof']}")

print("== Ives-Stilwell (1409.7951)")
data = shared.load(ctx, "botermann2014")
f = {key: value["value"] for key, value in data["frequencies_mhz"].items() if isinstance(value, dict)}
s = {key: value["sigma"] for key, value in data["frequencies_mhz"].items() if isinstance(value, dict)}
epsilon = math.sqrt(f["nu_a"] * f["nu_p"] / (f["nu_1"] * f["nu_2"])) - 1.0
sigma_epsilon = 0.5 * math.sqrt(sum((s[key] / f[key]) ** 2 for key in f))
check("epsilon recomputed from Table I", abs(epsilon - data["published_result"]["epsilon"]) < 1e-10 and abs(sigma_epsilon - data["published_result"]["sigma"]) < 1e-10,
      f"{epsilon:.2e} +- {sigma_epsilon:.2e}; published {data['published_result']['epsilon']:.1e} +- {data['published_result']['sigma']:.1e}")
for label, budget, total in (("antiparallel", data["budget_mhz"]["antiparallel"], s["nu_a"]), ("parallel", data["budget_mhz"]["parallel"], s["nu_p"])):
    quadrature = math.sqrt(sum(value ** 2 for value in budget.values()))
    check(f"error budget of the {label} laser adds up", abs(quadrature - total) < 0.06, f"{quadrature:.2f} MHz in quadrature, printed total {total} MHz")
k = f["nu_1"] / f["nu_p"]
print(f"     speed from the first resonance: relativistic {(1 - k * k) / (1 + k * k):.4f} c, classical {1 - k:.4f} c; nominal {data['experiment']['beta_nominal']} c")
print(f"     answers: relativistic {f['nu_1'] * f['nu_2'] / f['nu_p']:.2f} MHz, classical {f['nu_2'] / (2 - k):.2f} MHz, measured {f['nu_a']:.2f} MHz")

print("== electrons (1412.2194, 1809.10742)")
for name, row in (("pruttivarasin2015-cmb", shared.pruttivarasin(ctx, "cmb")), ("sanner2019-cmb", shared.sanner_cmb(ctx)), ("pruttivarasin2015-sun", shared.pruttivarasin(ctx, "sun"))):
    beta2 = (row["speed_kms"] / shared.C_KMS) ** 2
    extra = f"; printed direction {row['at_printed_direction'][0]:+.1e} +- {row['at_printed_direction'][1]:.1e}; largest |e/sigma| over RA {row['max_abs_z_over_ra']:.2f}" if "at_printed_direction" in row else f"; chi2 {row['chi2']:.1f}/{row['dof']}"
    print(f"     {name:22s} v = {row['speed_kms']:8.3f} km/s  e = {row['e']:+.2e} +- {row['sigma_e']:.2e}   anisotropy = {row['e'] * beta2:+.2e} +- {row['sigma_e'] * beta2:.2e}{extra}")
velocity = shared.earth_velocity_kms(2014, 3, 20, 17.0)
check("ephemeris: at the March equinox the Earth moves towards -Y", velocity[1] < -27.0 and abs(velocity[0]) < 1.0, f"v = {velocity.round(2)} km/s")

print("== gamma-ray bursts (1305.3463)")
data = shared.load(ctx, "vasileiou2013")
worst = 0.0
for name, burst in data["bursts"].items():
    for order in (1, 2):
        ours = shared.kappa(burst["redshift"], order, data["cosmology"]["omega_m"], data["cosmology"]["omega_lambda"])
        worst = max(worst, abs(ours / burst[f"kappa_{order}"] - 1.0))
check("kappa_1, kappa_2 recomputed from the redshifts", worst < 3e-3, f"largest relative difference from Table I {worst:.1e}")
for row in shared.grb_lags(ctx):
    total = data["total_dispersion_99cl"]
    pv1 = total["n1"][row["name"]]["pv"]
    print(f"     {row['name']}: tau_1 = {row['tau_1']:+.4f} +- {row['sigma_1']:.4f} s/GeV (PairView total, 99%: {pv1[0]} .. {pv1[2]});  tau_2 = {row['tau_2']:+.5f} +- {row['sigma_2']:.5f} s/GeV^2")
planck = data["planck_energy_gev"]
best = [row for row in shared.grb_lags(ctx) if row["name"] == "GRB090510"][0]
print(f"     a linear effect at the Planck energy gives tau_1 = {shared.lag_coefficient(1, best['kappa_1'], planck, best['hubble']):.4f} s/GeV for GRB 090510, {((shared.lag_coefficient(1, best['kappa_1'], planck, best['hubble']) - best['tau_1']) / best['sigma_1']):.1f} sigma")

print("== free fall (0712.0607, 2209.15487)")
elements = shared.element_means(ctx)
experiments = shared.load(ctx, "free_fall")["experiments"]
printed = experiments["eotwash2008"]["baryons_per_u"]
for symbol in ("Be", "Ti"):
    z, n, mass = elements[symbol]
    check(f"baryons per atomic mass unit of {symbol}", abs((z + n) / mass - printed[symbol]) < 5e-5, f"{(z + n) / mass:.6f}; printed {printed[symbol]}")
for name, experiment in experiments.items():
    a = shared.alloy(experiment["body_a"]["composition"], elements)
    b = shared.alloy(experiment["body_b"]["composition"], elements)
    print(f"     {name}: A = (Z {a[0]:.3f}, N {a[1]:.3f}, {a[2]:.4f} u), B = (Z {b[0]:.3f}, N {b[1]:.3f}, {b[2]:.4f} u); difference of baryons per u {(a[0] + a[1]) / a[2] - (b[0] + b[1]) / b[2]:+.3e}")

print("== gravitational-wave polarizations (GWTC-5.0 release)")
total, error = shared.polarization_evidence(ctx)
for key in ("S", "V", "VS", "TS", "TV", "TVS"):
    chi2 = -2.0 * math.log(10.0) * total[key]
    print(f"     {key:3s} against T: log10 B = {total[key]:+6.2f} +- {error[key]:.2f}" + (f"   chi2 = {chi2:5.1f}" if total[key] < 0 else ""))
macros = ctx.data("lvk-gwtc5-tgr-pol/pol_macro.tex").read_text(encoding="utf-8")
block = macros[macros.index("TGRPOLlogBResults"):]
check("totals agree with the release's own macros", all(f"{{{key}}}{{\\unreviewed{{{total[key]:.2f}}}}}" in block for key in ("S", "V", "VS")),
      "S, V, VS of \\TGRPOLlogBResults")

print()
print("all checks passed" if not failures else f"FAILED: {failures}")
sys.exit(1 if failures else 0)
