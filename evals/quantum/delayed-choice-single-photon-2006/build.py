"""One case, three numbers typed from the paper (data/jacques-2007/jacques2007.yaml).

Error model: 0.1 on each, ours, fixed before any theory was run (eval.yaml, scoring.note).
"""
import yaml

ALLOWANCE = 0.1


def build(ctx):
    typed = yaml.safe_load(ctx.data("jacques-2007/jacques2007.yaml").read_text(encoding="utf-8"))
    targets = {"anticorrelation_alpha": typed["anticorrelation_alpha"]["value"],
               "visibility_closed": typed["visibility_closed"]["value"],
               "visibility_open": 0.0}
    case = {
        "id": "jacques-2007",
        "inputs": {"source": "single-emitter-pulsed", "choice": "after-entry-spacelike",
                   "interferometer_length_m": float(typed["interferometer_length_m"]["value"])},
        "targets": targets,
        "sigma": {name: ALLOWANCE for name in targets},
        "meta": {"printed_errors": {"anticorrelation_alpha": typed["anticorrelation_alpha"]["error"],
                                    "visibility_closed": None,
                                    "open_port_probability": typed["open_port_probability"]["error"]},
                 "open_port_probability": typed["open_port_probability"]["value"],
                 "which_path_information_open_lower_bound": typed["which_path_information_open"]["lower_bound"]},
    }
    # Off-grid questions, asked and not scored: the same with the choice made before the pulse enters, and a longer interferometer.
    probes = [{"inputs": {"source": "single-emitter-pulsed", "choice": "before-entry", "interferometer_length_m": 48.0}},
              {"inputs": {"source": "single-emitter-pulsed", "choice": "after-entry-spacelike", "interferometer_length_m": 480.0}}]
    return {"cases": [case], "probe_inputs": probes}
