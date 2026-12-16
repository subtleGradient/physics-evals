"""Two cases, one per decay mode: signal events in Super-Kamiokande's 306.3 kiloton-years.

The datum is a count (0 events for e+ pi0, 2 for mu+ pi0) over a simulated background, not a limit.
The recipe, fixed in eval.yaml before any theory was run:

  input    exposure_1e33_proton_years = sum over periods of exposure x (efficiency, both momentum boxes)
           x protons per kiloton of water: the number of proton-years in which a decay would have been seen.
  target   observed - expected background (events).
  sigma    a Gaussian stand-in for the Poisson likelihood of the count: with a flat prior on the signal
           s >= 0 the posterior is  e^-(s+b) (s+b)^n ; its 90% upper point s90 is placed 1.2816 sigma
           above the target.  In quadrature: the background's systematic error, and the efficiency's
           systematic error taken at s90 (it multiplies the signal, so it matters only where there is one).

The printed limits are not used.  meta.limit_check_years is exposure / s90, to be compared with them.
"""
import re
import sys
from pathlib import Path

import yaml
from scipy.optimize import brentq
from scipy.special import gammaincc

Z_ONE_SIDED_90 = 1.2815515655446004      # standard normal quantile of 0.90
GRAMS_PER_KILOTON = 1.0e9

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from harness.constants import CONSTANTS  # noqa: E402

AVOGADRO = CONSTANTS["N_A"][0]


def atomic_mass_u(ctx, mass_number, symbol):
    """Atomic mass in u from AME2020 (last two columns: integer part and micro-u)."""
    pattern = re.compile(rf"\s{mass_number}\s+{symbol}\s")
    for line in ctx.data("ame2020/mass_1.mas20.txt").read_text().splitlines()[36:]:
        if pattern.search(line[:24]):
            whole, micro = line[106:123].split()
            return int(whole) + float(micro) * 1e-6
    raise ValueError(f"{mass_number}{symbol} not in AME2020")


def upper_point(count, background, level=0.90):
    """Signal s with posterior probability 'level' below it; flat prior on s >= 0, Poisson count."""
    norm = gammaincc(count + 1, background)
    return brentq(lambda s: gammaincc(count + 1, s + background) - (1 - level) * norm, 0.0, 100.0, xtol=1e-12)


def build(ctx):
    table = yaml.safe_load(ctx.data("superk-proton-decay-2016/table1.yaml").read_text(encoding="utf-8"))
    exposure = table["exposure_kt_yr"]["values"]
    # 1H2 16O; the 0.2% of heavier oxygen and the deuterium change protons per gram by 3 parts in 10^4.
    water_u = 2 * atomic_mass_u(ctx, 1, "H") + atomic_mass_u(ctx, 16, "O")
    protons_per_kt = table["protons_per_water_molecule"] * AVOGADRO * GRAMS_PER_KILOTON / water_u
    cases = []
    for mode, rows in table["modes"].items():
        seen = {box: sum(eff * kt for eff, kt in zip(rows["efficiency_percent"][box]["values"], exposure)) / 100.0
                for box in ("low_ptot", "high_ptot")}                      # kiloton-years in which a decay is seen
        effective_kt_yr = seen["low_ptot"] + seen["high_ptot"]
        count = sum(rows["observed_events"]["low_ptot"]["values"]) + sum(rows["observed_events"]["high_ptot"]["values"])
        background = rows["background_total"]["all"]
        s90 = upper_point(count, background)
        target = count - background
        sigma_count = (s90 - target) / Z_ONE_SIDED_90
        systematic = rows["systematic_percent"]
        # the larger (SK-IV) background systematic, taken as common to the periods and to the two boxes
        sigma_background = sum(systematic["background_sk4"][box] / 100.0 * rows["background_total"][box]
                               for box in ("low_ptot", "high_ptot"))
        # efficiency systematics of the two boxes taken as fully correlated
        efficiency_fraction = sum(systematic["efficiency"][box] / 100.0 * seen[box] for box in seen) / effective_kt_yr
        sigma = (sigma_count ** 2 + sigma_background ** 2 + (efficiency_fraction * s90) ** 2) ** 0.5
        proton_years = effective_kt_yr * protons_per_kt
        cases.append({
            "id": mode.replace("+ ", "-plus-"),
            "inputs": {"decay_mode": f"p -> {mode}", "exposure_1e33_proton_years": round(proton_years / 1e33, 3)},
            "targets": {"signal_events": target},
            "sigma": {"signal_events": sigma},
            "meta": {"observed_events": count, "expected_background_events": background,
                     "efficiency_weighted_exposure_kt_yr": round(effective_kt_yr, 2),
                     "protons_per_kiloton": protons_per_kt,
                     "signal_upper_point_90": round(s90, 4),
                     "sigma_parts": {"count": round(sigma_count, 4), "background": round(sigma_background, 4),
                                     "efficiency_at_upper_point": round(efficiency_fraction * s90, 4)},
                     "limit_check_years": proton_years / s90,
                     "printed_limit_years_not_used": rows["printed_limit_years"]["value"]},
        })
    # Off-grid questions, asked and not scored: ten times the exposure (the next generation of detectors).
    probes = [{"inputs": dict(case["inputs"], exposure_1e33_proton_years=round(10 * case["inputs"]["exposure_1e33_proton_years"], 2))}
              for case in cases]
    return {"cases": cases, "probe_inputs": probes}
