"""Leggett's inequality for nonlocal realistic theories (Groeblacher et al. 2007): one case.

Inputs: the difference angle of the settings on the Poincare sphere and the visibilities of the source in three
bases.  Target: S_NLHV = |E11(phi) + E23(0)| + |E22(phi) + E23(0)| as printed.
"""

OFF_GRID_ANGLES = [0.0, 5.0, 10.0, 18.8, 30.0, 45.0, 90.0]


def build(ctx):
    shared = ctx.pack_module("_foundations")
    g = shared.numbers(shared.load(ctx, "bell_tests"), "groeblacher2007")
    visibility = [g["visibility_hv"], g["visibility_diagonal"], g["visibility_circular"]]
    visibility_sigma = [g["visibility_hv_sigma"], g["visibility_diagonal_sigma"], g["visibility_circular_sigma"]]
    case = {
        "id": "groeblacher-2007-vienna",
        "inputs": {"difference_angle_deg": float(g["difference_angle_deg"]), "visibility": visibility},
        "targets": {"leggett_s": g["s_nlhv"]},
        "sigma": {"leggett_s": g["s_nlhv_sigma"]},
        "meta": {"printed": "S_NLHV = 3.8521 +- 0.0227 at 20 degrees", "chsh_of_the_same_data": g["s_chsh"],
                 "chsh_sigma": g["s_chsh_sigma"], "visibility_sigma": visibility_sigma, "loopholes_open": "detection and locality (no fast switching, coincidences post-selected)"},
    }
    probes = [{"inputs": {"difference_angle_deg": angle, "visibility": [1.0, 1.0, 1.0]},
               "n": {"leggett_s": 1}} for angle in OFF_GRID_ANGLES]
    probes.append({"inputs": {"difference_angle_deg": 20.0, "visibility": [0.9, 0.9, 0.9]}, "n": {"leggett_s": 1}})
    return {"cases": [case], "probe_inputs": probes}
