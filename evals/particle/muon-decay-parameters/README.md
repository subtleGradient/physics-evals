# particle/muon-decay-parameters

**Question.** A polarized muon at rest decays into an electron and two unseen neutral particles.
What do the electron's energy spectrum, its angular asymmetry about the muon spin and its own
polarization look like? Six numbers (ρ, η, δ, ξ·P, ξ′, ξ″), one case each.

**Why this eval.** Muon decay is the cleanest weak process: no hadrons. The six parameters are
bilinear in the couplings of the most general four-fermion interaction, so each Lorentz structure
of the weak interaction (V−A, V+A, a parity-conserving vector coupling, scalar, tensor) gives a
definite set of numbers with no adjustable constant. It ranks those structures.

**Data.** The averages of the PDG 2026 muon listing, PDF pp. 9–11, typed with the line each was
read from ([`data/pdg-2026-typed/muon_listing.yaml`](../../../data/pdg-2026-typed/muon_listing.yaml)):

| parameter | measured | dominant experiment |
|---|---|---|
| ρ | 0.74979 ± 0.00026 | TWIST 2011 |
| η | 0.057 ± 0.034 | Danneberg et al. 2005 (transverse positron polarization) |
| δ | 0.75047 ± 0.00034 | TWIST 2011 |
| ξ·P | 1.0009 +0.0016 −0.0007 | TWIST 2011 |
| ξ′ | 1.00 ± 0.04 | Burkard et al. 1985 |
| ξ″ | 0.98 ± 0.04 | Prieels et al. 2014 |

**Error model, stated before any theory was run.** The listing's errors; the one asymmetric error
is replaced by the mean of its two sides (0.00115). The parameters are scored as independent
although ρ, δ and ξ·P share one experiment; the listing prints no correlations.

**What is theory-laden.** The parametrization itself (a local four-fermion interaction with
massless neutrinos), and the radiative corrections removed by the experiments. See `eval.yaml`.

**Sign of ξ·P.** Only the product of ξ and the muon polarization from pion decay is measured. A
theory in which both the pion decay and the muon decay are right-handed (V+A) flips both factors
and predicts the same product, +1, as V−A; it is caught by ξ′, the helicity of the positron. The
output is defined by what is observed so that such a theory answers +1 without ambiguity.

**Known weaknesses.**
- The eval cannot tell V−A from a purely scalar left-handed coupling (PDG 2026 review, Sec. 57.3).
  Inverse muon decay excludes that; it is not scored here.
- A theory that answers with the six V−A constants and nothing else passes. The answers are
  rational numbers that follow from one amplitude; there is nothing to fit, and nothing to probe.
- TWIST's correlations are not used (the paper is not on this machine).

**Results (2026-12-15, first runs; the eval was committed before any row answered).**

| row | ρ | η | δ | ξ·P | ξ′ | ξ″ | verdict | closeness |
|---|---|---|---|---|---|---|---|---|
| measured | 0.74979(26) | 0.057(34) | 0.75047(34) | 1.0009(+16 −7) | 1.00(4) | 0.98(4) | | |
| `status-quo` (V−A) | 3/4 | 0 | 3/4 | 1 | 1 | 1 | PASS, χ²/dof 1.04 (largest: η at 1.7σ) | 97.1% |
| `weak-v-plus-a` | 3/4 | 0 | 3/4 | 1 | −1 | 1 | FAIL on ξ′ alone (50σ) | 83.7% |
| `weak-vector-parity-conserving` | 3/8 | 0 | unanswered | 0 | 0 | 2 | FAIL (ρ, ξ·P, ξ′, ξ″) | 4.7% |

The closeness of V+A, 84%, is the point: five of six numbers are identical to V−A's.
