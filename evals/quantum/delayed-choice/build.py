"""Wheeler's delayed-choice experiment with single photons (Jacques et al. 2007): two cases.

closed: the two paths are recombined at the output; the fringe visibility printed is 0.94.
open:   they are not; each detector sees one path, and no modulation is seen.
In both, the configuration was chosen at random after the photon had passed the input beam splitter.
"""

# Made-up arrangements, asked and not scored: (recombined, choice after entry, source g2(0)).
OFF_GRID = [(1, 0, 0.12), (0, 0, 0.12), (1, 1, 0.0), (0, 1, 0.0), (1, 1, 1.0), (0, 1, 1.0)]


def _inputs(recombined, after_entry, g2):
    return {"paths_recombined": recombined, "choice_after_entry": after_entry, "source_g2_zero": g2}


def build(ctx):
    shared = ctx.pack_module("_foundations")
    j = shared.numbers(shared.load(ctx, "delayed_choice"), "jacques2007")
    # Errors are ours (README): the paper prints none for the visibility.  Closed: the whole departure from
    # unity, which the authors attribute to beam overlap and do not quantify.  Open: the printed +-0.01 on
    # detection probabilities of 0.50 bounds a modulation at 0.01 / 0.50.
    closed_sigma = 1.0 - j["visibility_closed"]
    open_sigma = j["open_port_probability_sigma"] / j["open_port_probability"]
    cases = [
        {"id": "jacques-2007-closed", "inputs": _inputs(1, 1, j["g2_zero"]),
         "targets": {"fringe_visibility": j["visibility_closed"]}, "sigma": {"fringe_visibility": closed_sigma},
         "meta": {"printed": "interference with 94% visibility", "sigma_is": "ours: the whole gap to 1"}},
        {"id": "jacques-2007-open", "inputs": _inputs(0, 1, j["g2_zero"]),
         "targets": {"fringe_visibility": 0.0}, "sigma": {"fringe_visibility": open_sigma},
         "meta": {"printed": "no interference is observed and equal detection probabilities (0.50 +- 0.01)", "sigma_is": "ours: 0.01 / 0.50",
                  "anticorrelation_alpha": j["alpha"], "anticorrelation_alpha_sigma": j["alpha_sigma"]}},
    ]
    probes = [{"inputs": _inputs(*row), "n": {"fringe_visibility": 1}} for row in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
