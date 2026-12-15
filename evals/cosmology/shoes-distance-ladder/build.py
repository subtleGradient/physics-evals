"""One case: Cepheid-calibrated absolute distance moduli of the SH0ES Hubble-flow supernovae at 4 nodes."""


def build(ctx):
    shared = ctx.pack_module()
    nodes = shared.distance_ladder_nodes(ctx)
    case = shared.sn_case(nodes, "shoes-ladder", {
        "hubble_flow_light_curves": nodes["hubble_flow"], "calibrator_light_curves": nodes["calibrators"],
        "absolute_magnitude": round(nodes["absolute_magnitude"], 4),
        "absolute_magnitude_sigma": round(nodes["absolute_magnitude_sigma"], 4),
        "chi2_min_of_interpolant": round(nodes["chi2_min"], 2), "light_curves_per_interval": nodes["counts"]})
    del case["free_offset"]
    return {"cases": [case]}
