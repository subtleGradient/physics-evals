"""One case: the four spin correlators of the 245 trials of the Delft 2015 Bell test.

Counts typed from Fig. 4a of the paper (data/delft-bell-2015/hensen2015.yaml); binomial errors from
../_shared.py.  No calibration sample is offered: the paper's characterization data are figures.
"""
import yaml


def build(ctx):
    shared = ctx.pack_module()
    typed = yaml.safe_load(ctx.data("delft-bell-2015/hensen2015.yaml").read_text(encoding="utf-8"))
    angles = typed["readout_angles_from_z_in_units_of_pi"]
    epsilon = angles["epsilon"]
    alice = [180.0 * angles["a0"], 180.0 * angles["a1"]]
    bob = [round(180.0 * (angles["b0_without_epsilon"] - epsilon), 6), round(180.0 * (angles["b1_without_epsilon"] + epsilon), 6)]
    rows = {tuple(row["inputs"]): row for row in typed["counts"]}
    order = [(0, 0), (0, 1), (1, 0), (1, 1)]
    pairs = [shared.correlator(rows[key]["correlated"], rows[key]["anticorrelated"]) for key in order]
    correlators, sigma = [pair[0] for pair in pairs], [pair[1] for pair in pairs]
    trials = sum(row["correlated"] + row["anticorrelated"] for row in typed["counts"])
    wins = sum(rows[key]["anticorrelated"] if key == (1, 1) else rows[key]["correlated"] for key in order)
    s = correlators[0] + correlators[1] + correlators[2] - correlators[3]
    assert trials == typed["checks"]["trials"]["value"] and wins == typed["checks"]["wins"]["value"]
    assert abs(s - typed["checks"]["chsh_s"]["value"]) < 0.005
    inputs = {"run": "delft-2015", "particle": "spin-1/2", "state": "psi_minus",
              "alice_angles_deg": alice, "bob_angles_deg": bob}
    case = {
        "id": "delft-2015",
        "inputs": inputs,
        "targets": {"correlators": correlators},
        "sigma": {"correlators": sigma},
        "meta": {"trials": trials, "trials_per_pair_of_inputs": [rows[key]["correlated"] + rows[key]["anticorrelated"] for key in order],
                 "chsh_s": s, "chsh_s_sigma": sum(x * x for x in sigma) ** 0.5, "wins": wins,
                 "printed_s_not_used": [typed["checks"]["chsh_s"]["value"], typed["checks"]["chsh_s"]["error"]],
                 "note": "S = E1 + E2 + E3 - E4; any local model has S <= 2"},
    }
    # Off-grid questions, asked and not scored: the same state at other directions.
    probes = [{"inputs": dict(inputs, run="none", bob_angles_deg=[b, b + 90.0]), "n": {"correlators": 4}} for b in (0.0, 30.0)]
    return {"cases": [case], "probe_inputs": probes}
