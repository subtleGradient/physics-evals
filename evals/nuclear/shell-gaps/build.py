"""One case per nuclide: two-neutron and two-proton gaps wherever all three masses are experimental."""
import math


def build(ctx):
    shared = ctx.pack_module()
    table = shared.masses(ctx)
    cases = []
    for (z, n), nuclide in table.items():
        targets, sigma, involved = {}, {}, [(z, n)]
        for output, below, above in (("gap_2n_mev", (z, n - 2), (z, n + 2)), ("gap_2p_mev", (z - 2, n), (z + 2, n))):
            if below not in table or above not in table:
                continue
            lower, upper = table[below], table[above]
            targets[output] = round(2.0 * nuclide.binding_mev - lower.binding_mev - upper.binding_mev, 9)
            sigma[output] = math.sqrt(4.0 * nuclide.sigma_mev ** 2 + lower.sigma_mev ** 2 + upper.sigma_mev ** 2)
            involved += [below, above]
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
