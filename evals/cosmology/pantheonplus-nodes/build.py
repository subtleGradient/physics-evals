"""One case: Pantheon+ reduced to distance moduli at 20 redshift nodes with their covariance."""


def build(ctx):
    shared = ctx.pack_module()
    nodes = shared.compress_to_nodes_cached(shared.pantheonplus(ctx), shared.PANTHEONPLUS_Z_MIN)
    meta = {"light_curves": nodes["points_compressed"], "chi2_min_of_interpolant": round(nodes["chi2_min"], 2),
            "light_curves_per_interval": nodes["counts"]}
    return {"cases": [shared.sn_case(nodes, "pantheonplus-nodes", meta)]}
