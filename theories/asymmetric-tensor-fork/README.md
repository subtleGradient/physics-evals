# asymmetric-tensor-fork

**This is Claude's fork of Binyamin's Asymmetric Metric-Tensor model. It is not the author's model and
is not endorsed by him.** The author's own statements, implemented as written and without repair, are in
[`../asymmetric-tensor/`](../asymmetric-tensor/) (frozen), with permalinks to his manuscripts at commit
[`1e07bee`](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010).
The fork asks one question: how far does the model get on this repository's evals if its failing
formulas are repaired with the smallest changes that leave it recognisably the same theory?

Departures from the manuscripts, in one list (details and costs in the table below):

- **F1** A smooth yield law in galaxies replaces the abrupt switch from Newtonian to flat. Same a0, same two limits.
- **F2** The symmetric part of the metric obeys Einstein's equations, of which the author's printed static line
  element is already the solution. Gravitational radiation is then two transverse modes; the compressional
  mode of the medium is a constraint and does not radiate. The manuscripts say the opposite about radiation.
- **F3** Light is refracted by the one scalar admittance only. The second, "cylindrical" index around galaxies is dropped.
- **F4** The atom is quantized by Sommerfeld's rule for every level, of which the author's printed ground-state
  binding energy is the first case; the reduced mass he uses for helium is used for every atom.
- **F5** The electron anomaly α/2π is kept and given an uncertainty of the size of the next order.
- **Dropped**: α_s = m_e c²/E as the strong coupling; the scalar mass v/2 drawn from λ_EW = 1/8.

## The baby and the bathwater

What I judge to be the core of the model, which the fork keeps (permalink bases: P = [Preprint](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex),
C = [Cheat Sheet](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex), CLE = [CLE Preprint](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex)):

| | kept postulate | where the author states it |
|---|---|---|
| K1 | Space is a continuum whose state is one non-symmetric tensor: the symmetric part is gravity, the antisymmetric part electromagnetism, and both obey one wave operator with one speed c. | [P#L839-L844](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844) |
| K2 | Around a body the medium has a scalar admittance α_s² = 1 − 2GM/(rc²). Clocks run at dτ = α_s dt, the line element is ds² = −α_s²c²dt² + dr²/α_s² + r²dΩ², bodies follow its geodesics and light is refracted by it (index 1/α_s²). | [P#L750-L754](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L750-L754), [C#L761](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L761), [C#L4092-L4100](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4092-L4100), [P#L584](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L584), [P#L978](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L978) |
| K3 | Motion through the medium multiplies clock rates by α_s = √(1 − v²/c²) and is not detectable by interferometry; bodies of every composition fall alike. | [P#L1429-L1438](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1429-L1438), [P#L2240](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2240), [C#L2662](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2662) |
| K4 | There is one acceleration scale, tied to the Hubble radius: a0 = c²/(2π R_h0). Far above it motion is Newtonian, far below it v⁴ = a0 G M. Nothing is fitted per galaxy and there is no dark matter. | [P#L1670-L1716](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1670-L1716) |
| K5 | The cosmological redshift comes from the exponential potential v0(r) = c(1 − e^(−r/K)) with K = R_h0, and distances from the optical path in the index it produces. One fitted number, K. | [CLE#L242-L272](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L242-L272), [CLE#L377](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L377), [CLE#L474](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L474) |
| K6 | The atom: circulation m v r = nħ in the force α ħ c/r², with the relativistic binding energy m_e c²(1 − √(1 − (Zα)²)) of the ground level; α and m_e are inputs. | [C#L4026-L4031](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4026-L4031) |

What I judge to be detachable, because each is a single formula or a single sentence that the rest of the
model does not lean on: the abrupt matching at r_t (the author himself calls it a constitutive model whose
derivation is open, [P#L1717](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1717)); the identification of gravitational radiation with the
compressional wave ([P#L825-L830](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L825-L830)); the cylindrical index and its terminal ring
([P#L1736-L1755](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1736-L1755)); the shell formula without reduced mass; α_s = m_e c²/E
([C#L1863-L1867](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1863-L1867)); λ_EW = 1/8 ([C#L3817-L3821](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3817-L3821)).

What the fork does **not** do: it adds no fitted number (the only one is still the author's K = R_h0), it
does not touch the nuclear sector (out of scope, as in the extraction), and it does not derive F1 or F2 from
a Lagrangian of the medium. F2 in particular is a postulate that imports general relativity for everything
that moves; the cells it fills are borrowed from `status-quo` and are drawn as such.

(The table of repairs, with before and after numbers, is added commit by commit below.)
