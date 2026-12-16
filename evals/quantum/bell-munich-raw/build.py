"""Munich 2016 Bell test recomputed from the event files: the CHSH value of each run and heralded state.

The Zenodo record of Rosenfeld et al. holds, for the runs started on 15 April and 14 June 2016, one line per
valid atom-atom event: the heralded Bell state, the setting and the result at each laboratory.  The paper
fixed 5000 events per heralded state for each run beforehand; the files hold a few more, and the first 5000
of each state in file order reproduce the totals per setting pair and the S values of the paper's Tables S8
and S10 (README).
Nothing is retyped: the CSV files are read directly.
"""
import csv
import math

DIRECTORY = "17_zenodo-quantum-foundations-data/Munich_atoms_Bell-test_Rosenfeld-2017_22936124"
RUNS = {"2016-04-15": "Bell_2016-04-15/Bell_2016-04-15_9_pairs.csv", "2016-06-14": "Bell_2016-06-14/Bell_2016-06-14_16_pairs.csv"}
EVENTS_PER_STATE = 5000           # fixed before each run (Rosenfeld et al., p.4 and Supplement Sec. IV)
SQRT8 = 2.0 * math.sqrt(2.0)
# Setting bit -> direction in spin space, degrees (paper p.2: alpha = 0, alpha' = 90, beta = -45, beta' = 45;
# the assignment of the bits is fixed by the sign pattern of the paper's tables, which the counts reproduce).
ALICE_DEG = {"0": 0.0, "1": 90.0}
BOB_DEG = {"0": -45.0, "1": 45.0}


def read_counts(path, limit=EVENTS_PER_STATE):
    """{state: {(setting_1, setting_2): [n_same, n_different]}} from the first 'limit' events of each state."""
    counts, seen = {}, {}
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        header = next(reader)
        if header[1:6] != ["Bell-state", "setting lab 1", "result lab 1", "setting lab 2", "result lab 2"]:
            raise ValueError(f"unexpected columns in {path}: {header}")
        for row in reader:
            state = row[1]
            if seen.get(state, 0) >= limit:
                continue
            seen[state] = seen.get(state, 0) + 1
            cell = counts.setdefault(state, {}).setdefault((row[2], row[4]), [0, 0])
            cell[0 if row[3] == row[5] else 1] += 1
    return counts


def correlations(table):
    """{(s1, s2): (E, sigma_E)}: E = (same - different) / total, binomial error."""
    out = {}
    for key, (same, different) in table.items():
        total = same + different
        e = (same - different) / total
        out[key] = (e, math.sqrt((1.0 - e * e) / total))
    return out


def chsh(table, state):
    """The paper's S for the state: |E(a,b) + E(a,b')| + |E(a',b) -+ E(a',b')| with the sign that suits it,
    which is |sum of three correlations minus the odd one|: the odd one is (a', b) for Psi- and (a', b') for Psi+."""
    e = correlations(table)
    odd = ("1", "0") if state == "Psi-" else ("1", "1")
    value = sum((-1.0 if key == odd else 1.0) * e[key][0] for key in e)
    return abs(value), math.sqrt(sum(sigma ** 2 for _, sigma in e.values()))


def build(ctx):
    shared = ctx.pack_module("_foundations")
    printed = shared.numbers(shared.load(ctx, "bell_tests"), "rosenfeld2017")
    tables = {run: read_counts(ctx.uploads(f"{DIRECTORY}/{name}")) for run, name in RUNS.items()}
    results = {(run, state): chsh(tables[run][state], state) for run in tables for state in ("Psi-", "Psi+")}

    def pooled(run):                     # event-weighted S of a run over both states, and its error
        (s1, e1), (s2, e2) = results[(run, "Psi-")], results[(run, "Psi+")]
        return 0.5 * (s1 + s2), 0.5 * math.sqrt(e1 ** 2 + e2 ** 2)

    # The contrast handed to a theory is that of the preceding run of the same apparatus, as in quantum/bell-chsh:
    # the printed S of 7 April for the April run, the recomputed S of the April run for the June run.
    previous = {"2016-04-15": (printed["s_2016_04_07"], printed["s_2016_04_07_sigma"]), "2016-06-14": pooled("2016-04-15")}
    cases = []
    for (run, state), (value, sigma) in sorted(results.items()):
        contrast = previous[run][0] / SQRT8
        odd = ("1", "0") if state == "Psi-" else ("1", "1")
        # order Bob's settings so that the minus sign falls on (a1, b1)
        b = [BOB_DEG["1"], BOB_DEG["0"]] if odd == ("1", "0") else [BOB_DEG["0"], BOB_DEG["1"]]
        e = correlations(tables[run][state])
        cases.append({
            "id": f"munich-{run}-{'psi-minus' if state == 'Psi-' else 'psi-plus'}",
            "inputs": {"setting_a_deg": [ALICE_DEG["0"], ALICE_DEG["1"]], "setting_b_deg": b,
                       "correlation_zz": -contrast, "correlation_xx": -contrast if state == "Psi-" else contrast,
                       "readout_fidelity_a": 1.0, "readout_fidelity_b": 1.0,
                       "measurement": f"munich {run}, events heralded as {state}"},
            "targets": {"chsh_s": value},
            "sigma": {"chsh_s": shared.quadrature(sigma, previous[run][1])},
            "meta": {"run": run, "heralded_state": state, "events": sum(sum(cell) for cell in tables[run][state].values()),
                     "statistical_sigma": sigma, "characterisation_sigma": previous[run][1],
                     "correlations": {f"a{k[0]}b{k[1]}": [round(v[0], 4), round(v[1], 4)] for k, v in sorted(e.items())}},
        })
    return {"cases": cases}
