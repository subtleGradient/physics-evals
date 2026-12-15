"""Two cases: the scalar spectral index, and the upper limit on the tensor-to-scalar ratio as a null test."""
import yaml

ONE_SIDED_95 = 1.959964      # erf(x / sqrt(2)) = 0.95: a zero-centred Gaussian has 95% of its positive half below 1.96 sigma


def build(ctx):
    planck = yaml.safe_load(ctx.data("planck-2018/cmb_summary.yaml").read_text())["planck_2018_vi"]
    # Unscored questions at other scales: a theory has an answer, a table of the two results does not.
    probes = [{"inputs": {"pivot_k_per_mpc": pivot}, "n": {"n_s": 1, "r": 1}} for pivot in (0.01, 0.1)]
    return {"probe_inputs": probes, "cases": [
        {"id": "scalar-tilt",
         "inputs": {"pivot_k_per_mpc": planck["n_s_pivot_per_mpc"]["value"]},
         "targets": {"n_s": planck["n_s"]["value"]},
         "sigma": {"n_s": planck["n_s"]["sigma"]},
         "meta": {"where": planck["n_s"]["where"]}},
        {"id": "tensor-ratio",
         "inputs": {"pivot_k_per_mpc": planck["r_pivot_per_mpc"]["value"]},
         "targets": {"r": 0.0},
         "sigma": {"r": planck["r_002_with_bk15_bao"]["upper_95"] / ONE_SIDED_95},
         "meta": {"where": planck["r_002_with_bk15_bao"]["where"], "upper_95": planck["r_002_with_bk15_bao"]["upper_95"]}},
    ]}
