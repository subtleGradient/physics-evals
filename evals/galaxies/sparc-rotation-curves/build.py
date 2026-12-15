"""One case per galaxy: the whole rotation curve from the visible matter alone."""


def build(ctx):
    shared = ctx.pack_module()
    cases = []
    for name, row, table in shared.galaxies(ctx):
        cases.append({
            "id": name,
            "inputs": shared.inputs_of(row, table),
            "targets": {"v_circ_kms": table[:, 1].tolist()},
            "sigma": {"v_circ_kms": table[:, 2].tolist()},
            "corr_frac": {"v_circ_kms": shared.correlated_fraction(row, table)},
            "meta": {"quality": row["quality"], "points": int(table.shape[0])},
        })
    return {"cases": cases}
