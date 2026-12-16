"""Two cases, one per run: the four spin correlators of the Psi-minus sample are scored; the four of the
Psi-plus sample of the same run are offered as calibration.

All analysis choices are in eval.yaml (theory_laden, first entry) and were fixed before the correlators
were computed; the counting is in ../_shared.py.
"""

SCORED, CALIBRATION = "Psi-", "Psi+"
LABEL = {"Psi-": "psi_minus", "Psi+": "psi_plus"}


def inputs_of(shared, run, state):
    return {"run": run, "particle": "spin-1/2", "state": LABEL[state],
            "alice_angles_deg": list(shared.MUNICH_ALICE_DEG), "bob_angles_deg": list(shared.MUNICH_BOB_DEG)}


def build(ctx):
    shared = ctx.pack_module()
    cases = []
    for run in shared.MUNICH_RUNS:
        counts = shared.munich_counts(ctx, run)
        scored, scored_sigma, scored_n = shared.munich_correlators(counts[SCORED])
        cal, cal_sigma, cal_n = shared.munich_correlators(counts[CALIBRATION])
        s = shared.chsh_rosenfeld(scored)
        s_sigma = sum(x * x for x in scored_sigma) ** 0.5
        cases.append({
            "id": f"run-{run}",
            "inputs": inputs_of(shared, run, SCORED),
            "targets": {"correlators": scored},
            "sigma": {"correlators": scored_sigma},
            "calibration": {"inputs": inputs_of(shared, run, CALIBRATION),
                            "targets": {"correlators": cal}, "sigma": {"correlators": cal_sigma}},
            "meta": {"events_per_pair_of_directions": scored_n, "calibration_events": cal_n,
                     "chsh_s": s, "chsh_s_sigma": s_sigma,
                     "chsh_s_calibration": shared.chsh_rosenfeld(cal),
                     "note": "S = |E1 + E2| + |E3 - E4| (the paper's Eq. 1); any local model has S <= 2"},
        })
    # Off-grid questions, asked and not scored: other directions, no calibration.
    probes = [{"inputs": {"run": "none", "particle": "spin-1/2", "state": state, "alice_angles_deg": [0.0, 90.0],
                          "bob_angles_deg": [bob, bob + 90.0]}, "n": {"correlators": 4}}
              for state in ("psi_minus", "psi_plus") for bob in (0.0, 30.0)]
    return {"cases": cases, "probe_inputs": probes}
