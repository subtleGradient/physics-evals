"""One case per nuclide: S_n and S_p wherever the neighbouring mass is experimental."""


def build(ctx):
    shared = ctx.pack_module()
    table = shared.masses(ctx)
    nucleon = shared.Nuclide(0, 0, 1, "", 0.0, 0.0)       # B(1H) = B(n) = 0 by definition
    lookup = dict(table)
    lookup[(1, 0)] = lookup[(0, 1)] = nucleon
    cases = []
    for (z, n), nuclide in table.items():
        targets, sigma, involved = {}, {}, [(z, n)]
        for output, neighbour in (("s_n_mev", (z, n - 1)), ("s_p_mev", (z - 1, n))):
            other = lookup.get(neighbour)
            if other is None:
                continue
            targets[output] = round(nuclide.binding_mev - other.binding_mev, 9)
            sigma[output] = shared.quadrature(nuclide.sigma_mev, other.sigma_mev)
            if sum(neighbour) >= 2:
                involved.append(neighbour)
        if not targets:
            continue
        cases.append({
            "id": shared.name(z, n, nuclide.symbol),
            "inputs": {"Z": z, "N": n},
            "targets": targets, "sigma": sigma,
            "split": shared.split_of(*involved),
            "meta": {"A": nuclide.a},
        })
    return {"cases": cases, "probe_inputs": shared.probes(shared.spread(shared.estimated_only(ctx), 40))}
