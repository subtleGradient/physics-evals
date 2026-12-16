"""Four-photon GHZ test (Zhao et al. 2003): one case, two numbers.

Inputs: the three measured four-photon correlations of the GHZ argument (xxxx, xyxy, xxyy).
Targets: the fourth correlation (xyyx), where local realism and quantum mechanics predict opposite signs, and
the Mermin-Ardehali-Belinskii-Klyshko combination |<A>| measured separately with sixteen settings.
"""

# Made-up sources, asked and not scored: (xxxx, xyxy, xxyy).
OFF_GRID = [(1.0, 1.0, 1.0), (0.5, 0.5, 0.5), (0.9, 0.7, 0.8), (0.3, 0.35, 0.25), (0.0, 0.0, 0.0)]


def _inputs(values):
    return {"correlation_xxxx": values[0], "correlation_xyxy": values[1], "correlation_xxyy": values[2]}


def build(ctx):
    shared = ctx.pack_module("_foundations")
    z = shared.numbers(shared.load(ctx, "bell_tests"), "zhao2003")
    given = [z["visibility_xxxx"], z["visibility_xyxy"], z["visibility_xxyy"]]
    given_sigma = [z["visibility_xxxx_sigma"], z["visibility_xyxy_sigma"], z["visibility_xxyy_sigma"]]
    # Relative uncertainty of the source's contrast as characterised by the three inputs (their mean).
    contrast_relative = shared.quadrature(*given_sigma) / sum(given)
    case = {
        "id": "zhao-2003-four-photon",
        "inputs": _inputs(given),
        # The paper prints the visibility of the fourth measurement and says its sign is the quantum one (eigenvalue -1).
        "targets": {"correlation_xyyx": -z["visibility_xyyx"], "mabk_value": z["mabk_value"]},
        "sigma": {"correlation_xyyx": shared.quadrature(z["visibility_xyyx_sigma"], z["visibility_xyyx"] * contrast_relative),
                  "mabk_value": shared.quadrature(z["mabk_sigma"], z["mabk_value"] * contrast_relative)},
        "meta": {"printed": "visibility 0.789 +- 0.012 of the xyyx measurement in the quantum pattern; |<A>| = 4.433 +- 0.032",
                 "printed_sigma": [z["visibility_xyyx_sigma"], z["mabk_sigma"]], "contrast_relative_sigma": contrast_relative, "input_sigma": given_sigma,
                 "loopholes_open": "detection (four-fold coincidences post-selected) and locality (no fast switching)"},
    }
    probes = [{"inputs": _inputs(values), "n": {"correlation_xyyx": 1, "mabk_value": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
