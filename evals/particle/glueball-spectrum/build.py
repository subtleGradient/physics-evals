"""Masses of the experimental glueball candidates, one case per candidate.

The candidates are the isoscalar resonances that the PDG's 2026 review of light-meson spectroscopy names as
possible glueballs and whose listings are in the upload folder.  A case gives the spin, parity and charge
conjugation and the name of the candidate the answer is compared with; it asks for the mass of the lightest
glueball with those quantum numbers.  Several candidates share quantum numbers: at most one of them can be
that glueball, so no theory can match every case, and the eval is not counted.
"""
import yaml

TYPED = "glueballs-typed/typed.yaml"
CANDIDATES = ["f0_1370", "f0_1500", "f0_1710", "f2_2300", "f2_2340", "eta_1405", "eta_2370"]
# Quantum numbers with no candidate in this eval: asked, not scored.
OFF_GRID = [(2, -1, 1), (1, 1, -1)]


def build(ctx):
    typed = yaml.safe_load(ctx.data(TYPED).read_text(encoding="utf-8"))["values"]
    cases = []
    for key in CANDIDATES:
        entry = typed[key]
        spin, parity, c_parity = entry["jpc"]
        if "range" in entry:
            # The PDG gives a range for the real part of the pole ("OUR ESTIMATE").  Error model of this eval:
            # the middle of the range, with half its width as one standard deviation.
            low, high = entry["range"]
            mass, sigma = 0.5 * (low + high), 0.5 * (high - low)
            printed = f"({low}-{high}) MeV, real part of the pole, PDG estimate"
        else:
            mass, sigma = entry["value"], 0.5 * (entry["plus"] + entry["minus"])
            printed = f"{entry['value']} +{entry['plus']} -{entry['minus']} MeV"
        cases.append({
            "id": key.replace("_", "-"),
            "inputs": {"spin": spin, "parity": parity, "c_parity": c_parity, "candidate": key.replace("_", "(") + ")"},
            "targets": {"mass_mev": mass}, "sigma": {"mass_mev": sigma},
            "meta": {"printed": printed, "source": f"{entry['source']} p.{entry['page']}: {entry['where']}",
                     "why_a_candidate": typed[entry["named_by"]]["printed"][0]},
        })
    probes = [{"inputs": {"spin": j, "parity": p, "c_parity": c, "candidate": "none"}, "n": {"mass_mev": 1}} for j, p, c in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
