"""One case per planet, Mercury to Saturn: the largest extra sunward acceleration its perihelion allows."""

PLANETS = [("mercury", "mercury"), ("venus", "venus"), ("earth", "earth-moon-barycentre"),
           ("mars", "mars"), ("jupiter", "jupiter"), ("saturn", "saturn")]
OFF_GRID = ["uranus", "neptune"]          # no bound on this machine: asked, not scored


def build(ctx):
    shared = ctx.pack_module()
    bounds = shared.load(ctx, "fienga2023")["supplementary_perihelion_advance_sigma_mas_per_yr"]["fienga_2011b"]
    elements = shared.load(ctx, "orbital_elements")["planets"]
    cases = []
    for row, body in PLANETS:
        orbit = elements[body]
        a = orbit["semi_major_axis_au"] * shared.AU
        e = orbit["eccentricity"]
        n = shared.mean_motion_rad_s(orbit["sidereal_period_days"])
        rate = shared.mas_per_yr_to_rad_s(bounds[row])
        sigma = abs(shared.uniform_acceleration_of_perihelion_rate(rate, a, e, n))
        cases.append({
            "id": row,
            "inputs": {"gm_m3_s2": shared.GM_SUN, "orbit_radius_m": a},
            "targets": {"extra_acceleration_m_s2": 0.0},
            "sigma": {"extra_acceleration_m_s2": sigma},
            "meta": {"perihelion_bound_mas_per_yr": bounds[row], "eccentricity": e,
                     "newtonian_acceleration_m_s2": shared.GM_SUN / a ** 2,
                     "sigma_over_newtonian": sigma / (shared.GM_SUN / a ** 2)},
        })
    probes = [{"inputs": {"gm_m3_s2": shared.GM_SUN, "orbit_radius_m": elements[body]["semi_major_axis_au"] * shared.AU}}
              for body in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
