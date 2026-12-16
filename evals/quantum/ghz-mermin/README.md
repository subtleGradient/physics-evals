# quantum/ghz-mermin — the four-photon GHZ test (Zhao et al. 2003)

**What is asked.** Four photons are prepared together; each is measured in the basis x (linear at ±45°) or y
(circular), with outcome +1 or −1. The averages of the product of the four outcomes for the settings xxxx,
xyxy and xxyy have been measured and are given (0.820, 0.807, 0.781). Two numbers are asked:

1. the average of the product for the setting **xyyx**. If each photon carries a value for x and a value for y
   that do not depend on what is measured on the others, then X₁Y₂Y₃X₄ is the product of the three given
   products, and ⟨xyyx⟩ ≥ ⟨xxxx⟩ + ⟨xyxy⟩ + ⟨xxyy⟩ − 2 = +0.41. Quantum mechanics says the four-photon state is an
   eigenstate of xyyx with the *opposite* sign: about −0.80 here.
2. the magnitude of the Mermin–Ardehali–Belinskii–Klyshko combination of sixteen settings, which is at most 2
   for local realism and 4√2 × (the coherence of the state) in quantum mechanics.

**What a theory must supply.** A rule for the joint outcome statistics of four systems prepared together. A
theory with local instructions needs only the two inequalities.

## Data

One experiment, typed from the paper with pages (`data/quantum-foundations/bell_tests.yaml`, block `zhao2003`).
Measured: xyyx visibility 0.789 ± 0.012 in the quantum pattern (product −1), and |⟨A⟩| = 4.433 ± 0.032.

## Error model (fixed before any theory was run)

Each target's printed error, in quadrature with the target times the relative uncertainty of the source's
contrast as the three inputs give it (√(0.011² + 0.011² + 0.012²) / (0.820 + 0.807 + 0.781) = 0.8 %): 0.0136 for
the correlation and 0.049 for the combination. The three inputs differ among themselves by more than their
errors (0.820 against 0.781); that scatter between settings is not added.

## What the theories score

| theory | ⟨xyyx⟩ (measured −0.789) | \|⟨A⟩\| (measured 4.433) | verdict |
|---|---|---|---|
| status-quo, quantum-theory (pilot-wave, superdeterminism borrow it) | −0.803 | 4.541 | PASS, χ²/dof 3.0 (2.0σ); the combination is 2.2σ high |
| local-hidden-variables | +0.408 (the limit) | 2 (the bound) | FAIL, 101σ |
| leggett-nonlocal-realism | out of scope (the class is defined for pairs) | | |

## Who is favoured, and known weaknesses

- Quantum mechanics, by construction of the experiment; the eval's author knew both answers (`selected_for`).
- **Fair sampling and no fast switching.** Only four-fold coincidences are counted, at low efficiency, and the
  authors say they had to assume fair sampling. The eval shows that a local theory which samples fairly fails;
  it does not close the loopholes.
- One experiment, two numbers, and the sign of the first is stated in the paper in words (the counts of the
  sixteen outcome patterns are in a figure only).
- The status quo's answer assumes the state's only coherence is the GHZ one; it then says the four correlations
  are equal in magnitude, and they are measured to be 0.78 to 0.82.
