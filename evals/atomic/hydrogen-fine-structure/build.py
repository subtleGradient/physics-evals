"""j = l + 1/2 minus j = l - 1/2 for every (n, l) of hydrogen where ASD flags both levels as experimental."""
import math


def build(ctx):
    shared = ctx.pack_module()
    proton = shared.nucleus(ctx, 1)
    levels = shared.hydrogen_measured_levels(ctx)
    cases = []
    for n, l in sorted({level[:2] for level in levels}):
        upper, lower = (n, l, l + 0.5), (n, l, l - 0.5)
        if l == 0 or upper not in levels or lower not in levels:
            continue
        a, b = levels[upper], levels[lower]
        cases.append({
            "id": f"H-{n}{shared.L_LETTERS[l]}",
            "inputs": shared.one_electron_inputs(proton, 1, upper, lower),
            "targets": {"energy_cm1": a["level_cm1"] - b["level_cm1"]},
            "sigma": {"energy_cm1": math.hypot(a["unc_cm1"], b["unc_cm1"])},
            "meta": {"interval_mhz": (a["level_cm1"] - b["level_cm1"]) * shared.C_M_S * 1e-4,
                     "sigma_mhz": math.hypot(a["unc_cm1"], b["unc_cm1"]) * shared.C_M_S * 1e-4},
        })
    deuteron = shared.light_nucleus(ctx, "deuteron")
    probes = [
        {"inputs": shared.one_electron_inputs(proton, 1, (6, 1, 1.5), (6, 1, 0.5))},
        {"inputs": shared.one_electron_inputs(proton, 1, (10, 2, 2.5), (10, 2, 1.5))},
        {"inputs": shared.one_electron_inputs(deuteron, 1, (2, 1, 1.5), (2, 1, 0.5))},
    ]
    return {"cases": cases, "probe_inputs": probes}
