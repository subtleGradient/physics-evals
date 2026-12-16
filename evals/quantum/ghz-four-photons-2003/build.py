"""One case, one number: the correlation of the fourth GHZ measurement, with the three others as inputs.
Typed numbers in data/zhao-2003/zhao2003.yaml; the sign of the target is explained in eval.yaml."""
import yaml


def build(ctx):
    typed = yaml.safe_load(ctx.data("zhao-2003/zhao2003.yaml").read_text(encoding="utf-8"))
    given = typed["given"]
    common = {"state": "ghz4_hvvh", "convention": "x-linear45-y-circular",
              "given_bases": ",".join(row["basis"] for row in given),
              "given_correlations": [row["visibility"] for row in given],
              "given_errors": [row["error"] for row in given]}
    asked = typed["asked"]
    case = {
        "id": "zhao-2003-xyyx",
        "inputs": dict(common, asked_basis=asked["basis"]),
        "targets": {"correlation": -asked["visibility"]},
        "sigma": {"correlation": asked["error"]},
        "meta": {"local_realism_lower_bound": sum(row["visibility"] for row in given) - 2.0,
                 "mabk_value_not_scored": [typed["mabk"]["value"], typed["mabk"]["error"], typed["mabk"]["local_bound"]]},
    }
    # Off-grid questions, asked and not scored: the other combinations with an even number of y.
    probes = [{"inputs": dict(common, asked_basis=basis)} for basis in ("yyxx", "yxyx", "yxxy", "yyyy")]
    return {"cases": [case], "probe_inputs": probes}
