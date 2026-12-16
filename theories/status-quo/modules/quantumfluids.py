"""A dilute superfluid as the status quo describes it (evals/matter, observable superfluid.vortex_dipole).

Gross-Pitaevskii theory: the condensate is one complex field psi = sqrt(n) exp(i theta); the fluid
velocity is (hbar/m) grad theta, so the circulation round any vortex is a whole multiple of h/m, and the
core of a vortex has the size of the healing length.  For vortices far apart compared with their cores
the field equation reduces to ordinary differential equations for the positions of points (Helmholtz and
Kirchhoff's vortex dynamics with the circulation fixed at h/m), plus one term that a uniform classical
fluid does not have: a vortex in a cloud whose density falls towards the edge drifts round the centre.

What is derived here and what is quoted.  The equations of motion of the points and the drift formula
are quoted from the literature (references below), not derived in this repository.  The rest separation
and the oscillation frequency are derived from them below; the check is in
theories/quantum-hydrodynamics/derivations/vortex_dipole_check.py (numerical Jacobian against the closed
forms).

Equations of motion (z_k = x_k + i y_k, S_k = +1 or -1 the sense of circulation):

    dz_k/dt = i S_k Omega(r_k) z_k + i (b/2) sum_{j != k} S_j (hbar/m) (z_k - z_j) / |z_k - z_j|^2

Omega(r) = Omega_0 / (1 - r^2/R^2) is the drift of a single vortex at distance r from the centre of a
disk-shaped Thomas-Fermi cloud of radius R (Fetter and Svidzinsky, J. Phys.: Condens. Matter 13, R135
(2001); printed as Eq. (1) of Middelkamp et al., Phys. Rev. A 84, 011605 (2011)):

    Omega_0 = (hbar w_r^2 / (4 mu)) (3 + w_r^2 / (5 w_z^2)) ln(2 mu / (hbar w_r)),    mu = m w_r^2 R^2 / 2.

The second term is the velocity field of the other vortices.  In a uniform fluid it is (hbar/m)/distance,
which is b = 2.  The parameter b (declared in observables.d/quantumfluids.yaml) is the value Middelkamp et
al. print for this kind of cloud, where the non-uniform density weakens the interaction.

Two opposite vortices at +x and -x on a line through the centre:

    dz_1/dt = i x [ Omega(x) - b hbar / (4 m x^2) ].

Rest: Omega_0 / (1 - u) = b Phi_R / (4 u) with u = x^2/R^2 and Phi_R = hbar / (m R^2), so

    u = b Phi_R / (4 Omega_0 + b Phi_R),        separation / R = 2 sqrt(u).

Small symmetric displacements about the rest points oscillate at

    w = sqrt(2) Omega_0 (1 + b Phi_R / (4 Omega_0))^(3/2)

(linearize the four real equations about the rest points: two zero eigenvalues, the rotation of the
pair about the centre, and the pair +-i w).  hbar/m cancels everywhere except inside the logarithm.
"""
import math

from pe_theory import Abstain, observable


def central_precession(hbar, mass, radial_angular, axial_angular, radius):
    """Omega_0 in rad/s, and Phi_R = hbar / (m R^2)."""
    chemical_potential = 0.5 * mass * radial_angular ** 2 * radius ** 2        # Thomas-Fermi: mu = V(R)
    cores = 2.0 * chemical_potential / (hbar * radial_angular)                  # (R / oscillator length)^2
    if cores <= 1.0:
        raise Abstain("the cloud is not larger than the trap's ground state: no Thomas-Fermi regime, no point vortices")
    omega_0 = (hbar * radial_angular ** 2 / (4.0 * chemical_potential)
               * (3.0 + radial_angular ** 2 / (5.0 * axial_angular ** 2)) * math.log(cores))
    return omega_0, hbar / (mass * radius ** 2)


@observable("superfluid.vortex_dipole")
def vortex_dipole(inputs, ctx):
    mass = inputs["atom_mass_kg"]
    radius = inputs["thomas_fermi_radius_m"]
    radial = 2.0 * math.pi * inputs["radial_trap_frequency_hz"]
    axial = 2.0 * math.pi * inputs["axial_trap_frequency_hz"]
    if min(mass, radius, radial, axial) <= 0:
        raise Abstain("mass, radius and trap frequencies must be positive")
    omega_0, phi_r = central_precession(ctx.constants["hbar"], mass, radial, axial, radius)
    pull = ctx.parameters["vortex_interaction_b"] * phi_r / (4.0 * omega_0)      # b Phi_R / (4 Omega_0)
    return {"equilibrium_separation_over_radius": 2.0 * math.sqrt(pull / (1.0 + pull)),
            "oscillation_over_precession_frequency": math.sqrt(2.0) * (1.0 + pull) ** 1.5}
