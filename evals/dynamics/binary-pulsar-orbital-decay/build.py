"""Two cases: PSR B1913+16 and PSR J0737-3039A.  Timing observables in, the orbital period derivative out."""


def build(ctx):
    shared = ctx.pack_module()
    typed = shared.load(ctx, "binary_pulsars")
    extra = shared.own(ctx, "binary_pulsars_extra")
    cases = []

    # PSR B1913+16: masses are fixed by the periastron advance and the Einstein delay.
    b = typed["b1913+16"]
    inputs = {
        "orbital_period_d": b["orbital_period_d"][0],
        "eccentricity": b["eccentricity"][0],
        "projected_semi_major_axis_s": b["projected_semi_major_axis_s"][0],
        "periastron_advance_deg_per_yr": b["periastron_advance_deg_per_yr"][0],
        "einstein_delay_s": b["einstein_delay_s"][0],
    }
    target, measured_sigma = b["pb_dot_intrinsic"]
    input_sigma, parts = shared.propagated_sigma(
        lambda period_d, e, advance, gamma_s: shared.gr_decay_from_advance_and_einstein_delay(period_d, e, advance, gamma_s),
        {"period_d": inputs["orbital_period_d"], "e": inputs["eccentricity"],
         "advance": inputs["periastron_advance_deg_per_yr"], "gamma_s": inputs["einstein_delay_s"]},
        {"period_d": b["orbital_period_d"][1], "e": b["eccentricity"][1],
         "advance": b["periastron_advance_deg_per_yr"][1], "gamma_s": b["einstein_delay_s"][1]})
    cases.append({
        "id": "b1913+16",
        "inputs": inputs,
        "targets": {"orbital_period_derivative": target},
        "sigma": {"orbital_period_derivative": (measured_sigma ** 2 + input_sigma ** 2) ** 0.5},
        "meta": {"observed": b["pb_dot_observed"], "kinematic_correction": b["pb_dot_galactic"],
                 "measured_sigma": measured_sigma, "input_sigma_gr_response": input_sigma, "input_parts": parts,
                 "gr_value_in_paper": extra["b1913+16"]["gr_pb_dot"][0]},
    })

    # PSR J0737-3039A: masses are fixed by the periastron advance and the Shapiro shape (sin i);
    # the mass ratio is offered too, for theories that cannot use the periastron advance.
    j = typed["j0737-3039a"]
    shape, shape_sigma = shared.symmetric(j["shapiro_shape_s"])
    inputs = {
        "orbital_period_d": j["orbital_period_d"][0],
        "eccentricity": j["eccentricity"][0],
        "projected_semi_major_axis_s": j["projected_semi_major_axis_s"][0],
        "periastron_advance_deg_per_yr": j["periastron_advance_deg_per_yr"][0],
        "shapiro_shape": shape,
        "mass_ratio": j["mass_ratio"][0],
    }
    target, measured_sigma = extra["j0737-3039a"]["pb_dot_gw"]
    input_sigma, parts = shared.propagated_sigma(
        lambda period_d, e, x_s, advance, sin_i: shared.gr_decay_from_advance_and_shape(period_d, e, x_s, advance, sin_i),
        {"period_d": inputs["orbital_period_d"], "e": inputs["eccentricity"], "x_s": inputs["projected_semi_major_axis_s"],
         "advance": inputs["periastron_advance_deg_per_yr"], "sin_i": shape},
        {"period_d": j["orbital_period_d"][1], "e": j["eccentricity"][1], "x_s": j["projected_semi_major_axis_s"][1],
         "advance": j["periastron_advance_deg_per_yr"][1], "sin_i": shape_sigma})
    external, external_sigma = shared.symmetric(j["pb_dot_external"])
    cases.append({
        "id": "j0737-3039a",
        "inputs": inputs,
        "targets": {"orbital_period_derivative": target},
        "sigma": {"orbital_period_derivative": (measured_sigma ** 2 + input_sigma ** 2) ** 0.5},
        "meta": {"observed": j["pb_dot_observed"], "kinematic_correction": [external, external_sigma],
                 "mass_loss_correction": extra["j0737-3039a"]["pb_dot_mass_loss"],
                 "measured_sigma": measured_sigma, "input_sigma_gr_response": input_sigma, "input_parts": parts,
                 "gr_value_in_paper": extra["j0737-3039a"]["gr_pb_dot_total"][0]},
    })
    return {"cases": cases}
