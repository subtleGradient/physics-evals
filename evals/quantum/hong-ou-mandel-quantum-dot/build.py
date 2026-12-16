"""One case, one number: the zero-delay coincidence peak of hom.txt over the mean of the reference peaks.

The reduction and its error model are in evals/quantum/_photon_peaks.py; they were fixed before any window
of the file was summed.  No number is typed here except the allowance and the labels of the question.
"""
ALLOWANCE = 0.05          # one tenth of the gap between the ideal single-emitter answer and the classical bound (eval.yaml)
FIRST_REFERENCE = 2
FOLDER = "quantum-dot-hollow-core-fibre"


def build(ctx):
    peaks = ctx.pack_module("_photon_peaks")
    areas = peaks.peak_areas(*peaks.read_histogram(ctx.data(f"{FOLDER}/hom.txt")))
    assert sorted(areas) == list(range(-13, 14)), sorted(areas)
    out = peaks.zero_delay_ratio(areas, FIRST_REFERENCE, ALLOWANCE)
    far = [a for k, a in areas.items() if abs(k) >= 2]
    replicate = peaks.zero_delay_ratio(peaks.peak_areas(*peaks.read_histogram(ctx.data(f"{FOLDER}/hom_with_laser.txt"))),
                                       FIRST_REFERENCE, ALLOWANCE)
    inputs = {"source": "single-emitter-pulsed", "arrangement": "delay-interferometer", "overlap": "identical", "peak": 0,
              "first_reference_peak": FIRST_REFERENCE, "repetition_period_ps": float(peaks.PERIOD_PS)}
    case = {
        "id": "zenodo-18234291-hom",
        "inputs": inputs,
        "targets": {"ratio": out["ratio"]},
        "sigma": {"ratio": out["sigma"]},
        "meta": dict(out,
                     first_side_ratio=(areas[-1] + areas[1]) / 2.0 / (sum(far) / len(far)),
                     visibility_if_ideal_splitters_not_scored=1.0 - 2.0 * out["ratio"],
                     peak_areas={str(k): a for k, a in sorted(areas.items())},
                     with_laser_file_not_scored={key: replicate[key] for key in ("ratio", "sigma_poisson", "zero_delay_counts", "reference_mean_counts")}),
    }
    # Off-grid questions, asked and not scored.
    probes = [{"inputs": dict(inputs, source="coherent-pulsed-random-phase")},
              {"inputs": dict(inputs, peak=1)},
              {"inputs": dict(inputs, overlap="orthogonal")},
              {"inputs": dict(inputs, repetition_period_ps=2.0 * peaks.PERIOD_PS)}]
    return {"cases": [case], "probe_inputs": probes}
