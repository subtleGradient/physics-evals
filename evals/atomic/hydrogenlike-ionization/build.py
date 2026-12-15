"""Ground-level ionization energy of the one-electron ions H, He+, Li2+, Be3+, B4+, C5+ (ASD reference values)."""


def build(ctx):
    shared = ctx.pack_module()
    table = shared.asd_ionization(ctx)
    cases = []
    for z in range(1, 7):
        case = shared.ground_ionization_case(ctx, z, 1, table)
        if case["meta"]["flag"] != "calculated":
            raise ValueError(f"{case['id']}: expected a parenthesised (calculated) value, found {case['meta']['flag']}")
        cases.append(case)
    deuteron, helion = shared.light_nucleus(ctx, "deuteron"), shared.light_nucleus(ctx, "helion")
    alpha_particle = shared.nucleus(ctx, 2)
    probes = [
        {"inputs": shared.ionization_inputs(deuteron, 1, 1, 1, 0, 2, 0.5)},
        {"inputs": shared.ionization_inputs(helion, 2, 1, 1, 0, 2, 0.5)},
        {"inputs": shared.ionization_inputs(alpha_particle, 2, 1, 2, 0, 2, 0.5)},
        {"inputs": shared.ionization_inputs(shared.nucleus(ctx, 3, 6), 3, 1, 1, 0, 2, 0.5)},
    ]
    return {"cases": cases, "probe_inputs": probes}
