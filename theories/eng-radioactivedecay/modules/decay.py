"""The decay data of radiation protection (ICRP Publication 107) answering the alpha half-life question.

radioactivedecay is a library for decay chains; it ships the ICRP-107 table of half-lives and branching
fractions of 1252 radionuclides, the data set dose calculations are made with.  Nothing is computed:
the partial half-life is the tabulated half-life divided by the tabulated alpha branching fraction.  The
decay energy in the request is not used.  A nuclide that is not in the table is declined.
"""
from pe_theory import observable, Abstain

try:
    import radioactivedecay
except Exception as error:  # the virtualenv is absent
    radioactivedecay = None
    _WHY = f"library not installed: radioactivedecay ({type(error).__name__}); see docs/ENGINEERING.md"


@observable("nucleus.alpha_half_life")
def alpha_half_life(inputs, ctx):
    if radioactivedecay is None:
        raise Abstain(_WHY)
    canonical = int(inputs["atomic_number"]) * 10000000 + int(inputs["mass_number"]) * 10000      # ZZZAAAMMMM, ground state
    try:
        nuclide = radioactivedecay.Nuclide(canonical)
        half_life = float(nuclide.half_life("s"))
        modes, fractions = nuclide.decay_modes(), nuclide.branching_fractions()
    except Exception:
        raise Abstain("out of scope: this nuclide is not in the ICRP-107 table the library carries")
    alpha = sum(fraction for mode, fraction in zip(modes, fractions) if mode.startswith("\u03b1"))
    if not alpha > 0.0 or not half_life < float("inf"):
        raise Abstain("out of scope: the ICRP-107 table lists no alpha decay for this nuclide")
    return {"alpha_half_life_s": half_life / alpha}
