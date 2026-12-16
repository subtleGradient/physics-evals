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

## Who answers

See the table in [docs/session3/pk-optics2.md](../../../docs/session3/pk-optics2.md) for the numbers of the last run.
