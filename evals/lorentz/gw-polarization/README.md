# lorentz/gw-polarization

**Question.** Which polarizations do the gravitational waves of a coalescing compact binary carry?
A metric theory allows six: two tensor (transverse, helicity ±2), two vector, two scalar
(breathing and longitudinal). General relativity has the two tensor ones only. A medium whose
gravitational waves are pressure waves has scalar ones only.

**Why it is in this pack.** For a continuum theory the polarization of gravitational radiation is
decided by what kind of wave of the medium it is. Longitudinal (compressional) waves are scalar;
shear waves of a solid are transverse but of helicity 1 as displacements. Getting helicity 2 out
of a medium is a strong constraint on what the medium is.

## How a discrete question is scored

The released data (LIGO–Virgo–KAGRA, GWTC-5.0 tests of general relativity, polarization test)
are log₁₀ Bayes factors of six hypotheses against pure tensor (T), summed over events:

| hypothesis | log₁₀ B against T | −2 ln B |
|---|---|---|
| S (scalar only) | −19.50 ± 0.73 | 89.8 |
| V (vector only) | −6.39 ± 0.72 | 29.4 |
| VS (vector + scalar) | −6.03 ± 0.72 | 27.8 |
| TS | +0.01 ± 0.71 | – |
| TV | +0.91 ± 0.71 | – |
| TVS | +0.35 ± 0.71 | – |

There are no amplitudes and no per-event results: the data can tell "has tensor modes" from "has
none", and cannot tell pure tensor from a mixture that contains it.

The theory therefore gives a **one-hot answer over the three tensor-less classes**:

| output | 1 means |
|---|---|
| `no_tensor_scalar_only` | the waves are purely scalar |
| `no_tensor_vector_only` | purely vector |
| `no_tensor_vector_and_scalar` | vector and scalar, no tensor |

All three zero means tensor modes are present (alone or mixed). Each target is 0 with
σ = 1/√(−2 ln B) of that hypothesis, so a theory in a tensor-less class receives exactly
χ² = −2 ln B of its class, and a theory with tensor modes receives 0. Answers other than 0 or 1
have no meaning.

**The scoring this stands in for.** What the data support is categorical: the theory names a
hypothesis, the eval looks up its log-evidence. A `scoring.kind: categorical` in the harness
(declared label set; per label χ² = −2 ln(B_label/B_best) and bits = log₂ of the posterior odds)
would say the same thing without the one-hot detour, would let the tensor-containing mixtures be
listed with their (uninformative) Bayes factors, and would be reusable for any data that choose
among discrete hypotheses.

**Selftest.** The data carry under three bits. A random draw from the prior on [0, 1]³ is not
excluded at 5σ a third of the time, so the eval declares `selftest: {noise: expected}`: the
expected χ² of a prior draw (49 for three numbers, 6.4σ) fails, and the single draw is reported
next to it.

## Scores (2026-12-15)

| theory | verdict | closeness | chi2/dof | answered | flags |
|---|---|---|---|---|---|
| status-quo | PASS | 100.0% | 0/3 | 1/1 |  |
| asymmetric-tensor | FAIL | 36.8% | 89.8/3 | 1/1 |  |

`asymmetric-tensor`: the manuscripts describe gravitational radiation as the longitudinal
(compressional) wave of the medium (Preprint Sec. 6.5; Cheat Sheet, "P-waves"), which is class S:
χ² = 89.8 on three numbers, 9.0σ. (On one degree of freedom, which is the fair count for one
categorical answer, it is 9.5σ.) Its closeness of 37% is an artefact of the encoding: two of the
three indicators are correctly zero. `newton` and the ethers have no gravitational radiation and
do not answer.

## Known weaknesses

- **Bayes factors depend on the analysis priors** for the unmodelled amplitudes; the release gives
  no way to vary them. The numerical error of about 0.7 on each summed log₁₀ B is not propagated:
  with it the weakest class (VS) lies between 4.9σ and 5.6σ.
- **Not reviewed.** The macros of the release wrap every number in `\unreviewed{}`; the companion
  paper is not on this machine.
- **Speed and arrival times assumed.** The null-stream construction takes sky position and timing
  from the standard tensor analysis and assumes all polarizations travel at the speed of light.
  A theory whose scalar waves travel at another speed is not described by hypothesis S.
- **Mixtures are not tested.** A theory with a definite non-tensor admixture (Einstein-aether,
  scalar-tensor) answers (0, 0, 0) and passes; the pulsar-timing and binary-pulsar evals of the
  gravity pack are where such admixtures are bounded.
- **GW170814** (arXiv:1709.09660; Bayes factors above 200 and 1000 against vector and scalar for
  one event) is presumably among the summed events and is not added.
- **Source class.** One scored case; the two off-grid probes (binary neutron star, spinning
  neutron star) only check that a theory answers.
