"""Four cases: two rotating-cavity experiments, three hypotheses for the rest frame of a medium."""

HANDLE = 1.0          # matter_to_light_speed_ratio in the real world, as far as anyone has measured


def build(ctx):
    shared = ctx.pack_module()
    rows = [
        ("herrmann2009-cmb", "cmb", "vacuum", shared.herrmann_cmb(ctx)),
        ("nagel2015-cmb", "cmb", "sapphire", shared.nagel_cmb(ctx)),
        ("nagel2015-sun", "sun", "sapphire", shared.nagel_sun(ctx)),
        ("herrmann2009-earth", "earth", "vacuum", shared.herrmann_earth(ctx)),
    ]
    cases = []
    for case_id, frame, cavity, result in rows:
        beta2 = (result["speed_kms"] / shared.C_KMS) ** 2
        output = f"dc_over_c_{frame}"
        cases.append({
            "id": case_id,
            "inputs": {"frame": frame, "lab_speed_kms": round(result["speed_kms"], 6), "cavity": cavity,
                       "matter_to_light_speed_ratio": HANDLE},
            "targets": {output: result["A"] * beta2},
            "sigma": {output: result["sigma_A"] * beta2},
            "meta": {"A": result["A"], "sigma_A": result["sigma_A"], "reduction": result["how"],
                     "rigid_ether_z": (0.5 - result["A"]) / result["sigma_A"],
                     # d(output)/d ln(handle) at handle = 1 for any theory in which the rod is held together by
                     # matter with limiting speed r c:  (b^2/2)(1 - 1/r^2)  ->  b^2.  Checked by the harness.
                     "null_response": beta2},
        })
    return {"cases": cases}
