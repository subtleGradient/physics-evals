# Sources: nuclear-binding-extrapolation

## Data

`data/binding.csv`: 468 nuclides, columns Z, N, symbol, B_keV, unc_keV.

- **File**: `~/Uploads/05_particle-physics-datasets/data/nuclear/mass_1.mas20.txt`
  (AME2020, file `mass.mas20`: W. J. Huang et al. and M. Wang et al., Chin. Phys. C 45
  (2021) 030002 and 030003).
- **Where in the file**: the mass list that starts after the line beginning `1N-Z`.
  Fixed-width fields as given in the file's own header
  (`a1,i3,i5,i5,i5,1x,a3,a4,1x,f14.6,f12.6,f13.5,1x,f10.5,...`): N in columns 5-9,
  Z in 10-14, A in 15-19, element in 21-23, "BINDING ENERGY/A" in keV in columns
  55-67 and its uncertainty in columns 69-78 (1-based).
- **Extraction**: `python3 evals/nuclear/_tools/extract.py` (function `read_ame`).
  B_keV = (binding energy per nucleon) x A, unc_keV = (its uncertainty) x A.
  Nothing is typed by hand.
- **Dropped**: every row whose binding-energy field contains `#`.  AME marks with
  `#` a value estimated from systematic trends rather than measured; those are
  predictions of a smooth mass surface, not data.
- **Cross-check**: the `binding` column of the IAEA LiveChart ground-state export
  (`~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv`)
  agrees with these values exactly for all 2549 common nuclides (it is the same
  evaluation).
- **Selection**: Z >= 8, N >= 8, A >= 200: every measured nuclide, both hash halves.

## What the number is

B = (Z m(1H) + N m_n - m_atom(Z, N)) c^2, the AME definition, total (not per
nucleon).  Atomic masses appear on both sides, so the electrons cancel except for
the difference of electronic binding energies, which is below 1e-3 of B for every
nuclide and far below the floor used here.

AME values come from a least-squares adjustment of all measured masses, reaction
energies and decay energies.  No nuclear model enters a measured (non-`#`) value.

## Units

The capability `nucleus.binding_energy` answers in joules.  The eval divides by
1.602176634e-13 J/MeV (exact) and compares in MeV.

## Uncertainty

sigma = sqrt(floor^2 + unc^2) per nuclide, no correlations.

**Floor: 3 MeV.**  Measured masses are good to keV, and no global theory comes
near that, so the measurement error cannot set the scale.  3 MeV is the round
figure usually quoted for the root-mean-square error of a liquid-drop mass formula
over the chart (the Bethe-Weizsaecker formula with five coefficients gives 2.5 to
3 MeV; this figure is quoted from memory of the literature, for example
M. W. Kirson, Nucl. Phys. A 798 (2008) 29, and was fixed before any theory in
this repository was run).  It asks: does the theory know about saturation,
surface, Coulomb repulsion, neutron-proton symmetry and pairing?

The AME uncertainties are added in quadrature.  Their median in this file is a
few keV; a handful of exotic nuclides reach several hundred keV.  AME masses are
correlated with each other through the adjustment; the correlations are ignored
because the floor dominates.

## Judgement calls

- The floor is a declared number, the same for every nuclide and every theory.
  It sets what "pass" means; the continuous distance and skill columns do not
  depend on where the pass line is drawn.
- Z >= 8 and N >= 8 is the usual lower cut of global mass and radius fits: below it
  nuclei are few-body systems and no smooth formula is expected to hold.  The light
  nuclei have their own evals (few-nucleon-*, light-nuclei-*, alpha-conjugate-*).
- **reference: null.**  The training eval stops at A = 149.  A liquid-drop formula
  whose Coulomb coefficient is fitted there misses the nuclides above A = 200 by
  about 20 MeV (baseline 'bethe-weizsacker'); deriving the Coulomb energy from the
  measured charge radius instead brings this down to about 5 MeV ('standard'),
  which is still 1.6 times the 3 MeV floor.  So nothing here passes as a point
  prediction (see slack: false below), and the eval is declared open.  Whether a microscopic energy functional fitted only below
  A = 150 would pass is not known to the author of this eval; published mass
  models are fitted to the whole chart, and their mutual disagreement away from
  the fitted region is of the same several-MeV size.
- **slack: false.**  By default the harness adds the uncertainty of parameters
  fitted elsewhere to a test eval's errors and lets a theory pass "within slack"
  when it fails as a point prediction.  Here the question is whether the numbers
  frozen below A = 150 carry over as they stand, so `slack: false` in eval.yaml
  scores the frozen values as point values.  It decides a verdict: with the
  allowance 'standard' was reported as passing within slack (the eight fitted
  parameters give its predictions a width of 0.59 sigma rms, and chi-squared
  with that covariance added gave p = 1); as a point prediction it has
  chi2 = 1248 for 468 nuclides, p = 3e-72, and fails (run of 2026-12-15).  The
  distance and skill columns still charge a theory for its predictive width;
  only the verdict ignores it.
- 3 MeV at A >= 200 is 0.2 per cent of the binding energy.  The same floor as in
  the fitted region is kept on purpose: the question is whether the accuracy
  survives the extrapolation.

## Split

A nuclide (Z, N) is in the "even" half when the first byte of sha256("Z,N") is
even, otherwise in the "odd" half.  The hash knows no physics, so the halves are
statistically alike.  Among nuclides with Z >= 8, N >= 8:

| region | eval |
|---|---|
| A < 150, even half, without 16O, 24Mg, 32S, 36Ar | the `-train` eval (theories may fit here) |
| A < 150, odd half | the `-holdout` and `-holdout-fine` evals |
| 150 <= A < 200 | not used (a gap between what is fitted and what is extrapolated to) |
| A >= 200 | the `-extrapolation` eval |

The four nuclides taken out of the training half are the alpha-conjugate nuclei
(N = Z = 2k up to 40Ca) that the hash would have put there.  Without them the
alpha-conjugate-* evals are out of sample for every theory.

The held-out half interleaves with the training half on the chart: a held-out
nuclide usually has training neighbours one nucleon away.  For a smooth formula
the holdout is therefore an interpolation test and nearly as easy as the
training set.  It catches formulas with as many parameters as nuclides, not
formulas that fit one region well.  The extrapolation eval is the hard one.
