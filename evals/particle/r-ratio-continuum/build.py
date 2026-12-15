"""One case per continuum window of the PDG compilation of R.

The windows avoid every region where R is dominated by individual hadronic
resonances or by an open-flavour threshold; the list of what is left out, and
why, is in README.md.  Within a window all publications are one block, with a
covariance that correlates the points of one publication (see _shared.r_block).
"""

# (case id, [(lowest, highest sqrt(s) in GeV, both included)], what is open)
WINDOWS = [
    ("uds", [(2.0, 3.0), (3.15, 3.60)], "between the light resonances and the charm threshold, J/psi excluded"),
    ("udsc", [(5.0, 9.3)], "above the psi family, below the Upsilon(1S)"),
    ("udscb-petra-pep", [(12.0, 47.0)], "above the Upsilon family: PETRA and PEP"),
    ("udscb-tristan", [(50.0, 64.0)], "TRISTAN, where Z exchange is no longer small"),
]

# Energies at which nobody measured, asked without being scored (a table cannot answer them).
OFF_GRID = [2.71828, 6.28318, 21.4142, 53.1415]


def build(ctx):
    shared = ctx.pack_module()
    points = shared.read_r_points(ctx.data(shared.R_FILE))
    cases = []
    for name, ranges, what in WINDOWS:
        chosen = [point for point in points
                  if any(low <= point["sqrt_s_gev"] <= high for low, high in ranges)]
        block = shared.r_block(chosen)
        cases.append({
            "id": name,
            "inputs": {"sqrt_s_gev": block["sqrt_s_gev"].tolist()},
            "targets": {"r_hadrons": block["r"].tolist()},
            "cov": {"r_hadrons": block["cov"].tolist()},
            "meta": {"window": what, "points": len(chosen), "publications": sorted(set(block["codes"]))},
        })
    probes = [{"inputs": {"sqrt_s_gev": OFF_GRID}, "n": {"r_hadrons": len(OFF_GRID)}}]
    return {"cases": cases, "probe_inputs": probes}
