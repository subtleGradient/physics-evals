"""One case per nuclide with 2 <= A <= 16 and an experimental mass in AME2020."""


def build(ctx):
    shared = ctx.pack_module()
    table = shared.masses(ctx)
    cases = []
    for (z, n), nuclide in table.items():
        if nuclide.a > shared.LIGHT_MAX_A:
            continue
        cases.append({
            "id": shared.name(z, n, nuclide.symbol),
            "inputs": {"Z": z, "N": n},
            "targets": {"binding_energy_mev": round(nuclide.binding_mev, 9)},
            "sigma": {"binding_energy_mev": nuclide.sigma_mev},
            "split": shared.split_of((z, n)),
            "meta": {"A": nuclide.a},
        })
    estimated = [pair for pair in shared.estimated_only(ctx) if sum(pair) <= shared.LIGHT_MAX_A]
    nowhere = [(z, n) for z, n in ((1, 7), (2, 9), (7, 2)) if (z, n) not in table]
    return {"cases": cases, "probe_inputs": shared.probes(estimated + nowhere)}
