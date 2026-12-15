# status-quo, nuclear sector: what is implemented and what is not

## What a working physicist computes

There is no calculation of the chart of nuclides from QCD, and none from a two-nucleon
force for A above about 100. Ground-state masses and radii are obtained from
*macroscopic–microscopic* or self-consistent mean-field models whose coefficients are
fitted to the measured masses themselves:

| model | fitted numbers | rms on measured masses |
|---|---|---|
| liquid drop (5 terms) | 5 | about 3 MeV |
| liquid drop + simple shell terms (this module) | 11 + 8 magic numbers | 1.1 MeV |
| Duflo–Zuker, FRDM, HFB, WS4 | 10 to 30 | 0.3 to 0.6 MeV (literature values, not reproduced here) |

This module implements the second row: `modules/nuclear.py`, fitted by `nuclear_fit.py` on
the dev split of `nuclear/ame2020-binding-energies` (1747 nuclides, A ≥ 17). It is the
honest "one step up" from the drop, and it is **weaker than the state of the art**; the
third row needs either a deformed single-particle potential with Strutinsky averaging and
BCS pairing, or the full Duflo–Zuker master terms, neither of which is here. The scoreboard
therefore understates the consensus by roughly a factor of two to three in rms.

## The formula

    B = a_v A − a_s A^(2/3) − a_c Z(Z−1)/A^(1/3) + a_x Z^(4/3)/A^(1/3)
        − a_sym 4T(T+1)/A + a_ss 4T(T+1)/A^(4/3) + a_p δ/√A
        + c₁ S₂ + c₂ S₂² + c₃ S₃ + c₄ S_np

with T = |N−Z|/2, δ = +1, 0, −1 for even–even, odd-A, odd–odd, and the valence variables of
Mendoza-Temis, Hirsch & Zuker (2010): with n_v valence neutrons above the closed shell
below, n̄_v holes to the closed shell above, D_n = n_v + n̄_v (same for protons),

    S₂ = n_v n̄_v/D_n + z_v z̄_v/D_z,   S₃ = n_v n̄_v (n_v − n̄_v)/D_n + (protons),   S_np = n_v n̄_v z_v z̄_v/(D_n D_z).

The closed shells 2, 8, 20, 28, 50, 82, 126 (and 184 above) are **put in by hand** and
declared as eight postulated parameters. In the shell model they follow from a mean field
with a spin–orbit term of fitted strength; that derivation is not performed here, so the
knob count charges them in full.

Radii: r = A^(1/3)(r₀ + r₁/A + r_I (N−Z)/A) + r_s S_np/A^(2/3), the form of Nerlo-Pomorska &
Pomorski (1994) plus a deformation proxy; four coefficients fitted on the dev split of
`nuclear/charge-radii` (A ≥ 17).

## Choices made, and alternatives tried (all on the dev split; 2026-12-15)

| variant | fitted | dev rms (MeV) | holdout rms (MeV) |
|---|---|---|---|
| 5-term drop with Z(Z−1) | 5 | 3.32 | 3.22 |
| + surface symmetry + Wigner | 7 | 2.49 | 2.61 |
| + S₂, S₂² | 9 | 1.48 | 1.36 |
| + S₃, S_np | 11 | 1.38 | 1.30 |
| + Coulomb exchange | 12 | 1.18 | 1.09 |
| **T(T+1) form instead of (N−Z)² and Wigner (adopted)** | **11** | **1.12** | **1.03** |
| the 12-coefficient row + S₂/A^(1/3), S_np/A^(1/3) | 14 | 0.95 | 0.90 |
| the 12-coefficient row with an extra neutron sub-shell closure at 14 | 12 (+1 closure) | 1.03 | 0.94 |

The 11-coefficient form was adopted because each term has a name in the literature; the
last two rows were left out as curve-fitting without one. Dev and holdout rms were printed
side by side during this exploration, so the holdout was not blind to the choice of form;
the coefficients themselves were fitted on the dev split only.

## Domain

A ≥ 17, the range of the fit. Below that the module abstains: standard practice for light
nuclei is an ab initio few-body calculation (Green's-function Monte Carlo, no-core shell
model) with two- and three-nucleon forces, accurate to about 1%, which is not implemented.
On `nuclear/light-nuclei-binding` the status quo is therefore absent, not wrong.

## Stated errors

Each observable returns a constant 1σ model error equal to the rms residual on the dev
split of its eval (five declared parameters). They are fitted numbers and are counted.
