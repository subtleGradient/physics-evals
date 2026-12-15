"""One case per nuclide and nucleon species: the two-neutron or two-proton gap wherever all three masses are experimental.

A case asks for exactly one output, so that partial knowledge can be answered.
"""
import math


def build(ctx):
    shared = ctx.pack_module()
    table = shared.masses(ctx)
    cases = []
    for (z, n), nuclide in table.items():
        for output, tag, below, above in (("gap_2n_mev", "2n", (z, n - 2), (z, n + 2)), ("gap_2p_mev", "2p", (z - 2, n), (z + 2, n))):
            if below not in table or above not in table:
                continue
            lower, upper = table[below], table[above]
            cases.append({
                "id": f"{shared.name(z, n, nuclide.symbol)}:{tag}",
                "inputs": {"Z": z, "N": n},
                "targets": {output: round(2.0 * nuclide.binding_mev - lower.binding_mev - upper.binding_mev, 9)},
                "sigma": {output: math.sqrt(4.0 * nuclide.sigma_mev ** 2 + lower.sigma_mev ** 2 + upper.sigma_mev ** 2)},
                "split": shared.split_of((z, n), below, above),
                "meta": {"A": nuclide.a},
            })
    return {"cases": cases, "probe_inputs": shared.probes(shared.spread(shared.estimated_only(ctx), 40))}
