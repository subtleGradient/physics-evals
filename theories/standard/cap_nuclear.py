"""Nuclear ground states at textbook level: the liquid drop with a valence-nucleon shell term.

What is implemented
  Charge radius.  A Fermi (Woods-Saxon) charge distribution with half-density radius
  c = r0 A^(1/3) and surface diffuseness a, to leading order in a/c:
      <r^2> = (3/5) c^2 + (7/5) pi^2 a^2.
  Two fitted parameters (r0, a).  Expected accuracy 0.05 fm for A > 16; no shell effects, no
  deformation, no odd-even staggering, no isospin dependence.

  Binding energy.  Bethe-Weizsaecker:
      B = a_v A - a_s A^(2/3) - a_sym (N - Z)^2 / A - E_C + a_p delta / A^(1/2) + E_shell
  * E_C is not fitted.  It is the electrostatic energy of a uniformly charged sphere with the
    theory's own rms charge radius (R = sqrt(5/3) r_rms), direct term plus Slater exchange:
      E_C = (3/5) Z^2 e^2 / (4 pi eps0 R) * (1 - (5/4) (3 / (2 pi))^(2/3) Z^(-2/3)).
    So the radius parameters, fitted on radii, fix the Coulomb energy of the mass formula.
  * delta = +1 (even-even), 0 (odd A), -1 (odd-odd).
  * E_shell = s1 n_val + s2 n_val^2, with n_val the number of valence protons plus valence
    neutrons, each counted as particles or holes from the nearest magic number (the two-term form
    of Dieperink and Van Isacker, Eur. Phys. J. A 42 (2009) 269).  The magic numbers are derived,
    not listed: harmonic-oscillator closures, and from the fourth oscillator shell on the
    spin-orbit force lowers the highest-j level into the shell below.
  Six fitted energies.  Expected accuracy 2 MeV where fitted, several MeV when extrapolated by
  50 mass units.

  First 2+ state.  The quadrupole surface oscillation of a charged liquid drop (Rayleigh; Bohr and
  Mottelson): E = hbar sqrt(C2 / B2), with the restoring force from the surface energy of the
  mass formula reduced by the Coulomb energy, C2 = a_s A^(2/3) / pi - (3 / (10 pi)) Z^2 e^2 /
  (4 pi eps0 R), and the inertia of irrotational flow, B2 = (3 / (8 pi)) M R^2 (M the mass of the
  nucleons, R the sharp radius as above).  No new parameter.  This is the liquid drop's
  prediction and it is known to be poor: too high by a factor of about five in mid-shell nuclei,
  blind to shell closures and to rotation.  The shell model and beyond-mean-field calculations do
  far better; they are not implemented.

  Neutron-proton total cross section.  Effective-range theory: S waves only, each spin state
  with a scattering length a and an effective range r,
      sigma = (3/4) sigma_triplet + (1/4) sigma_singlet,
      sigma_i = 4 pi / (k^2 + (-1/a_i + r_i k^2 / 2)^2),
  with k the centre-of-mass wave number (relativistic kinematics).  Four fitted lengths.
  Expected accuracy 1 per cent up to 20 to 30 MeV; above that P and D waves and the shape of
  the potential matter and the formula fails.  No radiative capture (negligible above 1 keV).

What is not implemented
  High-precision nucleon-nucleon potentials and partial waves beyond L = 0.
  The state of the art: nuclear density-functional theory and microscopic-macroscopic models
  (rms 0.3 to 0.8 MeV over the chart), and ab initio few-body calculations for A <= 4.  The
  liquid drop is not a theory of the lightest nuclei and fails there.
"""
import math

import numpy as np


def _magic_numbers(count):
    """2, 8, 20, 28, 50, 82, 126, 184, ... from oscillator shells plus the spin-orbit intruder."""
    out, closure, n = [], 0, 0
    while len(out) < count:
        previous, closure = closure, (n + 1) * (n + 2) * (n + 3) // 3      # filled oscillator shells 0..n
        # the j = n + 1/2 level of shell n holds 2n + 2 nucleons; for n >= 3 it closes with shell n - 1
        out.append(closure if n < 3 else previous + 2 * n + 2)
        n += 1
    return np.array(out, dtype=float)


def _valence(number):
    """Valence particles or holes, whichever is fewer, counted from the nearest magic numbers."""
    magic = _magic_numbers(9)
    number = np.asarray(number, dtype=float)
    below = np.max(np.where(magic[:, None] <= number[None, :], magic[:, None], 0.0), axis=0)
    above = np.min(np.where(magic[:, None] > number[None, :], magic[:, None], np.inf), axis=0)
    return np.minimum(number - below, above - number)


def _radius(ctx, Z, N):
    A = Z + N
    c = ctx.params["nuc_r0"] * np.cbrt(A)
    a = ctx.params["nuc_diffuseness"]
    return np.sqrt(3.0 / 5.0 * c * c + 7.0 / 5.0 * math.pi ** 2 * a * a)


def register(T):

    @T.capability("nucleon.np_total_cross_section")
    def np_total_cross_section(ctx, T_lab):
        T_lab = np.atleast_1d(T_lab)
        c, hbar, p = ctx.const["c"], ctx.const["hbar"], ctx.params
        E_n, E_p = ctx.const["m_n"] * c * c, ctx.const["m_p"] * c * c
        s = (E_n + E_p) ** 2 + 2.0 * T_lab * E_p                       # invariant mass squared, energy units
        k2 = E_p ** 2 * T_lab * (T_lab + 2.0 * E_n) / s / (hbar * c) ** 2
        triplet = 4.0 * math.pi / (k2 + (-1.0 / p["np_a_triplet"] + p["np_r_triplet"] * k2 / 2.0) ** 2)
        singlet = 4.0 * math.pi / (k2 + (-1.0 / p["np_a_singlet"] + p["np_r_singlet"] * k2 / 2.0) ** 2)
        return {"sigma": 3.0 / 4.0 * triplet + 1.0 / 4.0 * singlet}

    @T.capability("nucleus.charge_radius")
    def charge_radius(ctx, Z, N):
        Z, N = np.atleast_1d(Z), np.atleast_1d(N)
        return {"r_rms": _radius(ctx, Z, N)}

    @T.capability("nucleus.first_2plus_energy")
    def first_2plus_energy(ctx, Z, N):
        Z, N = np.atleast_1d(Z), np.atleast_1d(N)
        A = Z + N
        coulomb_constant = ctx.const["e"] ** 2 / (4.0 * math.pi * ctx.const["eps0"])
        R = math.sqrt(5.0 / 3.0) * _radius(ctx, Z, N)
        stiffness = (ctx.params["nuc_a_surface"] * A ** (2.0 / 3.0) / math.pi
                     - 3.0 / (10.0 * math.pi) * coulomb_constant * Z * Z / R)
        inertia = 3.0 / (8.0 * math.pi) * (Z * ctx.const["m_p"] + N * ctx.const["m_n"]) * R * R
        with np.errstate(invalid="ignore"):
            return {"E": ctx.const["hbar"] * np.sqrt(stiffness / inertia)}      # nan where the drop is unstable

    @T.capability("nucleus.binding_energy")
    def binding_energy(ctx, Z, N):
        Z, N = np.atleast_1d(Z), np.atleast_1d(N)
        p = ctx.params
        A = Z + N
        coulomb_constant = ctx.const["e"] ** 2 / (4.0 * math.pi * ctx.const["eps0"])
        R = math.sqrt(5.0 / 3.0) * _radius(ctx, Z, N)
        exchange = 5.0 / 4.0 * (3.0 / (2.0 * math.pi)) ** (2.0 / 3.0) * Z ** (-2.0 / 3.0)
        E_coulomb = 3.0 / 5.0 * coulomb_constant * Z * Z / R * (1.0 - exchange)
        delta = (1.0 - Z % 2 - N % 2) * (1.0 - A % 2)          # +1 even-even, -1 odd-odd, 0 odd A
        n_val = _valence(Z) + _valence(N)
        B = (p["nuc_a_volume"] * A - p["nuc_a_surface"] * A ** (2.0 / 3.0)
             - p["nuc_a_symmetry"] * (N - Z) ** 2 / A - E_coulomb
             + p["nuc_a_pairing"] * delta / np.sqrt(A)
             + p["nuc_shell_1"] * n_val + p["nuc_shell_2"] * n_val ** 2)
        return {"B": B}
