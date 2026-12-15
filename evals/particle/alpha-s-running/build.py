"""The strong coupling against the scale at which it was extracted.

One case per analysis.  The middle of the range (the Z pole and ATLAS at 8 TeV)
is the dev split; the lowest scales (charm, tau) and the highest (ATLAS at
13 TeV) are held out, so that a coupling fitted in the middle is tested by
extrapolation in both directions.
"""
import yaml

ATLAS = [
    # (case id, file, split)
    ("atlas-teec-8tev", "hepdata-alphas/ins1609253_atlas_teec_8tev_alphaQ_teec.yaml", "dev"),
    ("atlas-teec-13tev", "hepdata-alphas/ins2625697_atlas_teec_13tev_table_mmht_teec.yaml", "holdout"),
]
CORRELATED = ("scale", "PDF")          # error labels treated as common to all points of one analysis
SPLIT_OF_TYPED = {"charm-semileptonic": "holdout", "tau-lifetime": "holdout", "z-pole-fit": "dev"}
OFF_GRID = [3.14159, 27.1828, 161.803, 5772.16]     # scales with no extraction in this eval


def build(ctx):
    shared = ctx.pack_module()
    cases = []

    typed = yaml.safe_load(ctx.data("pdg-rpp-typed/alpha_s_points.yaml").read_text())
    for point in typed["points"]:
        cases.append({
            "id": point["id"], "split": SPLIT_OF_TYPED[point["id"]],
            "inputs": {"scale_gev": [point["scale_gev"]]},
            "targets": {"alpha_s": [point["alpha_s"]]},
            "sigma": {"alpha_s": [0.5 * (point["plus"] + point["minus"])]},
            "meta": {"source": f"{point['source']} p.{point['page']}: {point['where']}"},
        })

    scale, value, errors = shared.read_hepdata_table(ctx.data("hepdata-alphas/ins301661_aleph_1990_Table1.yaml"))
    cases.append({
        "id": "aleph-event-shapes-1990", "split": "dev",
        "inputs": {"scale_gev": scale.tolist()},
        "targets": {"alpha_s": value.tolist()},
        "cov": {"alpha_s": shared.alpha_s_block(value, errors, ()).tolist()},
        "meta": {"source": "HEPData ins301661 Table 1"},
    })

    for name, path, split in ATLAS:
        scale, value, errors = shared.read_hepdata_table(ctx.data(path))
        cases.append({
            "id": name, "split": split,
            "inputs": {"scale_gev": scale.tolist()},
            "targets": {"alpha_s": value.tolist()},
            "cov": {"alpha_s": shared.alpha_s_block(value, errors, CORRELATED).tolist()},
            "meta": {"source": path, "points": int(len(value))},
        })

    cases.sort(key=lambda case: case["inputs"]["scale_gev"][0])
    probes = [{"inputs": {"scale_gev": OFF_GRID}, "n": {"alpha_s": len(OFF_GRID)}}]
    return {"cases": cases, "probe_inputs": probes}
