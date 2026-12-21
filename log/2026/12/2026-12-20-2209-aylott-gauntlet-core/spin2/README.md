Source: [[log/2026/12/2026-12-20-2207-aylott-invalidator-gauntlet|Aylott invalidator gauntlet, B4]]

# B4 · Can a displacement wave give the two tensor polarizations?

**Decision.** Retire the simplest identification of gravitational strain with linear elastic strain. Its tensor signal vanishes even after removing the longitudinal wave. Keep a director-based tensor as a hypothesis with a price. The [frozen quantum row](../../../../../theories/aylott/README.md#2-postulates-6-free-parameters-0-and-fitted-numbers-per-eval) gives no bulk wave equation, binary source coupling or strain detector response. Its gravity prediction remains unspecified. The [original kill criterion](../../2026-12-20-2207-aylott-invalidator-gauntlet.md) about an unavoidable extra mode is **undecided for the row**.

## The cheaper failure

**Assumed extension.** A plane wave has displacement amplitude $u$ and wave vector $k$. A detector measures a strain proportional to the symmetric spatial gradient. Suppress the common phase and factor of $i$.

$$
E=(ku^T+uk^T)/2,\quad P=I-\hat k\hat k^T,\quad E_{\rm TT}=PEP-P\,\mathrm{tr}(PEP)/2.
$$

**Proved under that extension.** Since $Pk=0$, both terms of $PEP$ vanish. With the wave along $z$, only $xz,yz,zz$ can be nonzero. Neither $xx-yy$ nor $xy$ survives. The $zz$ response is longitudinal. A breathing response would expand both transverse directions together. Imposing $k\cdot u=0$ removes $zz$ and still produces zero tensor signal. The speed does not enter this argument.

The obstruction extends to any linear response to a single vector respecting rotations around $k$ in an isotropic background. A half turn reverses transverse displacement and leaves transverse-traceless (TT) tensors unchanged, forcing the linear map on transverse vectors to vanish. A quarter turn preserves longitudinal displacement and reverses TT tensors, excluding the remaining component.

**Rival and cost.** A headless unit director $n=(\cos\theta,\sin\theta,0)$ admits $Q=A(2nn^T-P)$ for propagation along $z$. Its two components are $A(\cos2\theta,\sin2\theta)$. This spans the TT plane if amplitude and orientation can vary independently. At fixed nonzero amplitude a small director turn gives just one tangent direction. At zero amplitude the angle is undefined. A doubled angle in C1 alone supplies neither two independent linear modes nor their speed. Charge the tensor response as an extra assumption. The next decisive test is to derive the two freely excitable TT components at speed $c$ about the proposed vacuum, identify constraints on other modes, and propagate a compact binary source to a detector. A projection imposed at the detector would itself need justification.

## Two different constraints

**Observed in the checkout.** The [polarization eval](../../../../../evals/lorentz/gw-polarization/eval.yaml) uses compact-binary evidence under common light-speed arrival assumptions. Its [builder](../../../../../evals/lorentz/gw-polarization/build.py) penalizes three tensor-free classes. [Reproduced](output.txt) χ² values are 89.823 for scalar, 29.423 for vector and 27.759 for both. Tensor alone and all tensor-containing mixtures encode as three zeroes. Thus adding a breathing component to tensor waves fails to trigger this eval. The [archived evidence](../../../../../data/lvk-gwtc5-tgr-pol/PROVENANCE.md) contains no mode amplitudes and flags unreviewed totals. Assigning the elastic example to a scored class would require a model of excitation, propagation and detector response.

**Theorem boundary.** [Weinberg and Witten, Theorem 2, pp. 60–61](https://hep.physics.uoc.gr/Erasmus-IP-2013/files/lectures/chiral-symmetry/Weinberg-Witten.pdf#page=2) ([publisher](https://doi.org/10.1016/0370-2693(80)90212-9)) exclude massless particles with helicity magnitude above one under a conserved Lorentz-covariant stress tensor whose integrated time row gives total four-momentum. Their proof uses physical one-particle states and the forward limit of matrix elements. It covers composite particles too. They explain how GR lacks the required covariant total tensor.

**Which premise drops?** None is demonstrably dropped by C1, C2, C4 or C5. Those clauses specify endpoint statistics and say nothing about a massless graviton or that stress tensor. Giving up Bell measurement independence does no work here. A proposed quantum extension retaining all theorem premises loses the massless spin-two particle. A preferred-frame proposal must exhibit the broken symmetry and quantify observable anisotropy or its suppression. A gauge proposal must explain why the total tensor fails the theorem's hypotheses. A classical waveform alone settles neither question.

## Reproduction

Branch `aylott/r02/spin2`, parent `932f4ffe`. [Check](check.py) uses 12 linear projections, a nonzero director control and the actual eval builder after verifying three data hashes. No fits, tuning, new row, harness run or official score. The unchanged row's vector applies to the baseline only. From the repository root run

```sh
.venv/bin/python -IB log/2026/12/2026-12-20-2209-aylott-gauntlet-core/spin2/check.py
```
