# galaxies/wide-binaries

**Question.** Two stars bound to each other at a separation of thousands of astronomical units feel a mutual
Newtonian acceleration below 10⁻¹⁰ m/s², the acceleration at which galaxies stop following Newton's law with
their visible matter. Is the attraction between the two stars stronger than G M / r² there? The theory
returns the factor, averaged over the orientations of the pair with respect to the Galactic field, at the
wide end of the samples.

**Why it is here.** It is the one test of MOND against dark matter in which dark matter has nothing to
adjust: the local density of a halo is negligible inside a binary, so Newton predicts exactly 1, while MOND
with the Galactic external field predicts a definite factor above 1. Two analyses of the same Gaia DR3
catalogue are in the upload folders (`02a_` and `02b_…/mond-aqual`), and they disagree.

**Data** (typed in `data/modified-gravity-tests/wide_binaries.yaml`, pages there, machine-checked):

| case | what is printed | target | external field given |
|---|---|---|---|
| chae-2023 | g_obs/g_pred = 1.43 ± 0.06 at g_N = 10⁻¹⁰·¹⁵ m/s² (abstract) | 1.43 ± 0.06 | 2.26 × 10⁻¹⁰ m/s² (p.17) |
| banik-2024 | α_grav = −0.021 +0.065 −0.045 (abstract); α_grav = (√η − 1)/0.193 (Eq. 39) | 0.992 ± 0.021 | v²/R = 2.14 × 10⁻¹⁰ m/s² from 232.8 km/s and 8.2 kpc (p.12) |

**Error model (fixed before any theory was run).** The published errors. Banik's asymmetric error on α_grav
is made symmetric (0.055) and carried through the paper's own Eq. (39). Gaussian, PASS for p ≥ 0.0027.

**Counted?** No (`counts: false`). The two targets are 7 of their combined standard deviations apart. No
theory can pass both, so the eval records which analysis each theory agrees with and decides nothing. We do
not pick a winner.

**Who is favoured by this eval existing.** Nobody, by construction: Newtonian rows pass the Banik case and
fail the Chae case; MOND rows with a gradual interpolating function do the reverse. A MOND row with the
sharper "standard" function (boost about 1.07) fails both. If the eval were counted with one case only it
would favour whoever that analysis favours; that is the reason it is not.

**Weaknesses.** Both targets are reductions that assume a population of undetected companions; the answer is
asked "at the widest separations" while Chae's number belongs to a bin and Banik's to a global scaling;
Banik's target uses the authors' approximate conversion. A constant 1 does not respond to the external
field, so the jitter probe cannot distinguish a derived 1 from an asserted one.
