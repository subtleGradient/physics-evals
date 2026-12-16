"""NIST 2015, the dataset the paper analyses: the Clauser-Horne ratio from the counts printed in its Table I.

One case, the five-pulse aggregate (the paper's headline).  The sheets of the other aggregates (1, 3, 7 pulses)
are nested in one another and are kept in meta.  Inputs: the published nominal source and apparatus, which
belong to this dataset.
"""
import math


def build(ctx):
    shared = ctx.pack_module("_foundations")
    n = shared.numbers(shared.load(ctx, "bell_tests"), "shalm2015")
    nominal = _nominal(n, pulses=5)
    top, stop = n["table1_5pulse"]
    bound = stop - top                              # N_stop = N(++|ab) + the three terms of the bound (Table I caption)
    ratio = top / bound
    sigma = ratio * math.sqrt(1.0 / top + 1.0 / bound)
    nominal["measurement"] = "the dataset of the paper (Table I, five pulses per trial)"
    others = {}
    for pulses in (1, 3, 7):
        t, s = n[f"table1_{pulses}pulse"]
        others[f"{pulses}_pulses"] = [t, s - t, round(t / (s - t), 4)]
    case = {"id": "shalm-2015-table-1-five-pulses", "inputs": nominal, "targets": {"ch_ratio": ratio}, "sigma": {"ch_ratio": sigma},
            "meta": {"n_pp_ab": top, "n_bound": bound, "other_aggregates_nested": others,
                     "note": "the four setting pairs were used equally often to parts in ten thousand; the counts are not divided by trials per pair, which the paper does not print"}}
    return {"cases": [case]}


def _nominal(n, pulses):
    norm = n["amplitude_hh"] ** 2 + n["amplitude_vv"] ** 2
    return {
        "source_weight_hh": n["amplitude_hh"] ** 2 / norm,
        "source_weight_vv": n["amplitude_vv"] ** 2 / norm,
        "source_coherence": n["visibility_diagonal"],
        "alice_angle_deg": [n["alice_angle_a_deg"], n["alice_angle_a_prime_deg"]],
        "bob_angle_deg": [n["bob_angle_b_deg"], n["bob_angle_b_prime_deg"]],
        "efficiency_alice": n["efficiency_alice"],
        "efficiency_bob": n["efficiency_bob"],
        "pair_probability_per_trial": pulses * n["pair_probability"],
        "background_alice_per_trial": pulses * n["background_alice"],
        "background_bob_per_trial": pulses * n["background_bob"],
    }
