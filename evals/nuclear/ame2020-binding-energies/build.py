"""One case per nuclide with A >= 17 and an experimental mass in AME2020."""


def build(ctx):
    shared = ctx.pack_module()
    cases = []
    for (z, n), nuclide in shared.masses(ctx).items():
        if nuclide.a <= shared.LIGHT_MAX_A:
            continue
        cases.append({
            "id": shared.name(z, n, nuclide.symbol),
            "inputs": {"Z": z, "N": n},
            "targets": {"binding_energy_mev": round(nuclide.binding_mev, 9)},
            "sigma": {"binding_energy_mev": nuclide.sigma_mev},
            "split": shared.split_of((z, n)),
            "meta": {"A": nuclide.a},
        })
    unmeasured = [pair for pair in shared.estimated_only(ctx) if sum(pair) > shared.LIGHT_MAX_A]
    return {"cases": cases, "probe_inputs": shared.probes(shared.spread(unmeasured, 40))}
