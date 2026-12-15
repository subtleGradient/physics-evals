"""One case: DES-SN5YR (release 1.3) reduced to distance moduli at 20 redshift nodes."""


def build(ctx):
    shared = ctx.pack_module()
    nodes = shared.compress_to_nodes_cached(shared.des_sn5yr(ctx), shared.DES_Z_MIN)
    meta = {"light_curves": nodes["points_compressed"], "chi2_min_of_interpolant": round(nodes["chi2_min"], 2),
            "light_curves_per_interval": nodes["counts"]}
    return {"cases": [shared.sn_case(nodes, "des-sn5yr-nodes", meta)]}
