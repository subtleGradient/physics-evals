# lyttleton-bondi-1959

A famous miss, kept to calibrate one eval. Built by the helper pk-limits in session 3.

## What is claimed

In 1959 Lyttleton and Bondi proposed that the expansion of the universe is electrical: if the proton's charge
exceeded the electron's by a tiny fraction y, every atom would carry a charge, smoothed-out matter would repel
itself, and for y above m_H √(4πε₀G)/e = 0.90 × 10⁻¹⁸ the repulsion would beat gravity. They took y ≈ 2 × 10⁻¹⁸.

**The original papers are not on this machine.** The value of y is from memory and is marked so in the manifest.
What is on this machine is the sentence in Bressi et al. (arXiv:1102.2766, p.1) that "a small deviation from the
neutrality of matter could explain the expansion of the universe", with the two 1959 papers as its references,
and the threshold, which follows from constants (`derivations/threshold.py`).

## What the row does

One cell, `particle/neutrality-of-matter-sf6`: a body of Z protons, Z_e electrons and N neutrons has charge
[Z − Z_e + y(Z + N)] e. For SF₆ that is 2.9 × 10⁵ in the eval's units (10⁻²¹ e), against a measured −15 ± 161:
**FAIL**, by about 1800 σ (run of 2026-12-16, no probes). At the threshold value of y the answer is 1.3 × 10⁵ and the verdict the same.

That the neutron carries the same excess (charge conservation in its decay) is our reading of how the proposal
was compared with experiments; with a neutral neutron the answer would be 70y instead of 146y, the same verdict.

## What is not here

The authors' modification of Maxwell's equations, the creation of charge, and their cosmology are not
implemented. Every other eval is out of scope.
