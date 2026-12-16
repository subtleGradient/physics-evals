# particle/regge-trajectories

**Question.** Given the spins and masses of the spin-1 and spin-2 members of a meson family
(ρ(770) and a2(1320); K*(892) and K2*(1430); ω(782) and f2(1270); φ(1020) and f2′(1525)), what are
the masses of the spin-3 and spin-4 members?

**Why this eval.** Hadrons of one flavour content and rising spin lie close to straight lines when
the squared mass is plotted against the spin (Chew and Frautschi). A model of a hadron as a
relativistic rotating string gives that; a non-relativistic oscillator gives masses equally spaced in
spin; a rigid rotor gives J(J+1). Two given members fix every constant of each rule, so the eval
compares the rules with nothing to adjust.

**Data.** Masses from the PDG 2025 mass table (vendored, by Monte Carlo number; charge states
averaged). Which states form a family is read from Table 15.2 of the PDG 2026 quark-model review
(names only; [`data/pdg-2026-typed/regge_families.yaml`](../../../data/pdg-2026-typed/regge_families.yaml)).

| family | given | asked (measured, MeV) |
|---|---|---|
| isovector | ρ(770) 775.2, a2(1320) 1318.2 | ρ3(1690) 1688.8 ± 2.1, a4(1970) 1967 ± 16 |
| strange | K*(892) 893.6, K2*(1430) 1429.9 | K3*(1780) 1779 ± 8, K4*(2045) 2048 ± 9 |
| isoscalar-light | ω(782) 782.7, f2(1270) 1275.4 | ω3(1670) 1667 ± 4, f4(2050) 2018 ± 11 |
| isoscalar-strange | φ(1020) 1019.5, f2′(1525) 1517.3 | φ3(1850) 1854 ± 7 |

**Error model, stated before any theory was run.** The published mass errors, with the errors of
the two given masses carried through a relation linear in M² (below 2 MeV). Nothing is added for
the widths of the states (50 to 320 MeV), although the mass of so broad a state is not defined to
2 MeV. The consequence was known when this was written: **no simple rule passes strictly**, and
the eval is read through its closeness. The alternative, an allowance proportional to the width,
would have been an invented number chosen with the straight-line answer in view.

**Known weaknesses.**
- Seven numbers; the families are quark-model assignments.
- The spin-5 and spin-6 states (ρ5(2350), a6(2450), K5*(2380)) are not in the mass table used and
  are left out.
- Only mesons; baryon families (N, Δ, Λ) are not included.
- The person who added the eval knew the straight-line answer for the isovector family, and that it
  does not pass strictly.

**Results (2026-12-15, first runs).** Predicted masses in MeV; in brackets the deviation in per cent.

| row | ρ3 1688.8 | a4 1967 | K3* 1779 | K4* 2048 | ω3 1667 | f4 2018 | φ3 1854 | verdict | closeness |
|---|---|---|---|---|---|---|---|---|---|
| `status-quo` (straight line in M²) | 1695 (+0.4) | 2003 (+1.8) | 1814 (+2.0) | 2130 (+4.0) | 1625 (−2.5) | 1912 (−5.3) | 1888 (+1.8) | FAIL, χ²/dof 48 | 69.5% |
| `oscillator-quark-model` (equal spacing in M) | 1861 (+10) | 2404 (+22) | 1966 (+11) | 2502 (+22) | 1768 (+6) | 2261 (+12) | 2015 (+9) | FAIL, χ²/dof 1388 | 37.9% |

The status quo fails strictly, as expected: a straight trajectory through two states gives the next
two to between 0.4% and 5%, and the published mass errors are 0.1% to 0.8%. This is a cell where
the status quo's implementation is a rule of thumb; lattice QCD computes these masses, and nothing
here does.
