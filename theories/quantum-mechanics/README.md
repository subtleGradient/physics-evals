# quantum-mechanics

Non-relativistic quantum mechanics of 1926 to 1929, as the step between [bohr](../bohr/) and
[dirac](../dirac/) on the way to the bound-state QED of [standard-model](../standard-model/).

## What the theory is

The Schroedinger equation for electrons and a point nucleus with Coulomb forces. The nucleus moves
(reduced mass, and for two electrons the mass-polarization term). There are no spin-dependent forces,
no relativity and no radiation field. No parameter.

## What is claimed

- One electron: the levels are Bohr's, E_n = -(1/2) mu c^2 (Z alpha)^2 / n^2, for every l and j. On the
  hydrogen evals this row is identical to the bohr row (computed here, not borrowed).
- Two electrons: the non-relativistic energy of the Hylleraas variational calculation. This is what
  Bohr's model could not do and what Dirac's one-electron equation does not address.

## Where the code comes from

Nothing is borrowed (turn 5).  `modules/atomic_twoelectron.py` and `modules/atomic_bethe.py` were copied
from theories/status-quo, which had them for its own two-electron atoms: the Hylleraas calculation is this
theory's Schroedinger equation, so the row owns and is charged for it.  Only the non-relativistic part is
used: the Breit-Pauli terms of order alpha^2, the radiative terms of order alpha^3 and the higher orders are
left out, and for the levels 1s.nl with l >= 1 the routine is called with its fine-structure constant set
to zero.  Until turn 5 the one-electron formula was borrowed from theories/bohr and the two-electron files
from theories/status-quo.

## What fails

Everything fails strictly, as it should: the missing physics is of relative order (Z alpha)^2, and
spectroscopy is far more precise. The stated uncertainty covers the numerical truncation only, so the
missing relativity shows as a failure and not as a wide error bar. The fine-structure and Lamb-shift
intervals are zero in this theory.

Out of scope: everything outside the atomic pack, and alpha and the proton-to-electron mass ratio,
which are inputs.

## Last run

Run with probes, all evals, in the sandbox (`./pe run -t quantum-mechanics -q`). Closeness is over the counted evals of a pack, an
unanswered eval counting as zero; a firm pass is a strict PASS that is not flagged as marginal.

| pack | closeness | firm passes / counted evals | strict verdicts, every eval of the pack | status quo, closeness |
|---|---|---|---|---|
| atomic | 62.9% | 0 / 5 | 7 FAIL, 2 unanswered | 76.3% |
| cosmology | 0.0% | 0 / 8 | 16 unanswered | 96.4% |
| dynamics | 0.0% | 0 / 7 | 8 unanswered | 99.9% |
| galaxies | 0.0% | 0 / 3 | 6 unanswered | 86.8% |
| gravity | 0.0% | 0 / 6 | 6 unanswered | 99.9% |
| lorentz | 0.0% | 0 / 6 | 6 unanswered | 99.8% |
| nuclear | 0.0% | 0 / 5 | 8 unanswered | 61.1% |
| particle | 0.0% | 0 / 8 | 8 unanswered | 96.5% |

Mean closeness over the 8 packs: **7.9%** (status quo: 89.6%). Firm passes on counted evals: 0, of which 0 are not borrowed. Numbers carried: 56 knob bits, 0 declared parameters.

On the atomic pack the ladder reads: dirac 15.9% (one electron only, so it declines helium), bohr 52.7%,
this row 62.9%, standard-model 76.3%. On the helium ionization energy alone: bohr 11.3%, this row 56.9%,
standard-model 85.8%.
