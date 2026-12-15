"""One case per galaxy: the whole rotation curve from the visible matter alone."""


def build(ctx):
    shared = ctx.pack_module()
    values = shared.adopted(ctx)
    cases = []
    for name, row, table in shared.galaxies(ctx):
        modes = shared.error_modes(row, table, values)
        cases.append({
            "id": name,
            "inputs": shared.inputs_of(row, table, values),
            "targets": {"v_circ_kms": table[:, 1].tolist()},
            "cov": {"v_circ_kms": shared.covariance(row, table, values).tolist()},
            "meta": {"quality": row["quality"], "points": int(table.shape[0]),
                     "distance_method": row["distance_method"],
                     "correlated_fraction": {key: float(abs(value).max()) for key, value in modes.items()}},
        })
    return {"cases": cases}
