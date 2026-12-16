# sm-massless-neutrinos

The Standard Model of leptons as written in 1967 and used until neutrino oscillations were established in
1998 to 2002: left-handed neutrinos only, one Higgs doublet, no mass term for neutrinos.

## What is claimed

- All three neutrino masses are zero, so both mass-squared splittings are zero. This is derived from the
  field content, with no number put in.
- Mixing angles are not defined in this theory. It leaves those three cases of
  `particle/neutrino-oscillations` unanswered and says why. The eval's README fixed this treatment before
  the theory was run: the theory is scored on the two splittings only.

## What is borrowed

Nothing.

## What fails

Both splittings. The measured values are 7.49e-5 eV² and 2.513e-3 eV² with errors of 3 and 1 percent. In
linear terms zero is 40 and 119 standard deviations away. The harness scores an output with a logarithmic
prior on the logarithmic scale, where zero lies off the bottom: it reports chi2/dof 6.4e7 and a closeness of
−14 percent (worse than a blind draw from the prior) on the two answered cases, verdict FAIL. The size of
that chi2 is a convention for "zero on a log scale"; the verdict does not depend on it. This failure is the
reason the theory is on the board: neutrino oscillation is the established laboratory result that the
Standard Model as first written cannot accommodate without adding fields or operators.

It answers nothing else. The rest of the 1967 theory (the W and Z, the weak mixing angle) is what the
`standard-model` and `status-quo` theories on the board implement.

## Scan

The answer scan (`./pe scan`, 2026-12-15) reports nothing for this theory. The module contains no numeric
literal other than zero.

## Last run (2026-12-15, with probes)

`particle/neutrino-oscillations`: FAIL, 2 of 5 cases answered, chi2/dof 6.4e7, closeness −14.2 percent. The
off-grid question (inverted ordering) is answered for the two splittings. Every other eval: not declared.
