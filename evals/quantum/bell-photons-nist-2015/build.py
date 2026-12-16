"""One case, one number: the Clauser-Horne ratio of the published run for the paper's five-pulse aggregate,
from NIST's counts.  The same ratio for the three disjoint groups of pulse slots that make up the
aggregate (the centre pulse, the two next to it, the two outer ones) is in the case's meta.

The five earlier runs are listed in the case's meta, not scored (eval.yaml, theory_laden, third entry).
"""
import csv
import math

import yaml

PUBLISHED, PULSES = "xor_3", 5
GROUPS = [(1, None, [6]), (3, 1, [5, 7]), (5, 3, [4, 8])]     # (aggregate, aggregate subtracted, the paper's pulse numbers)
KEYS = [f"n_{pair}_{outcome}" for pair in ("ab", "abp", "apb", "apbp") for outcome in ("pp", "p0", "0p")]
EFFICIENCY_ERROR = 0.003            # printed in the paper for both stations (shalm2015.yaml)
BACKGROUND_RELATIVE_ERROR = 0.2     # ours: the pair probability is printed as "about 5e-4"


def ch_ratio(row):
    """(R, counting error) from one row of counts.csv; fractions of trials per setting pair, Poisson counts."""
    trials = {pair: sum(int(row[f"n_{pair}_{outcome}"]) for outcome in ("pp", "p0", "0p", "00"))
              for pair in ("ab", "abp", "apb", "apbp")}
    n1 = int(row["n_ab_pp"])
    terms = [(int(row["n_abp_p0"]), trials["abp"]), (int(row["n_apb_0p"]), trials["apb"]), (int(row["n_apbp_pp"]), trials["apbp"])]
    numerator = n1 / trials["ab"]
    denominator = sum(n / t for n, t in terms)
    variance = (n1 / trials["ab"] ** 2) / numerator ** 2 + sum(n / t ** 2 for n, t in terms) / denominator ** 2
    return numerator / denominator, (numerator / denominator) * math.sqrt(variance), n1, [n for n, _ in terms], sum(trials.values())


def difference(outer, inner):
    """Counts of the pulse slots in 'outer' and not in 'inner'.  The no-click count of a pair is set so that
    the number of trials per setting pair stays that of the run (a trial is counted in each group)."""
    row = dict(outer)
    for key in KEYS:
        row[key] = int(outer[key]) - (int(inner[key]) if inner else 0)
    for pair in ("ab", "abp", "apb", "apbp"):
        trials = sum(int(outer[f"n_{pair}_{o}"]) for o in ("pp", "p0", "0p", "00"))
        row[f"n_{pair}_00"] = trials - sum(row[f"n_{pair}_{o}"] for o in ("pp", "p0", "0p"))
    return row


def build(ctx):
    typed = yaml.safe_load(ctx.data("nist-bell-2015/shalm2015.yaml").read_text(encoding="utf-8"))
    with open(ctx.data("nist-bell-2015/counts.csv"), encoding="utf-8", newline="") as handle:
        table = list(csv.DictReader(handle))
    by_run = {row["run"]: ch_ratio(row) for row in table if int(row["pulses"]) == PULSES}
    ratio, counting, n1, others, trials = by_run[PUBLISHED]
    published = {int(row["pulses"]): row for row in table if row["run"] == PUBLISHED}
    groups = [ch_ratio(difference(published[outer], published.get(inner))) for outer, inner, _ in GROUPS]
    pair = typed["pair_probability_per_pulse"]["value"]
    angles = typed["angles_deg_from_vertical"]
    inputs = {
        "amplitude_hh": typed["state"]["amplitude_hh"]["value"],
        "amplitude_vv": typed["state"]["amplitude_vv"]["value"],
        "alice_angles_deg": [angles["alice_a"]["value"], angles["alice_a_prime"]["value"]],
        "bob_angles_deg": [angles["bob_b"]["value"], angles["bob_b_prime"]["value"]],
        "efficiency_alice": typed["system_efficiency"]["alice"]["value"],
        "efficiency_bob": typed["system_efficiency"]["bob"]["value"],
        "background_alice_per_pair": typed["background_probability_per_window"]["alice"]["value"] / pair,
        "background_bob_per_pair": typed["background_probability_per_window"]["bob"]["value"] / pair,
        "visibility": typed["visibility"]["diagonal_basis"]["value"],
        "efficiency_error": EFFICIENCY_ERROR,
        "background_relative_error": BACKGROUND_RELATIVE_ERROR,
    }
    case = {
        "id": "published-run-5-pulses",
        "inputs": inputs,
        "targets": {"ch_ratio": ratio},
        "sigma": {"ch_ratio": counting},
        "meta": {"pulse_groups_paper_numbering": [slots for _, _, slots in GROUPS],
                 "group_ratio_and_counting_error": [[round(g[0], 4), round(g[1], 4)] for g in groups],
                 "group_counts_n_pp_ab": [g[2] for g in groups], "group_counts_other_terms": [g[3] for g in groups],
                 "five_pulse_ratio": ratio, "n_pp_ab": n1, "n_p0_abp__n_0p_apb__n_pp_apbp": others, "trials": trials,
                 "counting_error": counting,
                 "excess_over_local_bound_in_counting_sigma": (ratio - 1.0) / counting,
                 "all_runs_ratio_and_counting_error": {run: [round(v[0], 4), round(v[1], 4)] for run, v in by_run.items()}},
    }
    return {"cases": [case]}
