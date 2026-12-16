"""One case per planet, Mercury to Saturn: the extra sunward acceleration that its fitted supplementary
perihelion advance corresponds to, with the fitted central value (not centred on zero)."""
import yaml

PLANETS = [("mercury", "mercury"), ("venus", "venus"), ("earth", "earth-moon-barycentre"),
           ("mars", "mars"), ("jupiter", "jupiter"), ("saturn", "saturn")]
OFF_GRID = ["uranus", "neptune"]          # no value on this machine: asked, not scored
PER_CENTURY = 100.0


def build(ctx):
    shared = ctx.pack_module()
    numbers = yaml.safe_load(ctx.data("modified-gravity-tests/perihelion_residuals.yaml").read_text(encoding="utf-8"))["hees2017"]["numbers"]
    elements = shared.load(ctx, "orbital_elements")["planets"]
    cases = []
    for row, body in PLANETS:
        advance, half_width = numbers[row]["value"]                      # mas per century
        orbit = elements[body]
        a = orbit["semi_major_axis_au"] * shared.AU
        e = orbit["eccentricity"]
        n = shared.mean_motion_rad_s(orbit["sidereal_period_days"])

        def acceleration(mas_per_century):
            return shared.uniform_acceleration_of_perihelion_rate(shared.mas_per_yr_to_rad_s(mas_per_century / PER_CENTURY), a, e, n)

        cases.append({
            "id": row,
            "inputs": {"gm_m3_s2": shared.GM_SUN, "orbit_radius_m": a},
            "targets": {"extra_acceleration_m_s2": acceleration(advance)},
            "sigma": {"extra_acceleration_m_s2": abs(acceleration(half_width))},
            "meta": {"supplementary_advance_mas_per_century": advance, "half_width_mas_per_century": half_width,
                     "eccentricity": e, "newtonian_acceleration_m_s2": shared.GM_SUN / a ** 2},
        })
    probes = [{"inputs": {"gm_m3_s2": shared.GM_SUN, "orbit_radius_m": elements[body]["semi_major_axis_au"] * shared.AU}}
              for body in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
