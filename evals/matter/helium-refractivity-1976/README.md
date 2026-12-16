# matter/helium-refractivity-1976

**Question.** Helium gas at 0 °C and one atmosphere (a stated number of atoms per cubic metre; each atom a nucleus
of charge 2 and two electrons). By how much does its refractive index exceed one, at 25 wavelengths between 0.168
and 0.288 µm?

**Why it is here.** It is the simplest piece of ordinary matter whose optical constant can be computed from nothing
but the constants of nature: the Schrödinger equation for two electrons gives the atom's polarizability, and
electromagnetism turns a polarizability and a density into a refractive index. The answer needs **two sectors in
one calculation** (quantum, electromagnetism), and nothing fitted. A theory with no account of the atom has to
decline; a theory of light in which the medium does not disperse gets the slope wrong; a wrong atom gets the size
wrong.

## Data

One case, 25 numbers: the table of Smith, Huber and Parkinson (1976) as transcribed in the refractiveindex.info
database ([data/refractiveindex-info/He/nk/Smith.yml](../../../data/refractiveindex-info/He/nk/Smith.yml)), n − 1
from 3.782e-5 at 0.168 µm to 3.554e-5 at 0.288 µm. The number density is an input, from the helium equation of state
at the stated conditions ([data/coolprop-noble-fluids](../../../data/coolprop-noble-fluids/PROVENANCE.md)).

## Error model (ours, written before any theory was run)

The file prints no uncertainty. Two rules, computed in `build.py` from files:

- point error: the larger of one unit of the last printed digit (1e-8) and the scatter of the table about a smooth
  curve through itself (2.6e-8, or 0.07 % of n − 1);
- common error on all 25 points: the larger of the krypton lab-to-lab difference for the same apparatus (0.12 %) and
  the r.m.s. difference from the Mansfield–Peck formula extrapolated from the visible (0.26 %).

Because the errors are ours, the verdict is a band in χ² per degree of freedom (PASS ≤ 2, TENSION ≤ 4).

## Weaknesses

- The table against the extrapolated long-wavelength formula drifts by 0.4 % across the range. One of the two
  laboratories has a slope error of that size, or the one-term formula does not extrapolate. A common scale error
  does not cover a drift, so a correct theory may be left with a residual slope.
- One gas, one laboratory, one case. No holdout: there is one block.
- The database is a transcription; the paper is not on this machine.

## Counted?

No (`counts: false`): the reviewer's ruling for all four optical evals. The errors are ours, the data show the
gas-scale allowance of the sister evals to be too tight, and the status quo's answer here was changed once after
its first run (below). It is the first of the four to count once the paper with its own uncertainties is on this
machine.

## Who answers (run of 2026-12-16, with probes)

| row | verdict | what it does |
|---|---|---|
| status-quo | TENSION, χ²/dof 2.94 (2.89 with its stated uncertainty of 1 part in 10⁴) | helium's polarizability from the two-electron Schrödinger equation, computed in `theories/status-quo/modules/optics.py` (ground energy −2.903723 hartree, α(0) = 1.38323 a₀³; with the repulsion switched off the code returns the closed forms −4 and 0.5625), reduced-mass factor, Lorentz–Lorenz |
| independent-electron-atom | FAIL, closeness 12 %, 61 % low | the same without the electrons' repulsion |
| non-dispersive-ether | declines | no atoms |

The status quo lies 0.19 % below the table at 0.168 µm and 0.16 % above it at 0.288 µm. Its calculation is good to
a part in 10⁴, so the 0.35 % slope is the table's (or its transcription's); the error model named this in advance
as only partly covered. For comparison, not scored: inside the range where the Mansfield–Peck formula was fitted
(0.48 to 2.06 µm) the same calculation is 0.22 to 0.23 % below that formula at every wavelength, a constant
offset with no slope, and 0.05 to 0.06 % below the Cuthbertsons' formula (0.28 to 0.55 µm).

**Two runs of the status quo, both reported.** The first run left out the finite mass of the nucleus and stated
5 parts in 10⁴ as uncomputed: χ²/dof 2.97, and 2.00 with that stated uncertainty (a PASS by a hair). The
reduced-mass factor (+4.1 parts in 10⁴, computed, not fitted) was then added and the stated uncertainty lowered
to 1 part in 10⁴: χ²/dof 2.94, and 2.89 stated. The change was made to remove a pass that rested on a stated
allowance rather than on a calculation.
