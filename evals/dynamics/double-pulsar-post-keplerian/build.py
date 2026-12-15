"""Three cases, one system: from the Keplerian description of PSR J0737-3039A/B, three relativistic timing parameters."""

OUTPUTS = [
    # case id, output, key in the typed file, factor to the output's unit, general-relativistic response
    ("periastron-advance", "periastron_advance_deg_per_yr", "periastron_advance_deg_per_yr", 1.0),
    ("einstein-delay", "einstein_delay_s", "einstein_delay_ms", 1.0e-3),
    ("shapiro-range", "shapiro_range_s", "shapiro_range_us", 1.0e-6),
]


def build(ctx):
    shared = ctx.pack_module()
    j = shared.load(ctx, "binary_pulsars")["j0737-3039a"]
    shape, shape_sigma = shared.symmetric(j["shapiro_shape_s"])
    inputs = {
        "orbital_period_d": j["orbital_period_d"][0],
        "eccentricity": j["eccentricity"][0],
        "projected_semi_major_axis_s": j["projected_semi_major_axis_s"][0],
        "mass_ratio": j["mass_ratio"][0],
        "shapiro_shape": shape,
    }
    values = {"period_d": inputs["orbital_period_d"], "e": inputs["eccentricity"], "x_s": inputs["projected_semi_major_axis_s"],
              "mass_ratio": inputs["mass_ratio"], "sin_i": shape}
    sigmas = {"period_d": j["orbital_period_d"][1], "e": j["eccentricity"][1], "x_s": j["projected_semi_major_axis_s"][1],
              "mass_ratio": j["mass_ratio"][1], "sin_i": shape_sigma}

    def masses(period_d, x_s, mass_ratio, sin_i):
        return shared.kepler_masses(period_d, x_s, mass_ratio, sin_i)

    response = {
        "periastron_advance_deg_per_yr": lambda period_d, e, x_s, mass_ratio, sin_i:
            shared.gr_periastron_advance_deg_per_yr(period_d, e, sum(masses(period_d, x_s, mass_ratio, sin_i))),
        "einstein_delay_s": lambda period_d, e, x_s, mass_ratio, sin_i:
            shared.gr_einstein_delay_s(period_d, e, *masses(period_d, x_s, mass_ratio, sin_i)),
        "shapiro_range_s": lambda period_d, e, x_s, mass_ratio, sin_i:
            shared.gr_shapiro_range_s(masses(period_d, x_s, mass_ratio, sin_i)[1]),
    }
    cases = []
    for case_id, output, key, factor in OUTPUTS:
        target, measured_sigma = j[key][0] * factor, j[key][1] * factor
        input_sigma, parts = shared.propagated_sigma(response[output], values, sigmas)
        cases.append({
            "id": case_id,
            "inputs": dict(inputs),
            "targets": {output: target},
            "sigma": {output: (measured_sigma ** 2 + input_sigma ** 2) ** 0.5},
            "meta": {"measured_sigma": measured_sigma, "input_sigma_gr_response": input_sigma, "input_parts": parts,
                     "gr_from_kepler_masses": response[output](**values)},
        })
    return {"cases": cases}
