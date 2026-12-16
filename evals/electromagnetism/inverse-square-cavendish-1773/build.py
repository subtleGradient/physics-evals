"""One case: the bound on the exponent of the law of electric force (cavendish_1773).

Target zero; the printed bound on |q| is read as two standard deviations.  The input is the number of
dimensions of space, the symmetry-breaking handle of this null test: with Gauss's law the exponent
excess is d - 3, so d(output)/d ln(d) = 3 at d = 3.  Fixed before any theory was run (see eval.yaml).
"""
import yaml

KEY = "cavendish_1773"


def build(ctx):
    entry = yaml.safe_load(ctx.data("inverse-square-electric/bounds.yaml").read_text(encoding="utf-8"))[KEY]
    numerator, denominator = entry["bound_on_q"]
    bound = numerator / denominator
    case = {
        "id": KEY.replace("_", "-"),
        "inputs": {"space_dimensions": 3.0},
        "targets": {"exponent_excess": 0.0},
        "sigma": {"exponent_excess": bound / 2.0},
        "meta": {"printed_bound": f"{numerator}/{denominator}", "printed": entry["printed"], "null_response": 3.0},
    }
    # Off-grid, asked and not scored: other numbers of dimensions.
    probes = [{"inputs": {"space_dimensions": d}, "n": {"exponent_excess": 1}} for d in (2.0, 4.0)]
    return {"cases": [case], "probe_inputs": probes}
