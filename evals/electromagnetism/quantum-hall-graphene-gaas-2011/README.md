# electromagnetism/quantum-hall-graphene-gaas-2011

**Asked.** Two sheets of electrons, one in a GaAs/AlGaAs heterostructure and one in a single layer of carbon atoms on
silicon carbide, sit below 2 K in fields of 9.5 T and 14 T, each on the step of index 2 of its Hall resistance. By what
fraction do the two Hall resistances differ? Observable `hall.plateau_resistance_difference`; one number.

**Data.** Janssen et al. (NPL and BIPM), arXiv:1202.2985, first published in 2011: the weighted mean of about 100 hours
of direct comparison with a cryogenic current comparator is (−4.7 ± 8.6) × 10⁻¹¹, combined standard uncertainty
8.7 × 10⁻¹¹. Typed in [data/quantum-hall/janssen2012.yaml](../../../data/quantum-hall/janssen2012.yaml) with pages in
[PROVENANCE.md](../../../data/quantum-hall/PROVENANCE.md).

**Why it is on the board.** It is a classic of the kind the suite lacks: a number that does not depend on the material,
the density, the field or the purity of the sample, to nine parts in 10¹¹, in two materials whose electrons obey
different wave equations (massive carriers in GaAs, massless Dirac-like carriers in graphene). It is not a cross-sector
eval: quantum mechanics and electromagnetism are one domain by the board's rule.

**A null test with a handle.** The measured difference is zero within its error, and zero is the cheapest guess. The
handle is the step index of the first device: a theory that derives equal resistances for equal indices must say what
the difference is for unequal ones (index_b / index_a − 1), and the jitter probe checks that it does. The probe also
moves the field of one device, to which a plateau does not respond and a classical Hall resistance does.

**What the eval can and cannot show.**

- It can fail a theory in which the Hall resistance is the field over the density times the charge (classical carriers):
  that differs between these two devices by tens of per cent. It can fail a material-dependent correction larger than
  about 3 parts in 10¹⁰.
- It cannot show that the step equals h / 2e²: only a ratio was measured, and the authors say so.
- It cannot tell apart theories that both give exact quantisation.
- One number; the individual comparison points are in a figure only; no holdout.

**Theory-laden.** See `theory_laden` in [eval.yaml](eval.yaml).

**Scores.** None yet: this is the red commit. No theory answers `hall.plateau_resistance_difference`.
