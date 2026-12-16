# dirac-milne

The Dirac–Milne universe of A. Benoit-Lévy and G. Chardin, arXiv:1110.3054
(`~/Uploads/01a_arxiv-outsider-toes/dirac-milne/src__1110.3054.pdf`). Written by Claude (context th-outsider),
2026-12-15.

## What the theory says

- **Postulate.** The universe holds equal amounts of matter and antimatter, and antimatter has a negative
  active gravitational mass (the authors' analogy: electrons and holes in a semiconductor).
- **Consequence.** On large scales the universe is gravitationally empty: the scale factor is linear in
  time, as in Milne's model. This "directly solves the age and horizon problems" (abstract) without inflation
  or dark energy.
- **What the paper computes.** (1) Supernova distances: "no cosmological parameter dependence", and a fit as
  good as flat ΛCDM on SNLS data once an offset of 0.06 mag between nearby and distant samples is allowed
  (pp.9–10). (2) Nucleosynthesis lasting decades instead of minutes: helium-4 and lithium-7 at observed
  levels for η = 8.8 × 10⁻⁹; deuterium and helium-3 destroyed thermally and remade by annihilation at domain
  boundaries, which needs domains of 10¹⁵ cm at 1 keV (pp.4–8). (3) The acoustic scale: the sound horizon is
  far larger than in the standard model, the angular distance to last scattering is 169 times larger, and
  the two nearly cancel, giving a multipole "ℓ_a ∼ 160" against "the standard value ... ℓ_a ∼ 300" (p.11).

## What is computed here

| observable | answer | whose |
|---|---|---|
| supernova distance moduli, BAO ratios (shape) | Milne's distances | the same numbers as `theories/milne` (declared lineage); nothing new |
| temperature of the background at redshift z, time dilation | T0(1+z), 1+z | as in any expanding model |
| acoustic scale of the microwave background | 100 θ* from Eqs. (27)–(28) with the paper's η, R and the onset at 170 MeV: about 2.1, ℓ ≈ 150 | **the row's own number**; the paper's evaluation is ℓ_a ∼ 160 |
| H(z), absolute distances | out of scope | the paper prints no Hubble constant |
| primordial abundances | no eval here | the paper's helium and lithium are fitted through η; deuterium needs the domain size |

The acoustic scale is the sharp statement. Planck measures 100 θ* = 1.0411 to three parts in 10⁴
(`cosmology/planck2018-acoustic-scale`); the model gives twice that. The authors call a factor of two
"an almost exact compensation" given "the numerous approximations in the model", which was a fair thing to
say of a first estimate in 2012 and is a failure by about two thousand standard deviations on the eval as
posed (last run, 2026-12-15: 2,186σ).
The computed value depends only logarithmically on the onset temperature (170 MeV → 17 MeV changes it by
11%), so no choice of onset repairs it.

## What is honest to say

- The supernova and BAO cells are Milne's and fail or pass exactly as `milne` does; this row should not be
  read as a second confirmation or refutation.
- The paper itself lists what could kill the model: BAO at the standard scale ("would ... provide a strong
  constraint on the Dirac-Milne universe", p.11; they have since been measured at that scale by several
  surveys, which the BAO evals here hold), a crossover quark–hadron transition (p.11), and the gravity of
  antimatter. The last is a laboratory measurement (free fall of antihydrogen at CERN); no paper on it is in
  the upload folders, and no eval here holds it. It is the data this row most needs.

## Who is favoured by this row existing

ΛCDM, on the acoustic scale. The row is owed the statement that it has no free parameter in its expansion
history and says so.
