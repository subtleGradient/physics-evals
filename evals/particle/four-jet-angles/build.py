"""Angles between the four jets of Z decays (OPAL 2001, parton level), as Rivet's reference file has them.

One case: the four normalized distributions of the events selected by one jet definition.  The values were
read off the published plots by the author of the Rivet analysis and carry no errors; the error model is
this eval's (5% of each value and 0.01 in quadrature), which is why the eval is not counted.
"""
import gzip
import re

REFERENCE = "rivet-refdata/OPAL_2001_I552446.yoda.gz"
# histogram in the file -> output name (order of booking in Rivet's analysis OPAL_2001_I552446)
HISTOGRAMS = {"d03-x01-y01": "bz", "d04-x01-y01": "ksw", "d05-x01-y01": "nr", "d06-x01-y01": "alpha34"}
SQRT_S_GEV = 91.2              # Rivet info file: 'Energies: [91.2]'
Y_CUT = 0.008                  # Rivet info file: 'Durham algorithm with y_cut = 0.008'
MIN_JET_ENERGY_GEV = 3.0       # Rivet analysis code: 'if (jet.E() > 3.0*GeV)'
RELATIVE_ERROR = 0.05          # this eval's own error model: the file has no errors
READING_ERROR = 0.01           # and an absolute term (in units of the density) for reading a value off a plot


def read_estimates(path):
    """{histogram id: (edges, values)} for the ESTIMATE1D blocks of a YODA reference file."""
    text = gzip.open(path, "rt").read()
    out = {}
    for block in text.split("BEGIN YODA_ESTIMATE1D_V3 ")[1:]:
        name = block.split()[0].rsplit("/", 1)[1]
        edges = [float(x) for x in re.search(r"Edges\(A1\): \[(.*?)\]", block).group(1).split(",")]
        rows = block.split("# value")[1].split("END YODA")[0].splitlines()[1:]
        values = [line.split()[0] for line in rows if line.strip()]
        assert values[0] == "nan" and values[-1] == "nan" and len(values) == len(edges) + 1, name      # under- and overflow
        errors = {field for line in rows if line.strip() for field in line.split()[1:]}
        assert errors <= {"---", "-0.000000e+00", "0.000000e+00"}, (name, errors)                      # the file has no errors
        out[name] = (edges, [float(v) for v in values[1:-1]])
    return out


def build(ctx):
    estimates = read_estimates(ctx.data(REFERENCE))
    inputs = {"sqrt_s_gev": SQRT_S_GEV, "y_cut": Y_CUT, "min_jet_energy_gev": MIN_JET_ENERGY_GEV, "quark_colours": 3}
    targets, sigma = {}, {}
    for histogram, name in HISTOGRAMS.items():
        edges, values = estimates[histogram]
        inputs[f"{name}_edges"] = edges
        targets[name] = values
        sigma[name] = [((RELATIVE_ERROR * value) ** 2 + READING_ERROR ** 2) ** 0.5 for value in values]
    case = {"id": "opal-2001-durham-0.008", "inputs": inputs, "targets": targets, "sigma": sigma,
            "meta": {"source": "Rivet 4.1.5 reference data OPAL_2001_I552446 (values read off the plots of Eur. Phys. J. C 20 (2001) 601)"}}
    off_grid = dict(inputs, y_cut=0.015)
    return {"cases": [case], "probe_inputs": [{"inputs": off_grid, "n": {name: len(targets[name]) for name in targets}}]}
