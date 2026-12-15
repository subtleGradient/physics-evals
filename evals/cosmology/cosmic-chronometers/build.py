"""One case: Moresco's 15 cosmic-chronometer H(z) measurements with the MM20 covariance."""


def build(ctx):
    shared = ctx.pack_module()
    data = shared.chronometers(ctx)
    return {"cases": [{
        "id": "moresco-bc03",
        "inputs": {"z": data["z"].tolist()},
        "targets": {"H_km_s_Mpc": data["H"].tolist()},
        "cov": {"H_km_s_Mpc": data["cov"]},
        "meta": {"points": int(data["z"].size), "references": sorted(set(data["references"]))},
    }]}
