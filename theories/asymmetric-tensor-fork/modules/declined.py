"""Questions the fork declines although its postulates would let it type in an answer.

Chain E (modules/defect.py) is the Maxwell-Lorentz theory, K2's weak field is Newton's gravitation, and Q0 is the
Planck-Einstein relation.  With them the fork could fill every cell of classical electrodynamics, of Newtonian
mechanics and of the old quantum theory, and each cell would be another theory's result typed in.  A first version
of this session's code did that.  The reviewer pointed out that filling a row by retyping is the same act as
borrowing, and that evenness would then demand the same cells for every row that contains Maxwell's and Newton's
laws by postulate; the lead decided that the fork answers only where a statement of the model is what the eval
tests.  The rest is out of scope, with the reason on the board.  ROADMAP.md says what chain E would give.

Also here: questions that need something the fork does not have at all.
"""
from pe_theory import Abstain, observable

MAXWELL = "nothing of the model is tested here: the cell would be classical electrodynamics', typed in (chain E gives the Maxwell-Lorentz theory by three postulates, two of them adopted)"
NEWTON = "nothing of the model is tested here: the cell would be Newton's, typed in (the weak field of the printed line element is Newtonian gravitation; the yield law's excess is zero at these accelerations)"
QUANTA = "nothing of the model is tested here: the cell would be Einstein's and Bohr's, typed in (the Planck-Einstein relation is adopted as postulate Q0; a continuous wave alone, K1 without Q0, would fail this eval)"

REASONS = {
    "circuit.natural_frequency": MAXWELL,
    "circuit.discharge_wavelength": MAXWELL,
    "circuit.coupled_wavelengths": MAXWELL,
    "cyclotron.resonant_wavelength": MAXWELL,
    "cathode_rays.magnetic_rigidity": MAXWELL,
    "cathode_rays.equal_deflexion_angle": MAXWELL,
    "charge.net_charge_of_matter": "the equality of the proton's and the electron's charge is an input of the model (one alpha, integer Z), not a result",
    "orbit.distances_from_periods": NEWTON,
    "gravity.surface_fall_from_orbit": NEWTON,
    "gravity.earth_mean_density": NEWTON,
    "gravity.constant_measured": "the value of G is an input of the model; that it does not drift is answered in dynamics/g-dot",
    "photoelectric.stopping_potential_difference": QUANTA,
    "electron.inelastic_collision_spacing": QUANTA,
    "photon.incoherent_cross_section": "chain E gives Thomson's cross-section, the limit of low energy; the angular law at energies near m c^2 needs Dirac's electron, which the fork does not have",
    "hall.quantized_resistance": "the closure rule of K6 gives one flux quantum h/e per orbital state; 'i filled levels' needs one electron per state, the exclusion principle, which K1-K7 do not contain",
    "hall.plateau_resistance_difference": "as hall.quantized_resistance: no exclusion principle",
    "radiation.elementary_charge_from_constants": "Q0 gives quanta, but K1-K7 contain no statistical mechanics: the black-body law would be Planck's derivation borrowed whole",
    "atom.k_alpha_xray": "K6 has one- and two-electron closures only; a K line needs a rule for how inner electrons screen the L shell (with Moseley's screening it would be Bohr's formula, not the fork's), and the doublet needs an interval within a shell",
}


def decline(reason):
    def handler(inputs, ctx):
        raise Abstain(reason)
    return handler


for name, reason in REASONS.items():
    observable(name)(decline(reason))
