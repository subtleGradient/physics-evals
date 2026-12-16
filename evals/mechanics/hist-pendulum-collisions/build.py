"""Newton's pendulum trials on the collision of bodies (Principia, Scholium to the Laws of Motion), as three questions.

Each of the three worked examples is one case: the motions of the two bodies before they meet and the
motion of the first body after are given, and the motion of the second body after is asked.  The error is
Newton's stated bound of 3 inches referred to the smallest descent he names (8 feet), applied to the largest
motion of the trial, with the rounding of the printed whole numbers added in quadrature.
"""
import math

import yaml

INCHES_PER_FOOT = 12.0
NAMES = ("motion_a_before", "motion_b_before", "motion_a_after")
# Questions with no printed answer (A before, B before, A after).  Round numbers, not data; each can be realized
# by two equal bodies with an elasticity between 0 and 1.
OFF_GRID = [(5.0, 0.0, 1.0), (10.0, -4.0, -1.0), (20.0, 8.0, 10.0)]


def build(ctx):
    spec = yaml.safe_load(ctx.data("hist-principia-collisions/scholium.yaml").read_text(encoding="utf-8"))
    typed = {entry["id"]: entry["value"] for entry in spec["numbers"]}
    relative = float(typed["error_inches"]) / (min(typed["descents_feet"]) * INCHES_PER_FOOT)
    rounding = 1.0 / math.sqrt(12.0)
    a_before, a_loss, a_after, b_after = typed["trial_rest"]
    trials = [("b-at-rest", (float(a_before), 0.0, float(a_after)), float(b_after))]
    a_recedes, b_recedes = typed["trial_contrary_after"]
    # Contrary motions: B comes to meet A (negative); afterwards both recede, that is, each has reversed.
    trials.append(("contrary-motions", (float(typed["trial_contrary_a_before"]), -float(typed["trial_contrary_b_before"]), -float(a_recedes)),
                   float(b_recedes)))
    a_before, b_before, a_after, b_after, transferred = typed["trial_same_way"]
    trials.append(("same-way", (float(a_before), float(b_before), float(a_after)), float(b_after)))
    cases = []
    for identifier, values, target in trials:
        largest = max(abs(values[0]), abs(values[1]))
        sigma = math.hypot(relative * largest, rounding)
        cases.append({"id": identifier, "inputs": dict(zip(NAMES, values)),
                      "targets": {"motion_b_after": target}, "sigma": {"motion_b_after": sigma},
                      "meta": {"sigma_terms": {"three_inches_on_eight_feet": relative * largest, "rounding_of_whole_parts": rounding},
                               "sum_before": values[0] + values[1], "sum_after": values[2] + target}})
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"motion_b_after": 1}} for values in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
