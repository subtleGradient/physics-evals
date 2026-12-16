"""Readers shared by the muonic-atom and charge-radius evals (atomic/muonic-lamb-shift, atomic/proton-radius,
atomic/deuteron-radius).  Owner: pk-leptons.  No physics model is applied except where a docstring says so."""
import math

import yaml

TYPED = "muonic-atoms/typed.yaml"
CODATA = "codata-2022/codata_allascii.txt"


def typed(ctx):
    return yaml.safe_load(ctx.data(TYPED).read_text())["values"]


def total_sigma(entry):
    """Quadrature sum of whatever parts the paper printed (stat, syst, model, group), or the one total."""
    if "sigma" in entry:
        return float(entry["sigma"])
    return math.sqrt(sum(float(value) ** 2 for key, value in entry.items() if key.startswith("sigma_")))


def codata(ctx):
    """{quantity name: (value, uncertainty)} from the CODATA 2022 ASCII table (same reading as _shared.codata)."""
    table, started = {}, False
    for line in ctx.data(CODATA).read_text(encoding="utf-8").splitlines():
        if line.startswith("-----"):
            started = True
            continue
        if not started or not line.strip():
            continue
        name, value, uncertainty = line[:60].strip(), line[60:85].replace(" ", "").replace("...", ""), line[85:110].replace(" ", "")
        table[name] = (float(value), 0.0 if uncertainty == "(exact)" else float(uncertainty))
    return table


NUCLEI = {
    "proton": {"charge": 1, "mass_number": 1, "codata": "proton mass energy equivalent in MeV"},
    "deuteron": {"charge": 1, "mass_number": 2, "codata": "deuteron mass energy equivalent in MeV"},
    "helion": {"charge": 2, "mass_number": 3, "codata": "helion mass energy equivalent in MeV"},
    "alpha": {"charge": 2, "mass_number": 4, "codata": "alpha particle mass energy equivalent in MeV"},
}


def leading_finite_size_coefficient_mev_fm2(constants, lepton_mev, nucleus_mev, charge):
    """d E(2P - 2S) / d r^2 at leading order, -(Z alpha)^4 m_r^3 / 12 (first-order perturbation theory of a
    point-like lepton in the field of an extended charge).  Used ONLY to carry the uncertainty of the radius
    given in a question into the uncertainty of the target; see the README of atomic/muonic-lamb-shift."""
    alpha = constants["fine-structure constant"][0]
    hbarc = constants["reduced Planck constant times c in MeV fm"][0]
    reduced = lepton_mev * nucleus_mev / (lepton_mev + nucleus_mev)
    return -(charge * alpha) ** 4 * reduced ** 3 / 12.0 / hbarc ** 2 * 1e9
