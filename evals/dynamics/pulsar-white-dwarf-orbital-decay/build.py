"""Three pulsars with white-dwarf companions: the orbital period derivative from the masses and the period."""
import math

import yaml

GM_SUN_OVER_C3_S = None        # set from the harness constants in build()


def load(ctx):
    return yaml.safe_load(ctx.data("pulsar-white-dwarf/binaries.yaml").read_text(encoding="utf-8"))


def quadrupole_decay(period_d, m1_s, m2_s):
    """General relativity, circular orbit, masses as G m / c^3 in seconds.  Used ONLY to move the
    uncertainty of the input masses to the data side (see eval.yaml, theory_laden)."""
    n = 2.0 * math.pi / (period_d * 86400.0)
    chirp = (m1_s * m2_s) ** 0.6 / (m1_s + m2_s) ** 0.2
    return -192.0 * math.pi / 5.0 * (chirp * n) ** (5.0 / 3.0)


def rows(ctx):
    shared = ctx.pack_module()
    c = shared.CONSTANTS["c"][0]
    unit = shared.CONSTANTS["GM_sun"][0] / c ** 3
    out = []
    for name, system in load(ctx)["systems"].items():
        if not system["scored"]:
            continue
        m1, m1_up, m1_down = system["pulsar_mass_msun"]
        m2, m2_up, m2_down = system["companion_mass_msun"]
        period = system["orbital_period_d"][0]
        value, sigma_measured = system["pb_dot"]
        # Mass errors symmetrized (mean of + and -) and treated as independent; response of the quadrupole formula.
        reference = quadrupole_decay(period, m1 * unit, m2 * unit)
        step = 1.0e-4
        d1 = (quadrupole_decay(period, m1 * (1 + step) * unit, m2 * unit) - reference) / (m1 * step)
        d2 = (quadrupole_decay(period, m1 * unit, m2 * (1 + step) * unit) - reference) / (m2 * step)
        sigma_inputs = math.hypot(d1 * 0.5 * (m1_up + m1_down), d2 * 0.5 * (m2_up + m2_down))
        out.append({"name": name, "m1": m1, "m2": m2, "period": period, "value": value,
                    "sigma_measured": sigma_measured, "sigma_inputs": sigma_inputs,
                    "sigma": math.hypot(sigma_measured, sigma_inputs), "quadrupole": reference})
    return out


def build(ctx):
    cases = []
    for row in rows(ctx):
        cases.append({
            "id": "PSR-" + row["name"],
            "inputs": {"pulsar_mass_msun": row["m1"], "companion_mass_msun": row["m2"],
                       "orbital_period_d": row["period"], "companion": "white dwarf"},
            "targets": {"orbital_period_derivative": row["value"]},
            "sigma": {"orbital_period_derivative": row["sigma"]},
            "meta": {"sigma_measured": row["sigma_measured"], "sigma_from_input_masses": row["sigma_inputs"]},
        })
    return {"cases": cases}
