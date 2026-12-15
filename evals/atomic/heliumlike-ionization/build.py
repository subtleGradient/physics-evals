"""Ground-level ionization energy of the two-electron ions Li+, Be2+, B3+, C4+ (ASD reference values)."""


def build(ctx):
    shared = ctx.pack_module()
    table = shared.asd_ionization(ctx)
    cases = []
    for z in range(3, 7):
        case = shared.ground_ionization_case(ctx, z, 2, table)
        if case["meta"]["flag"] != "calculated":
            raise ValueError(f"{case['id']}: expected a parenthesised (calculated) value, found {case['meta']['flag']}")
        cases.append(case)
    probes = [
        {"inputs": shared.ionization_inputs(shared.nucleus(ctx, 3, 6), 3, 2, 1, 0, 1, 0)},     # 6Li+
        {"inputs": shared.ionization_inputs(shared.nucleus(ctx, 5, 10), 5, 2, 1, 0, 1, 0)},    # 10B3+
        {"inputs": shared.ionization_inputs(shared.nucleus(ctx, 1), 1, 2, 1, 0, 1, 0)},        # H-
    ]
    return {"cases": cases, "probe_inputs": probes}
