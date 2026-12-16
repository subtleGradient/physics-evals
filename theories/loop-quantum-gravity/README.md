# loop-quantum-gravity

Loop quantum gravity (LQG) on this board: a canonical, background-independent quantization of
general relativity in which areas and volumes have discrete spectra at the Planck scale.

## What it covers

Its classical limit is general relativity, and it adds nothing to it at the curvatures and
energies of any eval here. So the **gravity**, **dynamics** and **cosmology** cells are the
status quo's modules, borrowed unchanged and flagged `borrows: status-quo` (cosmology with the
same fitted numbers, Ω_m, H0 and the primordial tilt; loop quantum cosmology changes the universe at the bounce,
not at z < 1100). Five of the six **lorentz** cells are the same: free fall, wave polarization,
and the three laboratory tests of light and electrons (at eV energies a Planck-suppressed
correction is 10⁻²⁸ of the effect, which the zero of the borrowed answer covers).

**Galaxies, atoms, nuclei, particles** are out of scope: LQG is a theory of the gravitational
field, it has no matter content of its own, and it says nothing about dark halos.

## The one cell of its own: vacuum dispersion

In the late 1990s the semiclassical "weave" states of LQG were found to give Maxwell's equations
a correction linear in the Planck length (Gambini & Pullin 1999), of the form that
Amelino-Camelia et al. (1998) had proposed testing with gamma-ray bursts:

    E² = p²c² (1 − ξ E / E_Planck),    v_group = c (1 − ξ E / E_Planck),

with ξ of order one. We take the representative prediction of that literature, ξ = 1 with
high energies arriving late, E_Planck computed from ħ, c and G, and no quadratic term. On the
eval `lorentz/vacuum-dispersion-grb` (four Fermi bursts, Vasileiou et al. 2013) this gives, in
the eval's own form, τ₁ = ξ κ₁ / (H0 E_Planck) = 0.035 s/GeV for GRB 090510, against a measured
+0.004 ± 0.009 s/GeV: 3.3σ in that burst, χ²/dof = 2.1 over the eight numbers. The eval's
verdict band (the Gaussian errors are the eval's own, built from one-sided limits) makes that
**TENSION**, marked marginal ("PASS if the errors were 10% larger"); the paper's own statement
is E_QG,1 > 1.8 E_Planck at 95% under the same conservative emission model, and Abdo et al.
(2009), the Fermi paper on GRB 090510 alone, E_QG,1 > 1.2 E_Planck in the most conservative
reading, i.e. ξ < 0.84. So ξ = 1 is excluded at better than 95% by the published limits, and
sits at the edge of this eval's deliberately generous band. Both statements are on the board.

Honesty about the prediction: most practitioners of LQG now say the theory makes no such sharp
prediction. The linear term of Gambini & Pullin depends on the semiclassical state chosen, not
on the quantum geometry alone; Rovelli & Speziale (2003) argued that Planck-scale discreteness
is compatible with exact Lorentz invariance (the discrete spectra are of operators, not of
lengths in a preferred frame); and later work finds the corrections, if any, either
helicity-odd (birefringent, excluded far more strongly by polarization data) or quadratic. We
keep ξ = 1 because it is the number that made the field testable and the one the Fermi
measurement answered; the cell says what happened to it. A reader who holds that LQG predicts
no dispersion should read the cell as "the status quo's zero", identical to the borrowed
answers, and the theory as having no cell of its own.

## Reading used

No copy of these papers is on this machine; the formulas and numbers are from memory of the
published versions and from the eval's README, which typed the Fermi limits from arXiv:1305.3463.

- R. Gambini and J. Pullin, "Nonstandard optics from quantum space-time", Phys. Rev. D 59,
  124021 (1999): the linear correction and its order-one coefficient.
- G. Amelino-Camelia, J. Ellis, N. E. Mavromatos, D. V. Nanopoulos and S. Sarkar, "Tests of
  quantum gravity from observations of γ-ray bursts", Nature 393, 763 (1998): the proposal,
  E_QG ~ E_Planck.
- A. A. Abdo et al. (Fermi LAT and GBM), "A limit on the variation of the speed of light arising
  from quantum gravity effects", Nature 462, 331 (2009): GRB 090510, E_QG,1 > 1.2 E_Planck
  (conservative) to > 100 E_Planck.
- V. Vasileiou et al., Phys. Rev. D 87, 122001 (2013): the four-burst analysis the eval scores.
- C. Rovelli and S. Speziale, Phys. Rev. D 67, 064019 (2003): discreteness without Lorentz
  violation.

## How it is built

`modules/lorentz.py` borrows five observables from the status quo and implements the sixth
(one declared parameter, ξ = 1, status postulated; E_Planck from the constants). The other
fragments in `observables.d/` are copies of the status quo's, written by
`theories/general-relativity/derivations/borrow_status_quo.py`.
