# tribimaximal-mixing

Tri-bimaximal lepton mixing, proposed by Harrison, Perkins and Scott in 2002 and for a decade the favourite
target of flavour-symmetry model building.

## What is claimed

One postulate: the second neutrino mass state is an equal mixture of the three flavours, and the third is an
equal mixture of muon and tau flavour with no electron part. From the matrix of squared moduli this gives
sin²θ12 = 1/3, sin²θ23 = 1/2 and sin²θ13 = 0. The module computes the angles from the matrix.

The status of the answers is "postulated", not "derived": the pattern was chosen with the measured angles of
2002 in view, and the manifest charges 6 bits for that choice (the implementer's estimate).

## What is borrowed

Nothing.

## What is out of scope

The two mass-squared splittings: the pattern does not involve the masses. Those two cases of
`particle/neutrino-oscillations` are left unanswered. Everything else on the board is out of scope too.

## What fails

θ13. The pattern says exactly zero; reactor experiments (Daya Bay, RENO, Double Chooz, from 2012) measure
sin²θ13 = 0.022 with an error of 3 percent, some 37 standard deviations from zero. The pattern is excluded.
The other two angles are within about 2.2 standard deviations (θ12) and 1.2 (θ23) of the NuFIT 6.0 values
with the eval's error model. The expected verdict on the three answered cases together is FAIL.

## Scan

The answer scan (`./pe scan`, 2026-12-15) reports nothing for this theory. That is weak evidence: the scan
looks only at literals of four or more digits, and the only numbers in the source are the fractions 1/3 and
1/2 and zero, which are the postulate.

## Last run (2026-12-15, with probes)

`particle/neutrino-oscillations`: FAIL, 3 of 5 cases answered, chi2/dof 461 (sin²θ12 2.2σ, sin²θ23 1.2σ,
sin²θ13 37σ), closeness 28.5 percent. The off-grid question (inverted ordering) is answered for the three
angles. Every other eval: not declared.
