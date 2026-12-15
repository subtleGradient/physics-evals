"""Three cases: two trapped-ion experiments; the Ca+ run of one day is asked in two frames."""

HANDLE = 1.0


def build(ctx):
    shared = ctx.pack_module()
    calcium = shared.load(ctx, "pruttivarasin2015")["experiment"]["atom"]
    ytterbium = shared.load(ctx, "sanner2019")["experiment"]["atom"]
    rows = [
        ("pruttivarasin2015-cmb", "cmb", calcium, shared.pruttivarasin(ctx, "cmb")),
        ("sanner2019-cmb", "cmb", ytterbium, shared.sanner_cmb(ctx)),
        ("pruttivarasin2015-sun", "sun", calcium, shared.pruttivarasin(ctx, "sun")),
    ]
    cases = []
    for case_id, frame, atom, result in rows:
        beta2 = (result["speed_kms"] / shared.C_KMS) ** 2
        output = f"kinetic_anisotropy_{frame}"
        cases.append({
            "id": case_id,
            "inputs": {"frame": frame, "lab_speed_kms": round(result["speed_kms"], 6), "atom": atom,
                       "matter_to_light_speed_ratio": HANDLE},
            "targets": {output: result["e"] * beta2},
            "sigma": {output: result["sigma_e"] * beta2},
            "meta": {"e": result["e"], "sigma_e": result["sigma_e"], "reduction": result["how"],
                     "maxwell_ether_z": (1.0 - result["e"]) / result["sigma_e"],
                     # d(output)/d ln(handle) at handle = 1:  b^2 (1 - 1/r^2)  ->  2 b^2.  Checked by the harness.
                     "null_response": 2.0 * beta2},
        })
    return {"cases": cases}
