# Sources: light-nuclei-binding

## Data

`data/binding.csv`: 47 nuclides, columns Z, N, symbol, B_keV, unc_keV.

- **File**: `~/Uploads/05_particle-physics-datasets/data/nuclear/mass_1.mas20.txt`
  (AME2020, file `mass.mas20`: W. J. Huang et al. and M. Wang et al., Chin. Phys. C 45
  (2021) 030002 and 030003).
- **Where in the file**: the mass list that starts after the line beginning `1N-Z`.
  Fixed-width fields as given in the file's own header
  (`a1,i3,i5,i5,i5,1x,a3,a4,1x,f14.6,f12.6,f13.5,1x,f10.5,...`): N in columns 5-9,
  Z in 10-14, A in 15-19, element in 21-23, "BINDING ENERGY/A" in keV in columns
  55-67 and its uncertainty in columns 69-78 (1-based).
- **Extraction**: `python3 evals/nuclear/_tools/extract.py` (functions `read_ame`,
  `read_ground_states`, `particle_stable`, `light_nuclei`).
  B_keV = (binding energy per nucleon) x A, unc_keV = (its uncertainty) x A.
  Nothing is typed by hand.
- **Dropped**: every row whose binding-energy field contains `#`.  AME marks with
  `#` a value estimated from systematic trends rather than measured; those are
  predictions of a smooth mass surface, not data.  (In this region the rule drops
  nothing that the selection below would keep: every particle-stable nuclide with
  A >= 5 and Z <= 7 has a measured mass.)
- **Cross-check**: the `binding` column of the IAEA LiveChart ground-state export
  (`~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv`)
  agrees with these values exactly for all 2549 common nuclides (it is the same
  evaluation).

## Selection

**Every particle-stable nuclide with A >= 5 and Z <= 7 that has a measured mass**:
6He, 8He; 6-9Li, 11Li; 7Be, 9-12Be, 14Be; 8B, 10-15B, 17B, 19B; 9-20C, 22C; 12-23N.
47 nuclides.  The rule is stated in terms of the data tables alone, does not look
at what any theory covers, and was fixed before the eval was first run.

- **A >= 5 and Z <= 7** makes this the complement of the other ground-state evals:
  few-nucleon-* has every particle-stable nuclide with 2 <= A <= 4, and the global
  evals (`*-train`, `*-holdout`, `*-extrapolation`) start at Z = 8, N = 8.  No
  nuclide is in two of the three sets.  (Nuclides with Z >= 8 and N <= 7, 13O to
  15O and the like, are in none.)  12C is also in the fit part of
  alpha-conjugate-binding.
- **Particle-stable** is read from the IAEA LiveChart ground-state export (the file
  named under Cross-check, columns `half_life` and `decay_1`): the ground state is
  `STABLE`, or its main decay mode `decay_1` is a weak one (it begins with `B-`,
  `B+` or `EC`; beta-delayed particle emission such as `B-N` counts as weak).
  A ground state whose main mode is the emission of a neutron, a proton, two of
  them or an alpha particle (`N`, `2N`, `P`, `2P`, `A`) is an unbound resonance
  and is left out, as is a nuclide with no half-life and no weak mode listed or
  with no row in the export (13Li).
- **Left out by this rule**, although AME lists a measured mass: 5H, 6H, 5He, 7He,
  9He, 10He, 5Li, 10Li, 12Li, 13Li, 6Be, 8Be, 13Be, 15Be, 16Be, 7B, 9B, 16B, 18B,
  20B, 21B, 8C, 10N, 11N (24 nuclides).
- **The line is not a matter of taste here.**  `extract.py` asserts two other
  readings of "bound" and both give the same 47 / 24 split:
  (1) half-lives: every kept nuclide is stable or lives longer than 1 ms (the
  shortest is 19B, 2.92 ms); every dropped one has a half-life below 1e-15 s (the
  longest is 8Be, 8.2e-17 s) or none listed;
  (2) separation energies computed from the AME binding energies themselves:
  removing n, p, 2n, 2p or 4He costs energy for every kept nuclide, and releases
  energy in at least one of these channels for every dropped one (channels whose
  daughter has no measured mass are skipped).  Two cases sit within the mass
  uncertainty of the line: 22C (kept; two-neutron separation energy 0.035 MeV,
  uncertainty 0.23 MeV) and 18B (dropped; neutron separation energy -0.005 MeV,
  uncertainty 0.2 MeV).  The decay-mode column decides them.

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

**Floor: 0.5 MeV**, the floor of few-nucleon-binding and nuclear-binding-holdout-fine.
The binding energies here run from 29 MeV (6He) to 143 MeV (23N), so the floor is
1.7 to 0.35 per cent.  It asks for the structure of each nucleus (clustering, shell
closure at 12C to 16O, neutron halos), not for a smooth trend: the liquid-drop
formulas of this repository miss these nuclides by 4 to 8 MeV rms.

The AME uncertainties are added in quadrature.  Their median in this file is
1 keV; eight neutron-rich nuclides exceed 100 keV and one (19B, 525 keV) exceeds
the floor.  AME masses are correlated with each other through the adjustment; the
correlations are ignored because the floor dominates.

## Judgement calls

- The floor is a declared number, the same for every nuclide and every theory.
  It sets what "pass" means; the continuous distance and skill columns do not
  depend on where the pass line is drawn.
- **One question per nuclide, and partial answers.**  The other ground-state evals
  put all their nuclides into one request, and a theory that declines one nuclide
  has declined the eval.  Here the theories that speak about light nuclei are
  nucleus-by-nucleus calculations that cover some of the list, so the eval asks 47
  single-nuclide questions (Z and N arrays of length one).  A declined question
  becomes a point the theory does not cover (`partial: true` in eval.yaml): the
  theory is scored on the nuclides it answers, the verdict can be at most
  "partial", and its skill is multiplied by the fraction covered.  The scoring is
  the harness's standard path (`answers()` is the only method overridden).
- **Fewer than four answers is no prediction.**  A theory that answers fewer than
  4 of the 47 questions is recorded as making no prediction rather than given a
  verdict: four is the size of the smallest evals in this domain (few-nucleon-*),
  and a verdict on fewer points would be weaker than anything else on the board.
  Today this applies to 'hafstad-teller', which speaks about 12C alone here (and
  12C is one of the four nuclei its two parameters are fitted on).
- **Why these nuclei.**  Between the four-nucleon systems and 16O lie the nuclei
  that cluster and no-core calculations are made for.  Before this eval the suite
  asked about them only through 12C, so a model of light nuclei was scored on
  almost nothing it computes.  The published table of the Nuclear Geometry
  manuscript (theory 'binyamin-at-tabulated') has 10 of the 47: 6He, 6Li, 7Li, 7Be,
  9Be, 10B, 12C, 13C, 14C and 14N (its 8Be is not particle-stable and is not asked).
- **No fit mask and no training counterpart.**  A theory whose free parameters
  respond to no training eval would have them fitted here by the harness and be
  flagged "no holdout"; no theory in the repository is in that position.  The
  parameters of 'standard' and 'bethe-weizsacker' come from nuclear-binding-train
  (Z, N >= 8) and are carried down to these nuclei frozen.
- **reference: null; an open problem in this repository.**  Nothing implemented
  passes at 0.5 MeV.  In the run of 2026-12-15: 'binyamin-at-tabulated' fails on
  the 10 nuclides it covers (chi2 = 47.7, p = 7e-7, rms pull 2.2, coverage 21 per
  cent): seven are within 0.35 MeV, and 10B (2.6 MeV), 6He (1.6 MeV) and 13C
  (1.5 MeV) are not.  'bethe-weizsacker' (rms 3.9 MeV) and 'standard' (rms 8.3 MeV)
  fail on all 47; a liquid drop is not a theory of these nuclei.  The standard
  answer is ab initio: quantum Monte Carlo and no-core shell-model calculations
  with two- and three-nucleon forces reproduce the energies of the nuclei up to
  12C at about the one per cent level (stated from memory of the literature, not
  checked against a source in ~/Uploads), which is near this floor and not clearly
  inside it; none is implemented.
- **The noise control** fails by three orders of magnitude (the noise range for a
  binding energy spans five decades; the best of 15 draws has an rms pull of 1258).
