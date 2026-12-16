# superfluid-vacuum-logarithmic

K. G. Zloshchastiev, "Logarithmic nonlinearity in theories of quantum gravity: Origin of time and
observational consequences", arXiv:0906.4282v5
(`~/Uploads/05_arxiv-continuum-analogue-torsion/superfluid-vacuum/src__0906.4282.pdf`).
Written by Claude (context th-outsider), 2026-12-15.

## The claim that is scored

The quantum wave equation carries a term −β⁻¹ ln(|Ψ|²) Ψ; β depends on the energy of the system, and two
particles of energies E₁, E₂ have evolution times in the ratio (E₂ − E₀)/(E₁ − E₀), where "|E₀| = E_QG where
E_QG ≲ 10¹⁹ GeV is the effective quantum gravity energy scale" (Eq. 14 and p.4). In the linear regime (p.5):

- "under equal conditions the particle with lower energy travels faster" (after Eq. 16);
- v/c ∼ exp(−ξE/E_QG) = 1 − ξE/E_QG + O(E²/E_QG²) (Eq. 19);
- the paper reads the late arrival of the GeV photons of GRB 080916C as this effect (p.5).

So a photon of energy E from redshift z is late by E κ₁/(H₀ E_QG). With E_QG at the paper's upper bound this
is the *smallest* lag the paper allows. `lorentz/vacuum-dispersion-grb` measures it: on GRB 090510 the
prediction is about 0.04 s/GeV against a measured 0.0043 ± 0.0093 s/GeV. The same test, with the same
outcome, is on the board as `lqg-linear-dispersion` (scale E_Planck = 1.22 × 10¹⁹ GeV); this row's lag is
22% larger because its scale is lower. Last run (2026-12-15): TENSION, χ²/dof 2.90 over the eight numbers
(`lqg-linear-dispersion`: 2.10); the verdict is a band because the eval's Gaussian is the eval's own.

The paper's non-perturbative regime (Eqs. 21–25) has a free parameter χ per particle species and is not
scored. Everything else is out of scope: the paper derives no gravity, cosmology or particle number.

## Who is favoured by this row existing

Lorentz invariance. The eval existed before the row, and the row's answer was known to fail or be in
tension when it was added (the Fermi-LAT analysis is of 2013, the paper of 2010); it is listed in the
eval's history as a row added after the data, on the same terms as `lqg-linear-dispersion`.
