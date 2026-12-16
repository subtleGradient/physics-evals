# matter/bec-vortex-dipole

**Question.** A disk-shaped Bose-Einstein condensate of rubidium-87 in a harmonic trap holds two vortices
of opposite circulation, placed symmetrically about its centre. (a) At what distance from each other, in
units of the radius of the cloud, do they stand still? (b) Displaced a little from there, at what
frequency do they circle their rest points, in units of the frequency at which a single vortex near the
centre of the same cloud would circle the centre?

**Why it is here.** It is a measurement on a real fluid in which quantum mechanics and a flowing
continuum appear in one formula. A vortex pair in a uniform classical fluid never stands still: it
travels at Γ/(2πd). In the trapped condensate each vortex also precesses about the centre because the
density is not uniform, at a rate set by the quantum of circulation h/m and by the size of the vortex
core, and there is one separation at which the two motions cancel. The rest separation therefore tests
the ratio of two effects that both need ħ, and the answer depends on ħ/m only through a logarithm, ln(R²mω/ħ).

## Data

One case, two numbers, both printed in the text of Middelkamp et al., arXiv:1104.0092 (Phys. Rev. A 84,
011605(R), 2011). The typed values with page references are in
[data/bec-vortex-dipole/middelkamp2011.yaml](../../../data/bec-vortex-dipole/middelkamp2011.yaml).

| quantity | printed | where |
|---|---|---|
| radial, axial trap frequency | 35.8(2) Hz, 101.2(5) Hz | p.1 |
| Thomas-Fermi radius | ∼ 17 µm | p.1 |
| rest separation / radius | 0.432(17), from Freilich et al., Science 329, 1182 (2010) | p.2 |
| oscillation frequency / single-vortex precession frequency at the centre | 1.66(5) | p.3 |

The atomic mass is the AME2020 value. The authors' own model numbers (0.436 and 1.52, with an interaction
factor b = 1.35) are in the data file for the reader and are not used by the eval.

## Error model (fixed before any theory was run)

The two targets carry the one-standard-deviation errors the paper prints, 0.017 and 0.05, as independent
Gaussian errors. Nothing is added and nothing was adjusted after seeing a score. The verdict is the usual
p ≥ 0.0027 on χ² with two degrees of freedom. There are two numbers, so there is no holdout.

## What is theory-laden

The full list is in [eval.yaml](eval.yaml). The points that matter most:

1. **The frequency is printed in units of a calculated quantity.** The denominator Ω₀ is the authors'
   Gross-Pitaevskii formula for single-vortex precession (their Eq. 1), evaluated with a chemical potential
   deduced from the atom number and averaged over the run. It is not a measured frequency. The second
   output is therefore less clean than the first, which is a ratio of two lengths read from images.
2. **The oscillation was not small.** The authors themselves excuse the distance between 1.66(5) and
   their 1.52 by "the relatively large amplitude of the observed vortex motion". The question asks for the
   small-amplitude value; a theory that answers it correctly may sit near 1.52 and be 2.8σ low for that
   reason, and the eval cannot tell that apart from a wrong theory.
3. **The radius is approximate** ("∼ 17 µm", no error) and shrank during each run as atoms were removed
   for imaging. In the point-vortex model both answers depend on it logarithmically; a 10 % error moves the
   separation by 0.009 (half the printed error).
4. **Two experiments under one set of inputs**: the separation is quoted from the 2010 paper, the
   frequency from 2011, same apparatus.

## What each kind of theory can say

- A quantum fluid (Gross-Pitaevskii) answers both outputs from the inputs given.
- An ideal classical fluid has no quantum of circulation and no core size. Point vortices of equal and
  opposite arbitrary circulation Γ in a uniform fluid translate together and never rest; in a
  non-uniform cloud the self-induced drift of a vortex of zero core size diverges logarithmically. A
  classical fluid has no definite answer here and should abstain.
- A theory with no fluid in it is out of scope.

## Known weaknesses

- Two data points from one apparatus; no holdout; no independent replication in this eval. Neely et al.
  (arXiv:0912.3773) observe the same physics in another trap but print only approximate orbital periods
  ("∼ 1.2 s") with no errors and no separations, so nothing from that paper is scored.
- The theoretical model on which the status quo's answer rests contains a factor b = 1.35 taken by the
  authors from a numerical study (their Ref. 18); without it (b = 1) the separation comes out 0.377,
  3.2σ from the measurement. The eval therefore tests the pair (point-vortex reduction, b), not
  Gross-Pitaevskii theory solved in full.
- Whether it should count toward totals is the lead's decision; it is left counted because both targets are
  measured numbers with published errors and the error model was fixed in advance. If only one output
  were to count, it should be the separation.

## Not built: the temperature of analogue Hawking radiation

The companion eval asked for (the measured temperature of the radiation from a sonic horizon against the
measured analogue surface gravity) was not built. Muñoz de Nova et al. (arXiv:1809.00913v1) print the
temperature *predicted* from the measured density profile, 0.35 nK, and compare it with the measured
correlation spectrum in a figure; the preprint prints no fitted temperature, no error and no horizon
gradients. Steinhauer (arXiv:1510.00621) prints a measured temperature without an error and without a
measured surface gravity. A target typed from either would be Hawking's formula restated, or a figure
read by eye. See [data/bec-vortex-dipole/PROVENANCE.md](../../../data/bec-vortex-dipole/PROVENANCE.md).
