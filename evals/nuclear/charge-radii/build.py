"""One case per nucleus (A >= 2) with a charge radius in the IAEA table."""


def build(ctx):
    shared = ctx.pack_module()
    table = shared.radii(ctx)
    cases = []
    for (z, n), (radius, sigma, symbol) in sorted(table.items()):
        cases.append({
            "id": shared.name(z, n, symbol),
            "inputs": {"Z": z, "N": n},
            "targets": {"charge_radius_fm": radius},
            "sigma": {"charge_radius_fm": sigma},
            "split": shared.split_of((z, n)),
            "meta": {"A": z + n},
        })
    without_radius = sorted(pair for pair in shared.masses(ctx) if pair not in table)
    return {"cases": cases, "probe_inputs": shared.probes(shared.spread(without_radius, 40))}
