"""The BIG Bell Test (2018): does it matter who chooses the settings?

Two of its experiments interleaved settings chosen by people with settings from a quantum random number
generator, on the same apparatus in the same run.  The contrast of the source is taken from the trials whose
settings came from the generator; the target is the CHSH value of the trials whose settings came from people.
"""
import math

SQRT8 = 2.0 * math.sqrt(2.0)


def build(ctx):
    shared = ctx.pack_module("_foundations")
    b = shared.numbers(shared.load(ctx, "bell_tests"), "bigbelltest2018")
    cases = []
    # Vienna: photon pairs, polarizers at 0 or 45 degrees (Alice) and 22.5 or 67.5 degrees (Bob); on the sphere
    # the angles double.  The minus sign goes on (Alice 0, Bob 67.5), as for Weihs et al.
    contrast = b["vienna_s_qrng"] / SQRT8
    a0, a1 = b["vienna_alice_bases_deg"]
    b0, b1 = b["vienna_bob_bases_deg"]
    cases.append({
        "id": "vienna-2016-photons-human-settings",
        "inputs": {"setting_a_deg": [2 * a1, 2 * a0], "setting_b_deg": [2 * b0, 2 * b1], "correlation_zz": -contrast, "correlation_xx": -contrast,
                   "readout_fidelity_a": 1.0, "readout_fidelity_b": 1.0, "measurement": "settings typed by people (BIG Bell Test, experiment 4)"},
        "targets": {"chsh_s": b["vienna_s_human"]},
        "sigma": {"chsh_s": shared.quadrature(b["vienna_s_human_sigma"], b["vienna_s_qrng_sigma"])},
        "meta": {"s_with_generator": b["vienna_s_qrng"], "statistical_sigma": b["vienna_s_human_sigma"], "loopholes_open": "detection and locality"},
    })
    # Munich: one atom and one photon.  The atom's two directions are not printed as angles; the arrangement is
    # taken to be the optimal one for the state (our assumption, see README): 0 and 90 against -45 and 45.
    contrast = b["munich_s_qrng"] / SQRT8
    cases.append({
        "id": "munich-2016-atom-photon-human-settings",
        "inputs": {"setting_a_deg": [0.0, 90.0], "setting_b_deg": [45.0, -45.0], "correlation_zz": -contrast, "correlation_xx": -contrast,
                   "readout_fidelity_a": 1.0, "readout_fidelity_b": 1.0, "measurement": "settings typed by people (BIG Bell Test, experiment 6)"},
        "targets": {"chsh_s": b["munich_s_human"]},
        "sigma": {"chsh_s": shared.quadrature(b["munich_s_human_sigma"], b["munich_s_qrng_sigma"])},
        "meta": {"s_with_generator": b["munich_s_qrng"], "statistical_sigma": b["munich_s_human_sigma"], "loopholes_open": "locality (the photon's basis is chosen passively)"},
    })
    return {"cases": cases}
