"""nS1/2 - nP1/2 in hydrogen, for every n where ASD flags both levels as experimental."""
import math


def build(ctx):
    shared = ctx.pack_module()
    proton = shared.nucleus(ctx, 1)
    levels = shared.hydrogen_measured_levels(ctx)
    cases = []
    for n in sorted({level[0] for level in levels}):
        upper, lower = (n, 0, 0.5), (n, 1, 0.5)
        if n < 2 or upper not in levels or lower not in levels:
            continue
        s, p = levels[upper], levels[lower]
        cases.append({
            "id": f"H-{n}s1/2-{n}p1/2",
            "inputs": shared.one_electron_inputs(proton, 1, upper, lower),
            "targets": {"energy_cm1": s["level_cm1"] - p["level_cm1"]},
            "sigma": {"energy_cm1": math.hypot(s["unc_cm1"], p["unc_cm1"])},
            "meta": {"interval_mhz": (s["level_cm1"] - p["level_cm1"]) * shared.C_M_S * 1e-4,
                     "sigma_mhz": math.hypot(s["unc_cm1"], p["unc_cm1"]) * shared.C_M_S * 1e-4},
        })
    deuteron = shared.light_nucleus(ctx, "deuteron")
    probes = [
        {"inputs": shared.one_electron_inputs(proton, 1, (5, 0, 0.5), (5, 1, 0.5))},
        {"inputs": shared.one_electron_inputs(proton, 1, (6, 0, 0.5), (6, 1, 0.5))},
        {"inputs": shared.one_electron_inputs(deuteron, 1, (2, 0, 0.5), (2, 1, 0.5))},
    ]
    return {"cases": cases, "probe_inputs": probes}
