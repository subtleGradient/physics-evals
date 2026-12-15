"""One case per nuclide and nucleon species: S_n or S_p wherever the neighbouring mass is experimental.

A case asks for exactly one output, so that a theory which knows the neutron
separation energy of a nuclide and not the proton one can answer the first.
"""


def build(ctx):
    shared = ctx.pack_module()
    table = shared.masses(ctx)
    nucleon = shared.Nuclide(0, 0, 1, "", 0.0, 0.0)       # B(1H) = B(n) = 0 by definition
    lookup = dict(table)
    lookup[(1, 0)] = lookup[(0, 1)] = nucleon
    cases = []
    for (z, n), nuclide in table.items():
        for output, tag, neighbour in (("s_n_mev", "n", (z, n - 1)), ("s_p_mev", "p", (z - 1, n))):
            other = lookup.get(neighbour)
            if other is None:
                continue
            involved = [(z, n)] + ([neighbour] if sum(neighbour) >= 2 else [])
            cases.append({
                "id": f"{shared.name(z, n, nuclide.symbol)}:{tag}",
                "inputs": {"Z": z, "N": n},
                "targets": {output: round(nuclide.binding_mev - other.binding_mev, 9)},
                "sigma": {output: shared.quadrature(nuclide.sigma_mev, other.sigma_mev)},
                "split": shared.split_of(*involved),
                "meta": {"A": nuclide.a},
            })
    probes = [{"inputs": {"Z": z, "N": n}, "n": {"s_n_mev": 1, "s_p_mev": 1}} for z, n in shared.spread(shared.estimated_only(ctx), 40)]
    return {"cases": cases, "probe_inputs": probes}
