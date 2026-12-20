"""Alpha decay as tunnelling through the Coulomb barrier (evals/radiation/alpha-decay-half-lives).
Owner: pk-radiation.  One fitted radius parameter and one fitted scatter, both declared.

Gamow 1928; Gurney and Condon 1928.  An alpha particle (charge 2, mass number 4) already formed
inside the nucleus moves freely out to the radius R where the nuclear attraction ends.  Beyond R
it feels only the Coulomb repulsion of the daughter (charge Z_d = Z - 2):

    V(r) = 2 Z_d a / r,     a = e^2 / (4 pi eps0) = alpha hbar c.

With total energy Q < V(R) the region R < r < b, b = 2 Z_d a / Q, is forbidden classically.  In
the WKB approximation the probability of passing it is exp(-G) with

    G = (2/hbar) * integral from R to b of sqrt(2 m (V(r) - Q)) dr
      = (2 b / (hbar c)) sqrt(2 m c^2 Q) [arccos(sqrt x) - sqrt(x (1 - x))],     x = R / b,

(the integral is elementary: substitute r = b cos^2 u), m being the reduced mass of alpha and
daughter.  The particle reaches the barrier v / 2R times a second, v = sqrt(2 Q / m) (its speed
inside is taken as if its kinetic energy there were Q: the depth of the nuclear well is not
known to this module).  Decay constant = (v / 2R) exp(-G); half-life = ln 2 over that.

Not derived, and declared:
  - R = r0 (A_d^(1/3) + 4^(1/3)) with r0 fitted to the dev split (one number);
  - the probability that an alpha particle is there to begin with is taken as one.  The status
    quo has no calculation of it here; the scatter it leaves (fitted on the dev split, declared)
    is returned as the stated uncertainty;
  - Q is used as given (from atomic masses); the few tens of keV by which the electron cloud
    changes the energy available to the nuclei are neglected;
  - decays to excited states of the daughter are not treated separately."""
import math

from pe_theory import Abstain, observable

EV_PER_MEV = 1.0e6
FM_PER_M = 1.0e15
KEV_PER_MEV = 1000.0
ALPHA_CHARGE, ALPHA_MASS_NUMBER = 2, 4


def gamow_half_life_s(z, a, q_mev, r0_fm, constants):
    daughter_charge, daughter_mass_number = z - ALPHA_CHARGE, a - ALPHA_MASS_NUMBER
    coulomb_mev_fm = constants["alpha"] * constants["hbar"] * constants["c"] / constants["e"] / EV_PER_MEV * FM_PER_M
    hbar_c_mev_fm = constants["hbar"] * constants["c"] / constants["e"] / EV_PER_MEV * FM_PER_M
    unit_mev = constants["m_u"] * constants["c"] ** 2 / constants["e"] / EV_PER_MEV
    reduced_mev = unit_mev * ALPHA_MASS_NUMBER * daughter_mass_number / (ALPHA_MASS_NUMBER + daughter_mass_number)
    radius = r0_fm * (daughter_mass_number ** (1.0 / 3.0) + ALPHA_MASS_NUMBER ** (1.0 / 3.0))
    turning = ALPHA_CHARGE * daughter_charge * coulomb_mev_fm / q_mev
    x = radius / turning
    if x >= 1.0:
        return None
    exponent = 2.0 * turning / hbar_c_mev_fm * math.sqrt(2.0 * reduced_mev * q_mev) * (math.acos(math.sqrt(x)) - math.sqrt(x * (1.0 - x)))
    speed = constants["c"] * math.sqrt(2.0 * q_mev / reduced_mev)
    assaults_per_s = speed / (2.0 * radius / FM_PER_M)
    log_half_life = math.log(math.log(2.0) / assaults_per_s) + exponent
    return math.exp(log_half_life) if log_half_life < 700.0 else float("inf")


@observable("nucleus.alpha_half_life")
def alpha_half_life(inputs, ctx):
    z, a, q_mev = inputs["atomic_number"], inputs["mass_number"], inputs["q_alpha_kev"] / KEV_PER_MEV
    if q_mev <= 0 or z <= ALPHA_CHARGE or a <= ALPHA_MASS_NUMBER:
        raise Abstain("no alpha decay: the decay energy must be positive and a daughter must remain")
    half_life = gamow_half_life_s(z, a, q_mev, ctx.parameters["alpha_decay_r0_fm"], ctx.constants)
    if half_life is None:
        raise Abstain("the decay energy is above the Coulomb barrier at the nuclear surface: not a tunnelling decay")
    if not math.isfinite(half_life):
        raise Abstain("the half-life exceeds what a floating-point number holds")
    scatter = ctx.parameters["alpha_decay_log10_scatter"]
    return {"alpha_half_life_s": half_life}, {"sigma": {"alpha_half_life_s": half_life * math.log(10.0) * scatter}}
