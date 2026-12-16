# quantum/bell-human-choices — the BIG Bell Test: does it matter who chooses the settings?

**What is asked.** Bell's theorem assumes that the settings of the analysers are independent of whatever the
source sends. On 30 November 2016 about 100 000 volunteers typed random bits that set the analysers of thirteen
experiments. Two of them interleaved, in one run on one apparatus, trials whose settings came from the
volunteers with trials whose settings came from a quantum random number generator. The eval gives a theory the
contrast of the source as the generator's trials show it, and asks for the CHSH value of the people's trials.

**What a theory must supply.** The rule of `bell.chsh`, and a position on whether the origin of the settings
matters. Quantum mechanics says it does not. A local theory with free settings answers at most 2. A theory that
explains the correlations by a dependence between the source and the device that sets the analysers would be
entitled to two different values here; `superdeterminism`, as it stands in the literature and in this
repository, predicts none.

## Cases (typed with pages in `data/quantum-foundations/bell_tests.yaml`, block `bigbelltest2018`)

| case | system | S, generator's settings (input) | S, people's settings (target) |
|---|---|---|---|
| vienna-2016-photons-human-settings | photon pairs, polarization; 200 s | 2.643 ± 0.006 | 2.639 ± 0.008 |
| munich-2016-atom-photon-human-settings | one atom and one photon, 400 m; 13 h | 2.413 ± 0.0223 (19 898 events) | 2.427 ± 0.0223 (19 716 events) |

**Error model** (the pack's rule, fixed in `bell-chsh` before this eval existed): the two printed errors in
quadrature, 0.010 and 0.032.

## What the theories score

| theory | answers | verdict |
|---|---|---|
| status-quo, quantum-theory (pilot-wave, superdeterminism borrow it) | 2.643, 2.413 | PASS, χ²/dof 0.18 (each case within half a standard deviation) |
| local-hidden-variables (and hydrodynamic-pilot-wave, which borrows it) | 2, 2 | FAIL, 65σ with these errors (81σ and 19σ with the printed errors, as the paper says) |

## Who is favoured, and known weaknesses

- Quantum mechanics; the author knew the answers (`selected_for`). The paper itself says "no statistically
  significant difference in the results for the two sets can be observed".
- The test is of "the same apparatus gives the same S whoever chooses", plus "above 2". Both experiments leave
  the detection or the locality loophole open; the BIG Bell Test was about the choice of settings, not about
  closing the others.
- Munich's analyser directions are assumed (the paper prints the bases of the photon, not the atom's angles).
- Eleven other experiments of the collaboration are not used: they print one S each with no second run to
  characterise the source (Brisbane, Zürich, Nice, Barcelona, Buenos Aires, Concepción), or test other
  inequalities (steering, a Bell inequality for time-energy, a measurement-dependent-locality bound, the NIST
  Clauser-Horne test with K = (1.65 ± 0.20) × 10⁻⁴). Their S values, 2.25 to 2.79, are all above 2.
