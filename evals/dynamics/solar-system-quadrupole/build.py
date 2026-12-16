"""One case: the quadrupolar distortion of the Sun's field along the direction to the Galactic centre."""
import yaml

UNIT = 1.0e-27                                  # the paper prints Q2 in units of 1e-27 s^-2
OFF_GRID_FIELD_SCALES = [0.5, 5.0]              # unscored: other external fields, as multiples of the given one


def build(ctx):
    shared = ctx.pack_module()
    numbers = yaml.safe_load(ctx.data("modified-gravity-tests/solar_system_quadrupole.yaml").read_text(encoding="utf-8"))["hees2015"]["numbers"]
    value = {name: entry["value"] for name, entry in numbers.items()}
    target, sigma = value["quadrupole_1e27_s2"] * UNIT, value["quadrupole_sigma_1e27_s2"] * UNIT
    assert abs(target + sigma - value["one_sigma_interval_high_1e27_s2"] * UNIT) < 1e-3 * UNIT       # Table 2 caption

    def inputs(field):
        return {"gm_m3_s2": shared.GM_SUN, "external_acceleration_m_s2": field}

    low, high = value["external_field_low_m_s2"], value["external_field_high_m_s2"]
    case = {
        "id": "cassini-nine-years",
        "inputs": inputs(low),
        "targets": {"quadrupole_s2": target},
        "sigma": {"quadrupole_s2": sigma},
        "meta": {"tracking_years": value["tracking_years"], "other_external_field_m_s2": high},
    }
    probes = [{"inputs": inputs(field), "n": {"quadrupole_s2": 1}}
              for field in [high] + [scale * low for scale in OFF_GRID_FIELD_SCALES]]
    return {"cases": [case], "probe_inputs": probes}
