"""One case: the product of the third column of the Mermin-Peres square for two trapped ions in the singlet state,
given the five other row and column products (Kirchmair et al. 2009, Fig. 2).  Two questions with no measured
answer (another state; another asked set) are asked and not scored."""
import yaml

GIVEN = ["R1", "R2", "R3", "C1", "C2"]


def build(ctx):
    data = yaml.safe_load(ctx.data("contextuality-innsbruck-2009/kirchmair2009.yaml").read_text(encoding="utf-8"))
    singlet = data["singlet"]
    square = ";".join(",".join(row) for row in data["square"]["rows"])
    inputs = {"square": square, "state": "singlet", "given_sets": GIVEN,
              "given_correlations": [singlet[k][0] for k in GIVEN], "given_errors": [singlet[k][1] for k in GIVEN],
              "asked_set": "C3"}
    case = {"id": "singlet", "inputs": inputs,
            "targets": {"correlation": singlet["C3"][0]}, "sigma": {"correlation": singlet["C3"][1]},
            "meta": {"C3_text": singlet["C3_text"]["value"], "X_KS": [singlet["X_KS"]["value"], singlet["X_KS"]["sigma"]]}}
    probes = [{"inputs": dict(inputs, state="up-up", given_correlations=[0.95, 0.94, 0.93, 0.94, 0.95]), "n": {"correlation": 1}},
              {"inputs": dict(inputs, given_sets=["R1", "R2", "R3", "C1", "C3"],
                              given_correlations=[0.92, 0.93, 0.90, 0.90, -0.91], asked_set="C2"), "n": {"correlation": 1}}]
    return {"cases": [case], "probe_inputs": probes}
