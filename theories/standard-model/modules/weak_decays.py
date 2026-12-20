"""Weak decays of leptons and of light mesons in the Standard Model.  Additive module; owner: pk-hadrons.

  decay.michel_parameters      the shape of muon (and tau) decay.  The charged leptons and their
                               neutrinos are left-handed doublets coupled to the W: one amplitude,
                               vector, left-left.  The parameters then follow from the general
                               formulas in four_fermion.py.  Muons from pion decay are fully
                               polarized by the same left-handed current, so xi * P = xi.
  decay.lepton_flavour_ratio   one coupling for the three lepton doublets:
      pi, K -> l nu    helicity suppression and phase space at tree level, times the leading
                       logarithm of the QED correction, 1 + (3 alpha / pi) ln(m_num / m_den)
                       (Kinoshita 1959; Marciano and Sirlin 1993; coefficient from memory).
                       The terms of order alpha/pi without the logarithm, and the
                       structure-dependent ones, are left out: stated as the uncertainty.
      W -> l nu        (1 - x)^2 (1 + x/2), x = m^2 / M_W^2, tree level.
      Z -> l l         sqrt(1 - 4x) [(gV^2 + gA^2)(1 + 2x) - 6 gA^2 x], tree level, with the
                       weak mixing angle from alpha, G_F and M_Z at tree level (the ratio
                       depends on it only through gV^2 / gA^2 times x).
"""
import math

import numpy as np
from pe_theory import Abstain, observable

import four_fermion

V_MINUS_A = {("V", "L", "L"): 1}


@observable("decay.michel_parameters")
def michel_parameters(inputs, ctx):
    if inputs["daughter"] not in ("e", "mu") or inputs["parent"] not in ("mu", "tau"):
        raise Abstain("only the leptonic decays of the muon and the tau have Michel parameters")
    values = four_fermion.michel(V_MINUS_A)
    values["xi_times_polarization"] = values["xi"] * 1      # polarization of the muon from pion decay: 1 for a left-handed current
    return {name: values[name] for name in ctx.outputs}


def _meson_ratio(mass, numerator, denominator, alpha):
    tree = (numerator / denominator) ** 2 * ((mass ** 2 - numerator ** 2) / (mass ** 2 - denominator ** 2)) ** 2
    ratio = tree * (1 + 3 * alpha / math.pi * np.log(numerator / denominator))
    return ratio, ratio * alpha / math.pi


def _w_ratio(mass, numerator, denominator):
    width = lambda lepton: (1 - (lepton / mass) ** 2) ** 2 * (1 + (lepton / mass) ** 2 / 2)
    return width(numerator) / width(denominator)


def _z_ratio(mass, numerator, denominator, ctx):
    c = ctx.constants
    born = math.pi * c["alpha"] / (math.sqrt(2) * c["G_F"] * c["m_Z"] ** 2)      # sin^2 cos^2 at tree level
    sin2 = (1 - math.sqrt(1 - 4 * born)) / 2
    axial, vector = -1 / 2, -1 / 2 + 2 * sin2

    def width(lepton):
        x = (lepton / mass) ** 2
        return np.sqrt(1 - 4 * x) * ((vector ** 2 + axial ** 2) * (1 + 2 * x) - 6 * axial ** 2 * x)
    return width(numerator) / width(denominator)


@observable("decay.lepton_flavour_ratio")
def lepton_flavour_ratio(inputs, ctx):
    mass = float(inputs["parent_mass_mev"])
    numerator = np.atleast_1d(np.asarray(inputs["numerator_lepton_mass_mev"], dtype=float))
    denominator = np.atleast_1d(np.asarray(inputs["denominator_lepton_mass_mev"], dtype=float))
    parent, final_state = inputs["parent"], inputs["final_state"]
    if parent in ("pi+", "K+") and final_state == "lepton neutrino":
        ratio, sigma = _meson_ratio(mass, numerator, denominator, ctx.constants["alpha"])
        return {"ratio": ratio}, {"sigma": {"ratio": sigma}}
    if parent == "W" and final_state == "lepton neutrino":
        return {"ratio": _w_ratio(mass, numerator, denominator)}
    if parent == "Z" and final_state == "lepton antilepton":
        return {"ratio": _z_ratio(mass, numerator, denominator, ctx)}
    raise Abstain(f"no calculation here for {parent} -> {final_state}")
