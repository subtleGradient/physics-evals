"""One case per fine-structure level of atomic hydrogen that NIST ASD flags as experimental."""

GROUND = (1, 0, 0.5)


def build(ctx):
    shared = ctx.pack_module()
    proton = shared.nucleus(ctx, 1)
    cases = []
    for level, row in sorted(shared.hydrogen_measured_levels(ctx).items()):
        if level == GROUND:
            continue
        cases.append({
            "id": "H-" + shared.level_name(level),
            "inputs": shared.one_electron_inputs(proton, 1, level, GROUND),
            "targets": {"energy_cm1": row["level_cm1"]},
            "sigma": {"energy_cm1": row["unc_cm1"]},
            "meta": {"asd_value": row["level_text"], "reference": row["reference"]},
        })
    deuteron = shared.light_nucleus(ctx, "deuteron")
    probes = [   # not in the table of measured levels: a theory answers, a table of results cannot
        {"inputs": shared.one_electron_inputs(proton, 1, (7, 1, 1.5), GROUND)},
        {"inputs": shared.one_electron_inputs(proton, 1, (9, 0, 0.5), GROUND)},
        {"inputs": shared.one_electron_inputs(proton, 1, (15, 2, 2.5), GROUND)},
        {"inputs": shared.one_electron_inputs(deuteron, 1, (2, 0, 0.5), GROUND)},
    ]
    return {"cases": cases, "probe_inputs": probes}
