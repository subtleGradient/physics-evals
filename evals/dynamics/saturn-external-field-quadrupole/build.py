"""One case: Q2 from Cassini.  An unscored probe at the source's larger external field."""
import yaml


def build(ctx):
    shared = ctx.pack_module()
    data = yaml.safe_load(ctx.data("cassini-quadrupole/hees2016.yaml").read_text())

    def inputs(field):
        return {"gm_m3_s2": shared.GM_SUN, "external_field_m_s2": field,
                "galactocentric_distance_kpc": data["galactocentric_distance_kpc"]}

    case = {
        "id": "cassini-2014",
        "inputs": inputs(data["external_field_min_m_s2"]),
        "targets": {"quadrupole_q2_s2": data["q2_s2"]},
        "sigma": {"quadrupole_q2_s2": data["q2_sigma_s2"]},
        "meta": {"points": 1},
    }
    return {"cases": [case], "probe_inputs": [{"inputs": inputs(data["external_field_max_m_s2"])}]}
