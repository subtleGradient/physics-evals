# Sources: few-nucleon-binding

## Data

`data/binding.csv`: 4 nuclides, columns Z, N, symbol, B_keV, unc_keV.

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
- **Selection**: every particle-stable nuclide with 2 <= A <= 4: 2H, 3H, 3He, 4He.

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

**Floor: 0.5 MeV.**  Measured values are good to an electron-volt.  0.5 MeV is
about the size of what two-nucleon forces alone miss in the triton (calculations
with realistic two-body potentials underbind 3H by 0.5 to 0.9 MeV, the difference
being ascribed to three-nucleon forces; quoted from memory of the literature).  A
theory within 0.5 MeV on all four has the two-body physics right and a good part
of the three-body physics.  The floor is absolute, so it is loose for the
deuteron (B = 2.22 MeV).

The AME uncertainties are added in quadrature.  Their median in this file is a
few keV; a handful of exotic nuclides reach several hundred keV.  AME masses are
correlated with each other through the adjustment; the correlations are ignored
because the floor dominates.

## Judgement calls

- The floor is a declared number, the same for every nuclide and every theory.
  It sets what "pass" means; the continuous distance and skill columns do not
  depend on where the pass line is drawn.
- **Four points.**  This is a small eval.  It is kept because these four nuclei are
  where any microscopic theory of nuclei starts, and because the noise control is
  still clearly failed (5 decades of noise range against a 0.5 MeV window).
- **reference: null.**  The standard answer (Faddeev and Faddeev-Yakubovsky or
  hyperspherical calculations with high-precision two- and three-nucleon
  potentials) reproduces all four to better than 0.1 MeV, but needs those
  potentials and a few-body solver; neither is implemented.  The liquid drop in
  'standard' is not a theory of these nuclei and fails.
- Many theories take the deuteron binding energy as an input.  The eval cannot
  know that; a theory's parameter list and the typed-digits column show it.
