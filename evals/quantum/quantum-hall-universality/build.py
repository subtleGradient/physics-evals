"""One case: the quantised Hall resistance of epitaxial graphene against GaAs/AlGaAs on plateau 2 (Janssen et al. 2012)."""
import yaml

HANDLE = 1.0      # plateau number of device B over that of device A; both devices sat on plateau 2


def build(ctx):
    janssen = yaml.safe_load(ctx.data("quantum-lab/quantum_hall.yaml").read_text(encoding="utf-8"))["janssen2012"]
    case = {
        "id": "gaas-vs-graphene-plateau-2",
        "inputs": {"material_a": "GaAs/AlGaAs heterostructure", "material_b": "epitaxial graphene on SiC",
                   "plateau_index_a": float(janssen["plateau"]["value"]), "plateau_index_ratio_b_over_a": HANDLE},
        "targets": {"relative_resistance_difference": janssen["difference"]["value"]},
        "sigma": {"relative_resistance_difference": janssen["combined_sigma"]["value"]},
        "meta": {"definition": janssen["definition"]["value"], "statistical_sigma": janssen["statistical_sigma"]["value"],
                 # R = R_1 / i for any theory in which the plateau resistance is inversely proportional to the plateau
                 # number: [R_a - R_b]/R_a = 1 - 1/ratio, whose derivative with respect to ln(ratio) at ratio = 1 is 1.
                 "null_response": 1.0},
    }
    return {"cases": [case]}
