"""Five cases: the post-Newtonian coefficients of a rest frame (alpha_1, alpha_2) and of a preferred location (xi)."""

HANDLE = 1.0          # limiting speed of the gravitational field / speed of light, measured to be 1 (dynamics/gw170817-speed)

# case id, output, regime, where the limit is typed, kinematic |d output / d ln handle| at handle = 1 (None: not dictated)
ROWS = [
    ("alpha1-lunar-ranging", "alpha_1", "weak field", ("will2014", "ppn_limits_table_4", "alpha_1_llr", "limit"), None),
    ("alpha1-psr-j1738+0333", "alpha_1", "neutron star", ("will2014", "ppn_limits_table_4", "alpha_1_psr", "limit"), None),
    ("alpha2-solar-spin-axis", "alpha_2", "weak field", ("jacobson2008", "weak_field_limits", "alpha_2"), 2.0),
    ("alpha2-millisecond-pulsars", "alpha_2", "neutron star", ("will2014", "ppn_limits_table_4", "alpha_2", "limit"), 2.0),
    ("xi-millisecond-pulsars", "xi", "neutron star", ("will2014", "ppn_limits_table_4", "xi", "limit"), None),
]


def build(ctx):
    shared = ctx.pack_module()
    typed = shared.own(ctx, "sep_gdot_frames")
    cases = []
    for case_id, output, regime, path, response in ROWS:
        limit = typed
        for key in path:
            limit = limit[key]
        meta = {"limit_as_published": limit, "source": path[0]}
        inputs = {"regime": regime}
        if response is not None:
            # The handle is offered only where kinematics dictates the response to it (the harness
            # probes an input only on the cases that carry it).
            inputs["gravity_to_light_speed_ratio"] = HANDLE
            meta["null_response"] = response
        cases.append({
            "id": case_id,
            "inputs": inputs,
            "targets": {output: 0.0},
            "sigma": {output: float(limit)},
            "meta": meta,
        })
    return {"cases": cases}
