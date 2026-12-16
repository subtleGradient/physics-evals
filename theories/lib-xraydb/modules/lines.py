"""Adapter: the K-alpha lines of the elements, looked up in XrayDB.

XrayDB is a table (an SQLite file) of X-ray reference data; its emission-line energies are the compilation of
Elam, Ravel and Sieber.  The adapter looks up the two K-alpha lines of the element and returns the energy of
the stronger one and the difference of the two.  A lookup, not a calculation.
"""
import xraydb
from pe_theory import Abstain, observable


@observable("atom.k_alpha_xray")
def k_alpha_xray(inputs, ctx):
    try:
        lines = xraydb.xray_lines(int(inputs["nuclear_charge"]))
        first, second = lines["Ka1"].energy, lines["Ka2"].energy
    except Exception as error:
        raise Abstain(f"no K-alpha lines for this element in XrayDB ({type(error).__name__})") from None
    answers = {"k_alpha1_ev": float(first), "k_alpha_splitting_ev": float(first - second)}
    return {name: answers[name] for name in ctx.outputs if name in answers} or answers


@observable("photon.incoherent_cross_section")
def incoherent_cross_section(inputs, ctx):
    raise Abstain("XrayDB's scattering cross-sections (the Elam tables) stop at 1 MeV; the question runs to 100 MeV and asks for all energies at once")
