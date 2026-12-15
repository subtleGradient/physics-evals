"""The one measured two-electron ionization energy in the ASD table: the ground level of 4He."""


def build(ctx):
    shared = ctx.pack_module()
    case = shared.ground_ionization_case(ctx, 2, 2, shared.asd_ionization(ctx))
    if case["meta"]["flag"] != "measured":
        raise ValueError("He I ionization energy is no longer flagged as measured")
    helion, proton = shared.light_nucleus(ctx, "helion"), shared.nucleus(ctx, 1)
    probes = [
        {"inputs": shared.ionization_inputs(helion, 2, 2, 1, 0, 1, 0)},                 # 3He
        {"inputs": shared.ionization_inputs(proton, 1, 2, 1, 0, 1, 0)},                 # H-, the electron affinity of hydrogen
        {"inputs": shared.ionization_inputs(shared.nucleus(ctx, 3, 6), 3, 2, 1, 0, 1, 0)},   # 6Li+
    ]
    return {"cases": [case], "probe_inputs": probes}
