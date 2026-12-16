# particle/muon-pair-asymmetry

**Question.** In e⁺e⁻ → μ⁺μ⁻ at 189 to 207 GeV, with little energy radiated away, how much more
often does the μ⁻ continue in the direction of the incoming e⁻ than go backwards?

**Why this eval.** A muon pair made by one photon has a forward–backward symmetric distribution.
The measured asymmetry, about +0.55, is the interference of the photon's amplitude with the Z's:
one calculation needs the electromagnetic and the weak interaction together. Below the Z the same
tree-level formula gives a negative asymmetry (−9% at 34 GeV; from memory, that is where it was
first seen, at PETRA). The owner's upload has a TASSO record of 1982, but its table holds only
fitted couplings, so the eval uses the LEP 2 energies.

**Data.** OPAL 2004, HEPData Table 8, the sample with s′/s > 0.7225, seven energies; mean energies
from Table 1. Copied unmodified ([`data/hepdata-lep2-muon-pairs/`](../../../data/hepdata-lep2-muon-pairs/)).

| √s (GeV) | 188.6 | 191.6 | 195.5 | 199.5 | 201.6 | 204.9 | 206.6 |
|---|---|---|---|---|---|---|---|
| A_FB | 0.548 ± 0.039 | 0.341 ± 0.115 | 0.683 ± 0.055 | 0.637 ± 0.059 | 0.489 ± 0.104 | 0.512 ± 0.063 | 0.508 ± 0.050 |

**Error model, stated before any theory was run.** Statistical errors independent; the systematic
error (0.005 to 0.006 per point) fully correlated between the energies.

**What is theory-laden.** The extrapolation to the full solid angle and the removal of
initial–final-state interference use Standard Model programs; s′ is reconstructed assuming one
photon along the beam. See `eval.yaml`.

**Known weaknesses.** One experiment of four, seven points of similar energy: the eval mostly
measures one number (the asymmetry near 200 GeV) seven times. The asymmetry's strong energy
dependence around the Z, which would test more, needs a treatment of initial-state radiation.

**Results (2026-12-15, first runs; the eval was committed before any row answered).**

| row | A_FB at 188.6 … 206.6 GeV | verdict | closeness |
|---|---|---|---|
| measured | 0.548, 0.341, 0.683, 0.637, 0.489, 0.512, 0.508 | | |
| `status-quo` (tree-level γ and Z, no radiation) | 0.565 falling to 0.546 | PASS, χ²/dof 1.77 (7 points) | 86.7% |
| `qed-one-photon-exchange` | 0 | FAIL, χ²/dof 91 | −6.2% |

The status quo's χ² comes mostly from two points (191.6 GeV low by 1.9σ, 195.5 GeV high by 2.3σ);
the scatter of the seven measurements about any smooth curve is of that size.
