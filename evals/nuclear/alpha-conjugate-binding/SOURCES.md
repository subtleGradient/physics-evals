# Sources: alpha-conjugate-binding

## Data

`data/binding.csv`: 10 nuclides, columns Z, N, symbol, B_keV, unc_keV.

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
- **Selection**: N = Z = 2k for k = 1..10: 4He, 8Be, 12C, 16O, 20Ne, 24Mg, 28Si, 32S, 36Ar, 40Ca.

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
this repository was run).  The same floor as the global evals is used.

The AME uncertainties are added in quadrature.  Their median in this file is a
few keV; a handful of exotic nuclides reach several hundred keV.  AME masses are
correlated with each other through the adjustment; the correlations are ignored
because the floor dominates.

## Judgement calls

- The floor is a declared number, the same for every nuclide and every theory.
  It sets what "pass" means; the continuous distance and skill columns do not
  depend on where the pass line is drawn.
- **Fit mask.**  A theory may fit parameters on 4He, 8Be, 12C and 16O
  (`fit_mask`: A <= 16); the score is on the six nuclei 20Ne to 40Ca.  Parameters
  that a theory has already fitted on a training eval are not refitted here.
- No member of this list is in nuclear-binding-train (the four that the hash had
  put there, 16O, 24Mg, 32S and 36Ar, were taken out), so the eval is out of
  sample for a theory whose parameters were fitted there.  20Ne, 28Si and 40Ca
  are also in nuclear-binding-holdout.
- **Why this set.**  Alpha-conjugate nuclei are the classic test bed of cluster
  models (Hafstad and Teller 1938).  The list stops at 40Ca, the end of the sd
  shell and the last stable N = Z nucleus.  AME has 44Ti, 48Cr, 52Fe and 56Ni as
  well; stopping at 40Ca was also chosen so that the published table of the
  Nuclear Geometry manuscript (theory 'binyamin-at-tabulated'), which has every
  member up to 40Ca but not 44Ti and 48Cr, can be scored.  This is a judgement
  call in favour of getting that model onto the board.
- **8Be** is unbound against two alpha particles by 92 keV; its mass is
  nevertheless measured (from the resonance energy) and it is in the fit part.
- **reference: hafstad-teller**, the one-formula alpha-bond model, because this is
  the eval written for cluster models.  'standard' (liquid drop plus shell term,
  parameters from the A < 150 training set) also passes (p = 0.28 on the six
  scored nuclei, against 0.31 for 'hafstad-teller'; run of 2026-12-15).
- Six scored points: a small eval.
