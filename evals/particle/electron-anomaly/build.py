"""The electron's anomalous magnetic moment.

The target is the measured anomaly.  Its error is the experimental one combined
with what the best independent knowledge of the fine-structure constant allows:
every theory needs alpha as an input, the two atom-recoil determinations of alpha
disagree, and the CODATA value handed out by the harness was itself adjusted
using this very measurement.  Half the spread of the two atom-recoil values,
propagated with d ln(a) / d ln(alpha) = 1 (the leading term of any theory in
which a is proportional to alpha), is added in quadrature.
"""
import math

import yaml


def build(ctx):
    measured = ctx.pack_module().pdg_summary(ctx)["electron_anomaly"]
    typed = yaml.safe_load(ctx.data("pdg-rpp-typed/electroweak_inputs.yaml").read_text())["values"]
    rubidium, caesium = typed["alpha_inverse_rubidium"]["value"], typed["alpha_inverse_caesium"]["value"]
    alpha_relative = 0.5 * abs(rubidium - caesium) / (0.5 * (rubidium + caesium))
    from_alpha = measured["value"] * alpha_relative
    return {"cases": [{
        "id": "electron",
        "inputs": {"lepton": "e"},
        "targets": {"anomaly": measured["value"]},
        "sigma": {"anomaly": math.hypot(measured["error"], from_alpha)},
        "meta": {"pdg": measured["display"] + " (units of 1e-6)", "experimental_error": measured["error"],
                 "error_from_alpha": from_alpha, "alpha_relative_half_spread": alpha_relative},
    }]}
