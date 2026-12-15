# gravity/black-hole-shadows

**Question.** The mass-to-distance ratio of a compact dark object is measured from orbits far from it.
What is the angular diameter of the dark disc it casts on light coming from behind?

    input:  theta_g_uas = GM/(c²D)          output:  shadow_diameter_uas = 2 b_c / D

where b_c is the impact parameter below which light from infinity is captured.

**Why it is here.** It is the only test in the pack where the field is not weak. Every solar-system test
sees the first two terms of an expansion in GM/(rc²); the shadow sees the whole function down to the
circular light orbit. Two metrics with identical perihelion advance can differ here (the exponential
metric is 4.6% larger than Schwarzschild), and the isotropic matrix of the Asymmetric Tensor Preprint
(the variant `asymmetric-tensor-isotropic`), which already fails Mercury, is 54% larger.

## Data

| case | far-field input θg (μas) | measured shadow (μas) | error budget (μas): image, input, rotation | static Schwarzschild |
|---|---|---|---|---|
| `sgr-a-star` | 5.125 (orbit of S0-2, VLTI) | 48.9 ± 5.6 | 5.15, 1.0, 1.8 | 53.3 |
| `m87-star` | 2.84 (midpoint of stars 3.62 and gas 2.05) | 39.5 ± 13.0 | 4.2, 12.2, 1.5 | 29.5 |

**Sgr A\*** (arXiv:2311.09484). The shadow diameter is the collaboration's Table 1, eht-imaging with the
calibration from magnetohydrodynamic simulations. The input is clean: one star's orbit, at more than a
thousand gravitational radii. Two groups differ by 4% on it; half of that is in the error.

**M87\*** (arXiv:1906.11243). Two complications, both spelled out in [eval.yaml](eval.yaml):

- the paper publishes θg(EHT) = 3.8 ± 0.4 μas, a ring diameter divided by a simulation-calibrated factor,
  not a shadow diameter; the eval multiplies by 6√3, the collaboration's own convention, to get the
  shadow the simulations associate with the ring;
- the far-field mass is disputed by a factor 1.8 between stellar and gas dynamics. The collaboration
  compares with the stellar value. Choosing the mass by whether the image then fits would be circular,
  so the eval gives the midpoint with an error that spans both. As a result **M87\* decides nothing
  here**: general relativity is −0.8σ and the isotropic Asymmetric Tensor matrix +0.5σ. (Stars alone:
  −0.3σ and +2.7σ. Gas alone: −2.4σ and −0.9σ.)

**What a telescope that "sees a shadow" actually measures** is listed under `theory_laden`: visibilities,
images fitted to them, and a ring-to-shadow calibration from simulated plasma in the Kerr metric. For
Sgr A* the same paper repeats the calibration with analytic plasma models in non-Kerr metrics and finds
49.9 instead of 48.9 μas.

**Rotation.** Theories answer for a hole that does not rotate. In the Kerr family rotation shrinks the
shadow by up to 7.5%; half of that range is added to the error of both cases.

## Scores (2026-12-15)

| theory | Sgr A* (μas) | M87* (μas) | verdict |
|---|---|---|---|
| newton | — | — | ABSTAIN: a point mass captures no corpuscle; a dark star's disc is the size of the star, which the theory does not fix |
| nordstrom | — | — | ABSTAIN: no circular light orbit and no horizon in a conformally flat metric |
| asymmetric-tensor-isotropic | 82.0 (+6.0σ) | 45.4 (+0.5σ) | **FAIL**, 5.6σ, implied: b_c = 8 GM/c² for the Cartesian matrix of the Preprint |
| asymmetric-tensor | 53.26 (+0.8σ) | 29.46 (−0.8σ) | PASS, implied: the printed line element is Schwarzschild |
| status-quo | 53.26 (+0.8σ) | 29.46 (−0.8σ) | PASS (χ²/dof 0.60) |

Neither Asymmetric Tensor number was printed by the author: the manuscripts give the coordinate radius
r_c = 2GM/c² of the horizon and no shadow size. Both are the critical impact parameters of the printed
metrics, worked out here.

### How firm is the verdict on the isotropic matrix

It concerns the variant, not the main extraction. It rests on Sgr A* alone, and 5.6σ is close enough to the harness's FAIL threshold of 5σ that the
choices made here matter. They were fixed before the theories were run, except the first, which was
changed from logarithmic to linear after the first run showed the two disagree; the published interval
(+5.2 −5.1) is symmetric in the diameter, which is the reason for linear.

| choice | Sgr A* pull of the isotropic matrix |
|---|---|
| as scored (image error of one algorithm and calibration, plus input and rotation errors, linear) | +6.0σ |
| image error alone, as in the collaboration's δ = −0.08 ± 0.09 | +6.4σ |
| Keck value of θg (4.92) instead of VLTI | +5.4σ |
| envelope of all nine algorithm/calibration combinations, 41.7–55.6 μas | +4.6σ |
| comparison in log₁₀ of the diameter | +4.5σ |

So: excluded at between 4.5σ and 6.4σ depending on defensible choices. The same matrix fails Mercury's
perihelion by 14″ per century, which does not depend on any of this.

## Known weaknesses

- Two objects, one of which carries no weight because its mass is disputed.
- The calibration from ring to shadow comes from simulations in (mostly) the Kerr metric. The
  collaboration's non-Kerr check moves the answer by 2%; a metric with a very different photon sphere
  might move it more, and only image simulations in that metric could tell.
- The rotation allowance is the Kerr family's, applied to every theory.
- The eval assumes the theory has no length scale near the hole other than GM/c².
