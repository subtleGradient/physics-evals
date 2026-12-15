"""One case per mirror pair (Z, N), (N, Z) with N > Z and both masses experimental in AME2020."""


def build(ctx):
    shared = ctx.pack_module()
    table = shared.masses(ctx)
    cases = []
    for (z, n), rich in table.items():
        if n <= z or (n, z) not in table:
            continue
        poor = table[(n, z)]
        cases.append({
            "id": f"{shared.name(z, n, rich.symbol)}_{shared.name(n, z, poor.symbol)}",
            "inputs": {"Z": z, "N": n},
            "targets": {"mirror_difference_mev": round(rich.binding_mev - poor.binding_mev, 9)},
            "sigma": {"mirror_difference_mev": shared.quadrature(rich.sigma_mev, poor.sigma_mev)},
            "split": shared.split_of((z, n), (n, z)),
            "meta": {"A": rich.a, "T": (n - z) / 2},
        })
    cases.sort(key=lambda case: (case["meta"]["A"], case["inputs"]["Z"]))
    estimated = set(shared.estimated_only(ctx))
    unmeasured = sorted((z, n) for z, n in set(table) | estimated
                        if z < n and ((z, n) in estimated or (n, z) in estimated) and ((n, z) in table or (n, z) in estimated))
    return {"cases": cases, "probe_inputs": shared.probes(shared.spread(unmeasured, 30))}
