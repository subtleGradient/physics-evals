"""Two cases: the shadows of Sgr A* and of M87*, each predicted from a mass-to-distance ratio measured far from the hole."""
import math

# A rotating hole casts a smaller shadow than a static one of the same mass; how much depends on the
# unknown spin and viewing angle.  Theories here answer for a static hole.  Half the published range for
# the Kerr family (Sgr A* paper: 0 to -7.5%) is carried as an error, centred on the static value.
ROTATION_FRACTION = 0.0375

OFF_GRID = [1.0, 20.0, 0.05]      # theta_g in micro-arcseconds; asked, not scored


def build(ctx):
    shared = ctx.pack_module()
    eht = shared.load(ctx, "eht")
    sgr, m87 = eht["sgr_a"], eht["m87"]
    cases = []

    # Sgr A*: the shadow diameter is published (Table 1); theta_g comes from the orbit of the star S0-2.
    diameter, diameter_sigma = shared.symmetric(sgr["shadow_diameter_uas"]["eht_imaging"]["grmhd"])
    theta_vlti, theta_keck = sgr["theta_g_prior_uas"]["vlti"], sgr["theta_g_prior_uas"]["keck"]
    theta = theta_vlti[0]
    # Two groups measure theta_g and differ by 4%: half the difference is the error of the input.
    theta_fraction = math.sqrt((theta_vlti[1] ** 2 + theta_vlti[2] ** 2) / theta ** 2 + (0.5 * (theta_vlti[0] - theta_keck[0]) / theta) ** 2)
    cases.append(shadow_case("sgr-a-star", theta, diameter, diameter_sigma, theta_fraction,
                             {"theta_g_source": "stellar orbits, VLTI/GRAVITY; Keck differs by -4%",
                              "shadow_source": "Table 1, eht-imaging with GRMHD calibration"}))

    # M87*: the paper publishes theta_g(EHT) = ring diameter / calibration factor, with the factor taken from
    # simulations in the Kerr metric.  The corresponding shadow diameter is 6 sqrt(3) theta_g(EHT) by the
    # definition the collaboration uses for Sgr A*.  The far-field theta_g is disputed: stars and gas differ
    # by a factor 1.8.  The input is their midpoint and its error spans both.
    diameter = 6.0 * math.sqrt(3.0) * m87["theta_g_eht_uas"]
    diameter_sigma = 6.0 * math.sqrt(3.0) * m87["theta_g_eht_sigma_uas"]
    stars, stars_sigma = shared.symmetric(m87["theta_g_prior_uas"]["stellar_dynamics"])
    gas, gas_sigma = shared.symmetric(m87["theta_g_prior_uas"]["gas_dynamics"])
    theta = 0.5 * (stars + gas)
    theta_fraction = math.sqrt((0.5 * (stars - gas)) ** 2 + (0.5 * (stars_sigma + gas_sigma)) ** 2) / theta
    cases.append(shadow_case("m87-star", theta, diameter, diameter_sigma, theta_fraction,
                             {"theta_g_source": "midpoint of stellar dynamics (3.62) and gas dynamics (2.05)",
                              "shadow_source": "6 sqrt(3) times theta_g(EHT) = 3.8 +- 0.4"}))
    probes = [{"inputs": {"theta_g_uas": value}, "n": {"shadow_diameter_uas": 1}} for value in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}


def shadow_case(case_id, theta, diameter, diameter_sigma, theta_fraction, meta):
    """The theory is told theta_g as if exact; its uncertainty, and the unknown rotation, go into the error.

    Both scale the prediction of any theory without another length scale, so they are added as fractions
    of the measured diameter.
    """
    sigma = math.sqrt(diameter_sigma ** 2 + (theta_fraction * diameter) ** 2 + (ROTATION_FRACTION * diameter) ** 2)
    meta = dict(meta, sigma_image_uas=diameter_sigma, theta_g_fraction=theta_fraction, rotation_fraction=ROTATION_FRACTION,
                measured_over_static_schwarzschild=diameter / (6.0 * math.sqrt(3.0) * theta))
    return {"id": case_id, "inputs": {"theta_g_uas": theta}, "targets": {"shadow_diameter_uas": diameter},
            "sigma": {"shadow_diameter_uas": sigma}, "meta": meta}
