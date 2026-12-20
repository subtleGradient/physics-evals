# cosmology/cmb-acoustic-peak-heights

**What is asked.** Given the baryon density, how high are the second and third acoustic peaks of the CMB temperature
spectrum relative to the first: H2 = D(ℓ₂)/D(ℓ₁), H3 = D(ℓ₃)/D(ℓ₁)?

**Data.** The Planck 2018 binned TT spectrum (Planck Legacy Archive, R3.01; vendored unmodified in
[data/planck-2018-tt-binned](../../../data/planck-2018-tt-binned/PROVENANCE.md)). Peak heights are measured in
`build.py` by a parabola through the six bins within 90 of each peak: ℓ = 220.5, 536.5, 810.7; D = 5698, 2566,
2510 µK². **H2 = 0.4503 ± 0.0060, H3 = 0.4405 ± 0.0049** (statistical by Monte Carlo, plus half the spread over four
fitting windows), correlation 0.6.

**Why it is here (invalidation).** The third peak as high as the second is the signature of matter that does not
oscillate with the photons: in a universe of baryons alone the potential wells decay through recombination and
the higher peaks are strongly damped relative to the first. Every row that claims the cosmology pack and has no dark
matter (static, coasting, tired-light, timescape, varying-constant and medium models, and the
asymmetric-tensor and fluid rows) owes a number here; until it gives one, the cell is an owned gap. The positions
of the peaks are asked already (cosmology/planck2018-acoustic-scale); their heights were not.

| row | H2 | H3 | verdict (2026-12-20, no probes) |
|---|---|---|---|
| lambda-cdm (fits of Hu et al. 2001 / Page et al. 2003 to CMBFAST, own ω_m = 0.1398, n_s = 0.965) | 0.455 | 0.447 | PASS, 0.8σ (flag approximate; stated 0.5σ) |

**Weaknesses.**
- The peak estimator is ours; the third peak is not a parabola over 180 in ℓ (χ² 10.6 for 6 bins). Half the spread
  over windows is added as a systematic.
- The baryon density is Planck's ΛCDM fit to the same spectrum; deuterium gives 2–3 % less.
- ΛCDM's answer comes from fitting formulas (2 % and 1 %), not a Boltzmann code; its n_s was fitted to Planck.
- The spectrum's foreground model and nuisance parameters were fitted within ΛCDM.
