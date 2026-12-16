# asymmetric-tensor-fork

**This is Claude's fork of Binyamin's Asymmetric Metric-Tensor model. It is not the author's model and
is not endorsed by him.** The author's own statements, implemented as written and without repair, are in
[`../asymmetric-tensor/`](../asymmetric-tensor/) (frozen), with permalinks to his manuscripts at commit
[`1e07bee`](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010).
The fork asks one question: how far does the model get on this repository's evals if its failing
formulas are repaired with the smallest changes that leave it recognisably the same theory?

**Session 3 (2026-12-15).** Before the fork was run on any of the new packs (quantum, electromagnetism, mechanics,
thermal, devices) its predictions were written down and committed: [LEDGER.md](LEDGER.md). What it would take to
answer more, honestly, is in [ROADMAP.md](ROADMAP.md). The protocol that was followed, the reviewer's findings and
what was withdrawn are in [STRESS_TEST.md](STRESS_TEST.md). The results of that session are in the section
["Session 3"](#session-3-the-new-packs-predictions-first) below; the rest of this page is the session-2 text with
the corrections marked.

Departures from the manuscripts, in one list (details and costs in the table below):

- **F1** A smooth yield law in galaxies replaces the abrupt switch from Newtonian to flat. Same a0, same two limits.
- **F2** A new postulate, which is general relativity's and not the fork's: the symmetric part of the metric obeys
  Einstein's equations, of which the author's printed static line element is already the solution. Gravitational radiation is then two transverse modes; the compressional
  mode of the medium is a constraint and does not radiate. The manuscripts say the opposite about radiation.
  In session 3 the postulate is restated as four properties of the medium from which Lovelock's theorem gives
  Einstein's equations (see ["F2 as four properties"](#f2-as-four-properties-of-the-medium)); the result is still general relativity's.
- **F3** Light is refracted by the one scalar admittance only. The second, "cylindrical" index around galaxies is dropped.
- **F4** The reduced-mass factor that the author applies to helium is applied to every atom. Nothing else in the atom is changed.
- **F5** The electron anomaly α/2π is kept and given an uncertainty of the size of the next order. It still fails.
- **F6** For BAO the transverse distance is r_true, the one the manuscript's own D_V implies, not the listed r_opt.
  After this change the three BAO distances are the same functions as those of `rh-ct` and `tired-light`, and the
  fork's BAO cells equal theirs.
- ~~**An inference that fails**: the static law implies a background temperature T(z) = T0. The manuscripts do not
  say so; the fork does, and takes the failure (53σ), as `tired-light` does.~~ *Recorded in session 2 on a
  misreading.* The author's universe is not static: he adopts a coasting expansion, R_h = c·t, and maps it onto a
  static index ([CLE#L113-L133](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L113-L133)). **Changed in session 3 after seeing data**, on the reviewer's
  ruling: the cell now answers T0(1 + z), which is Tolman's and the status quo's result adopted by postulate, a twin
  of `rh-ct`'s cell, flagged `changed-after-data` and never counted as a pass of the fork's own.
- **Added by postulate in session 3, and not the fork's**: the Planck–Einstein relation (Q0), the relativity
  principle for every law of the medium (R), and with them the Maxwell–Lorentz theory (chain E). Every cell that
  goes through them is marked `same_physics_as`. The author's electron (K7: core radius ħ/mc, spin ħ/2, moment
  μ_B(1 + α/2π)) is named as a kept postulate; F5 was already using it.
- **The fork's own inferences in the new packs, all of which fail**: a local deterministic medium obeys Bell's
  inequality; K6 has no state without orbital circulation, so Stern–Gerlach shows three beams and the gyromagnetic
  factor is 4/3. The manuscripts print none of these; a FAIL there is a failure of the fork's reading (cells
  flagged `implied`), which is also how T(z) = T0 came to be wrong.
- **Kept, and failing off the board**: a0(z) = a0/(1+z). The registered test PR-002 (KMOS3D Tully–Fisher evolution,
  registered by the lead, not by the author) fails for the original and the fork inherits it.
- **Dropped**: α_s = m_e c²/E as the strong coupling; the scalar mass v/2 drawn from λ_EW = 1/8.
- **Withdrawn after the independent review** (in the history, not in the code): a level formula with Dirac's
  assignment k = j + ½ (those answers were `dirac`'s, not the fork's); a postulate that gave T(z) = T0(1 + z) from
  Tolman's relation (it needs a potential centred on us alone); a borrowed lensing routine (rewritten here).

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

Three more statements were already in use, or were needed for the new packs, and are named since session 3
(the full table with sources is in [LEDGER.md](LEDGER.md)): **K7**, the author's electron (core circulating at c on
r_c = ħ/mc, spin ħ/2, moment μ_B(1 + α/2π); stated by the author, the ½ and the α/2π asserted); **Q0**, the
Planck–Einstein relation (postulated; Planck's, Einstein's, Bohr's); **R**, the relativity principle for every law
of the medium (postulated; Lorentz's, Poincaré's, Einstein's; the manuscripts assert it for interferometry only).
K5 is a coasting expansion in the author's text, not a static law.

What I judge to be detachable, because each is a single formula or a single sentence that the rest of the
model does not lean on: the abrupt matching at r_t (the author himself calls it a constitutive model whose
derivation is open, [P#L1717](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1717)); the identification of gravitational radiation with the
compressional wave ([P#L825-L830](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L825-L830)); the cylindrical index and its terminal ring
([P#L1736-L1755](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1736-L1755)); the one-electron formulas without reduced mass; the listed D_M = r_opt; α_s = m_e c²/E
([C#L1863-L1867](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1863-L1867)); λ_EW = 1/8 ([C#L3817-L3821](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3817-L3821)).

What the fork does **not** do: it adds no fitted number (the only fitted number is still the author's K = R_h0;
the form of F1 is declared as a fitted choice made by its authors on SPARC, and charged), it
does not touch the nuclear sector (out of scope, as in the extraction), and it does not derive F1 or F2 from
a Lagrangian of the medium. F2 in particular is a postulate that imports general relativity for everything
that moves; the cells it fills are borrowed from `status-quo` and are drawn as such.

## The repairs, one by one

Before is [`asymmetric-tensor`](../asymmetric-tensor/) on the final run of the board; after is this fork
(last run with probes; the eval-by-eval table is below). Closeness is the share of the measured digits
reproduced; the word is the strict verdict; "m" marks a marginal verdict, and a marginal PASS is not counted as
a pass.

| | what | kept / changed / dropped | why | what it costs | before → after |
|---|---|---|---|---|---|
| F1 | galactic law | **changed**: g = g_N/(1 − e^(−√(g_N/a0))) at every point, in place of "Newtonian inside r_t = √(GM/a0), flat outside". a0 = c²/(2π R_h0) and both limits **kept**. | The abrupt switch fails on SPARC in every reading that keeps it (median galaxy χ²/n 7.5 as implemented). The author calls the matching a constitutive model whose derivation is open ([P#L1717](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1717)). | No new number, but the form is not mine and not derived: it is the function McGaugh, Lelli & Schombert (2016) fitted to SPARC. It is declared as a fitted choice, so the three SPARC cells are **in-sample**, and charged 10 bits; the asserted 1/(2π) is charged 3 bits. On the dev split three smooth candidates agree to 0.02 in the median ([derivations/compare_yield_laws.out](derivations/compare_yield_laws.out)). **After F1 the galaxy cells are `mond`'s**, with a0 = 1.1036 × 10⁻¹⁰ m/s² computed from K in place of mond's fitted 1.1 × 10⁻¹⁰ (pooled χ² on the rotation curves 11977.5 against mond's 11977.2); the board draws them "= mond". The model's own content in galaxies is the relation a0 = cH0/2π. | rotation curves FAIL 86% → PASS 94% (marginal, in-sample); RAR FAIL 84% → PASS 100% (in-sample); outer-from-inner FAIL 66% → TENSION 75% |
| F2 | field equations and waves | **changed** (new postulate, and it is general relativity's): the symmetric part obeys Einstein's equations; two transverse radiating modes; the compression is a constraint. The manuscripts' statement that gravitational radiation is longitudinal ([P#L825-L830](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L825-L830)) is **dropped**. The static line element and the wave speed c are **kept**. | A compressional wave is a scalar wave; the null-stream test excludes it at 9σ. The printed static line element is already the Schwarzschild solution, so this is the smallest dynamics that agrees with what the author printed for one body. | One postulate, plus the sub-postulate that the continuum's rest frame u_μ does not enter. Neither is derived from the medium. Everything F2 implies is Einstein's result: the polarization answer equals the status quo's, and the rest is **borrowed** from `status-quo` and drawn as its answer. | GW polarization FAIL 37% → PASS 100% (= status quo); seven cells from no answer to borrowed PASS; gyroscope PARTIAL → PASS (frame dragging borrowed) |
| F3 | light near galaxies | **changed**: one index, 1/α_s², for the mass that F1 says attracts. The second, cylindrical index and its terminal ring at R_max = v_rot/H0 are **dropped**. | With two indices light and bodies see different fields, and the stacked weak-lensing relation comes out in tension. One admittance for clocks, bodies and light is postulate K2. That light follows the same potential as bodies is also what MOND's relativistic extensions assume. | Nothing new; it inherits F1's charge. | lensing RAR TENSION 79% m → PASS 90% |
| F4 | atom | **changed**: the author's reduced-mass factor (printed for helium) multiplies every binding energy. Both printed one-electron formulas are **kept**; the helium closure is **kept** and also evaluated at other Z. | The printed one-electron numbers are infinite-nuclear-mass values. | Nothing. Every atomic cell still FAILS the strict verdict: these are Bohr's levels. | hydrogen levels FAIL 31% → FAIL 47%; one-electron ions FAIL 41% → FAIL 50%; two-electron ions no answer → FAIL 48% |
| F5 | electron anomaly | **kept**, α/2π (Schwinger's first-order term, asserted in the manuscripts), now with a stated uncertainty (α/π)². | It is a first-order statement; saying so is more honest than silence about the other digits. | None. It is **not a pass**: the strict verdict is FAIL at 2.6 × 10⁶ σ, and the stated uncertainty covers the miss only by declining to predict 72% of the measured bits. | FAIL 33% → FAIL 33% |
| F6 | BAO distances | **changed**: D_M = r_true, the transverse distance that the manuscript's own D_V implies, in place of the listed D_M = r_opt. d_L = (1+z) r_opt, D_H = K/(1+z), H = (c/K)(1+z) and the fitted K are **kept**. | The listed D_M, D_H and D_V are not mutually consistent; rays are radial and straight in an index centred on the observer. | 2 bits charged: the BAO distances are now the same functions as `rh-ct`'s and `tired-light`'s, the cells equal theirs, and I knew their score. The same argument applied to supernovae would give d_L = (1+z) K ln(1+z), which fits worse; I did not apply it, so BAO and supernovae are still not one geometry. | DESI DR2 FAIL 65% (25σ) → FAIL 91% (11.5σ); SDSS FAIL 79% → TENSION 91% |
| — | epoch dependence of a0 | **kept**: a0(z) = a0/(1+z) ([P#L1670-L1677](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1670-L1677)), used for the Tully–Fisher relation and for lensing at the lens redshift. | It is the author's printed formula (three places in Sec. 11.6) and it is the fork's only distinctive prediction: with a constant a0 the galaxy sector is MOND's with a computed a0 and nothing else. I did not know of the record in [evals/galaxies/prereg](../../evals/galaxies/prereg/README.md) when I made the fork, and the final run was committed with the factor in. | **The fork inherits a decisive failure.** PR-002 in that record: the Tully–Fisher zero point at fixed speed should rise by +0.28 dex at z = 0.9 and +0.52 dex at z = 2.3; KMOS3D (Übler et al. 2017) measures −0.44 and −0.27, the opposite sign, 0.6 to 0.8 dex away, four times the registered tolerance. The prediction was extracted and registered by the lead (Claude, auditing for the repository owner), not by the model's author, who has not confirmed it. The same factor costs 4.5% in speed at the lenses' redshift of 0.2. By the fork's own rule (repair or drop what fails by many σ) the factor belongs with the dropped claims; a next version should drop it and say that the choice was made after seeing these data. | not an eval on the board; FAIL as registered, for the original and for the fork alike |
| — | background temperature (session 2; ~~struck~~: recorded on a misreading, corrected in session 3 after seeing data, see the list above and LEDGER.md) | ~~**inference, stated as one**: a static homogeneous medium has T(z) = T0.~~ | The manuscripts are silent. A static law that is kept should own its best-known consequence. | A failure. | no answer → FAIL 46% (53σ), the same as `tired-light` |
| — | strong coupling | **dropped**: α_s = m_e c²/E ([C#L1863-L1867](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1863-L1867)). | Falls as 1/E where the data fall as 1/ln E; closeness −21%. The model has no colour charge and no scale near 0.2 GeV to repair it with. | The cell goes out of scope. | FAIL −21% → no answer |
| — | Higgs mass | **dropped**: v/2 from the asserted λ_EW = 1/8 ([C#L3817-L3821](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3817-L3821)). | 1.7% low, 18σ; the value 1/8 is asserted and nothing in the fork would correct it. | The cell goes out of scope (the original had 61% closeness there; the fork gives that up). | FAIL 61% → no answer |

Every claim of the manuscripts that the fork drops: gravitational radiation as the longitudinal wave; the
abrupt transition radius r_t; the cylindrical refractive index and the terminal shear ring at R_max; the
one-electron energies without reduced mass; D_M = r_opt for BAO; α_s = m_e c²/E as the strong coupling;
λ_EW = 1/8 and the scalar mass it implies. The nuclear tables of the author's numerical runs are not used, as
in the extraction (they are [`asymmetric-tensor-tables`](../asymmetric-tensor-tables/)).

## Eval by eval

| eval | original | fork | how | flags on the fork's cell | note |
|---|---|---|---|---|---|
| atomic/fine-structure-constant | — | — | out of scope |  | α is an input of the model |
| atomic/helium-ionization | FAIL 42% (2e5σ) | FAIL 42% (2e5σ) | kept |  | printed closure, Z = 2 |
| atomic/heliumlike-ionization (not counted) | — | FAIL 48% (3e4σ) | extended |  | the printed closure at the Z it is written with |
| atomic/heliumlike-term-values | — | — | out of scope |  | no statement on excited two-electron levels |
| atomic/hydrogen-fine-structure (not counted) | — | — | out of scope |  | no statement on intervals within a shell (a Dirac-by-assignment answer was withdrawn after review) |
| atomic/hydrogen-lamb-shift (not counted) | — | — | out of scope |  | no statement on intervals within a shell |
| atomic/hydrogen-levels | FAIL 31% (4e10σ) | FAIL 47% (8e8σ) | changed F4 |  | printed shell formula × the author's reduced-mass factor |
| atomic/hydrogenlike-ionization (not counted) | FAIL 41% (6e8σ) | FAIL 50% (3e6σ) | changed F4 |  | printed ground-level formula × the reduced-mass factor |
| atomic/proton-electron-mass-ratio | — | — | out of scope |  | no statement |
| cosmology/cmb-temperature | — | ~~FAIL 46% (53.4σ)~~ session 2, on a misreading; session 3: PASS, **changed after seeing data**, = status quo and rh-ct | postulated (Tolman's result) | changed-after-data, implied | ~~static homogeneous medium ⇒ T(z) = T0; same answer as tired-light~~ the author's universe is a coasting expansion; T0(1+z) is the status quo's result and not counted as the fork's |
| cosmology/cosmic-chronometers | PASS 86% | PASS 86% | kept |  | H = (c/K)(1+z) |
| cosmology/des-dovekie (not counted) | PASS 97% m | PASS 97% m | kept |  | d_L = (1+z) r_opt |
| cosmology/des-dovekie-nodes | TENSION 95% m (3.4σ) | TENSION 95% m (3.4σ) | kept |  | d_L = (1+z) r_opt |
| cosmology/des-sn5yr (not counted) | PASS 97% m | PASS 97% m | kept |  | d_L = (1+z) r_opt |
| cosmology/des-sn5yr-nodes (not counted) | TENSION 95% (3.8σ) | TENSION 95% (3.8σ) | kept |  | d_L = (1+z) r_opt |
| cosmology/desi-dr1-bao (not counted) | FAIL 72% (14.2σ) | FAIL 90% (6.9σ) | changed F6 |  | D_M = r_true; now the same functions as rh-ct and tired-light |
| cosmology/desi-dr2-bao | FAIL 65% (25.4σ) | FAIL 91% (11.5σ) | changed F6 |  | D_M = r_true; now the same functions as rh-ct and tired-light |
| cosmology/desi-dr2-bao-absolute (not counted) | — | — | out of scope |  | the law has no sound horizon |
| cosmology/pantheonplus (not counted) | PASS 97% m | PASS 97% m | kept | in-sample | d_L = (1+z) r_opt; in-sample |
| cosmology/pantheonplus-nodes | FAIL 92% m (5.3σ) | FAIL 92% m (5.3σ) | kept | in-sample | d_L = (1+z) r_opt; in-sample |
| cosmology/planck2018-acoustic-scale | — | — | out of scope |  | the law has no sound horizon |
| cosmology/planck2018-primordial | — | — | out of scope |  | no statement |
| cosmology/sdss-eboss-bao (not counted) | FAIL 79% (10.6σ) | TENSION 91% m (3.5σ) | changed F6 |  | D_M = r_true; now the same functions as rh-ct and tired-light |
| cosmology/shoes-distance-ladder | PASS 96% | PASS 96% | kept | in-sample | K fitted by the author to these data; in-sample |
| cosmology/union3-nodes (not counted) | TENSION 97% m (3.5σ) | TENSION 97% m (3.5σ) | kept |  | d_L = (1+z) r_opt |
| dynamics/binary-pulsar-orbital-decay | — | PASS 99% | borrowed (F2) | borrows:status-quo | status-quo: quadrupole formula |
| dynamics/double-pulsar-post-keplerian | — | PASS 100% | borrowed (F2) | borrows:status-quo | status-quo |
| dynamics/g-dot | — | PASS 100% | borrowed (F2) | borrows:status-quo | status-quo |
| dynamics/gw170817-shapiro-delay (not counted) | — | PASS 99% | borrowed (F2) | borrows:status-quo | status-quo |
| dynamics/gw170817-speed | PASS 100% | PASS 100% | kept |  | one wave operator, speed c |
| dynamics/llr-nordtvedt | — | PASS 100% | borrowed (F2) | borrows:status-quo | status-quo |
| dynamics/preferred-frame-gravity | — | PASS 100% | borrowed (F2) | borrows:status-quo | status-quo; needs the extra postulate that u_μ does not enter |
| dynamics/solar-system-extra-acceleration | PASS 100% | PASS 100% | changed F1 |  | exponentially small excess instead of an abrupt zero |
| galaxies/kids-lensing-rar | TENSION 79% m (3.4σ) | PASS 90% m | changed F1, F3 |  | own projection of the apparent mass |
| galaxies/lensing-btfr (not counted) | FAIL 78% (4.0σ) | FAIL 78% m (4.0σ) | kept |  | v⁴ = a0(z) G M as printed, a0/(1+z) at the lens redshift 0.2; same answer as the original; mond 1.75 PASS; with the systematic as one common offset the fork reads 1.98 PASS |
| galaxies/lensing-circular-velocity (not counted) | FAIL 78% (4.4σ) | FAIL 78% (4.4σ) | kept |  | same formula, same answer as the original; mond 2.40 TENSION; with one common offset the fork reads 2.34 TENSION |
| galaxies/lensing-rar-deprojected (not counted) | (new eval) | PASS 100% | changed F1 |  | shape of the law out to 1 Mpc with a profiled common mode: χ²/dof 0.57 (mond 0.57) |
| galaxies/slacs-light-vs-matter | PASS 100% | PASS 100% | kept |  | isotropic index |
| galaxies/sparc-btfr (not counted) | PASS 90% m | PASS 90% m | kept |  | v⁴ = a0 G M as printed (not counted) |
| galaxies/sparc-outer-from-inner (not counted) | FAIL 66% (2e2σ) | TENSION 75% (97.4σ) | changed F1 | in-sample | nothing fitted per galaxy; in-sample for the form of the law |
| galaxies/sparc-rar-binned (not counted) | FAIL 84% (10.2σ) | PASS 100% | changed F1 | in-sample | in-sample: the form of the law was fitted to this relation by its authors |
| galaxies/sparc-rotation-curves | FAIL 86% (2e2σ) | PASS 94% m | changed F1 | in-sample | in-sample for the form of the law |
| gravity/black-hole-shadows | PASS 100% | PASS 100% | kept | implied | areal line element |
| gravity/cassini-shapiro-delay | PASS 100% | PASS 100% | kept | implied | areal line element |
| gravity/gravitational-redshift | PASS 100% | PASS 100% | kept |  | dτ = α_s dt |
| gravity/gyroscope-precession | PARTIAL 85% | PASS 100% | kept + borrowed (F2) | implied, borrows:status-quo | geodetic own; frame-dragging rate from status-quo |
| gravity/mercury-perihelion | PASS 100% | PASS 100% | kept | implied | areal line element |
| gravity/solar-light-deflection | PASS 100% | PASS 100% | kept |  | refraction in 1/α_s² |
| lorentz/electron-isotropy | — | PASS 100% | borrowed (postulate, with F2) | borrows:status-quo | matter has the medium's one wave speed; status-quo's calculation |
| lorentz/free-fall-universality | PASS 100% | PASS 100% | kept | asserted-null |  |
| lorentz/gw-polarization | FAIL 37% (9.0σ) | PASS 100% | changed F2 |  | two transverse modes; equals the status quo |
| lorentz/light-speed-isotropy | PASS 100% | PASS 100% | kept | asserted-null |  |
| lorentz/time-dilation-ives-stilwell | PASS 100% | PASS 100% | kept |  |  |
| lorentz/vacuum-dispersion-grb | PASS 100% | PASS 100% | kept |  |  |
| matter/glass-maxwell-loss-peak (not counted) | (new eval) | — | out of scope |  |  |
| matter/water-clausius-clapeyron (not counted) | (new eval) | — | out of scope |  |  |
| matter/water-sound-speed (not counted) | (new eval) | — | out of scope |  |  |
| nuclear/ame2020-binding-energies | — | — | out of scope |  | no formula in Z and N |
| nuclear/charge-radii | — | — | out of scope |  |  |
| nuclear/excitation-energies | — | — | out of scope |  |  |
| nuclear/light-nuclei-binding | — | — | out of scope |  |  |
| nuclear/mirror-energy-differences (not counted) | — | — | out of scope |  |  |
| nuclear/np-total-cross-section | — | — | out of scope |  |  |
| nuclear/separation-energies (not counted) | — | — | out of scope |  |  |
| nuclear/shell-gaps (not counted) | — | — | out of scope |  |  |
| particle/alpha-s-running | FAIL -21% (1e3σ) | — | DROPPED |  | α_s = m_e c²/E |
| particle/electron-anomaly | FAIL 33% (3e6σ) | FAIL 33% (3e6σ) | kept, F5 |  | α/2π ± (α/π)²; strict FAIL |
| particle/hadron-mass-relations | — | — | out of scope |  |  |
| particle/higgs-mass | FAIL 61% (18.3σ) | — | DROPPED |  | v/2 from λ_EW = 1/8 |
| particle/leptonic-decay-rates | — | — | out of scope |  |  |
| particle/r-ratio-continuum | — | — | out of scope |  |  |
| particle/total-cross-section-pp | — | — | out of scope |  |  |
| particle/w-mass | — | — | out of scope |  |  |

## What is the fork's own, and what is borrowed

- **Kept from the author, unchanged**: the six static-gravity tests (geodetic part of the gyroscope included), the
  four null tests, the speed of gravitational waves, supernovae, chronometers and the distance ladder (K was fitted
  by the author to the same supernovae: those cells are in-sample), the strong-lensing ratio, the Tully–Fisher
  relation, helium.
- **The fork's departures**: the galaxies pack (F1, F3; the form of F1 is McGaugh, Lelli and Schombert's and the
  SPARC cells are in-sample for it), the solar-system excess (F1), hydrogen and the one- and two-electron ions
  (F4), BAO (F6; equal to `rh-ct` and `tired-light`). The background temperature was an inference that failed in
  session 2 and is, since session 3, the status quo's result (changed after seeing data).
- **General relativity's, adopted by postulate F2**: the polarization of gravitational waves (own two lines, the
  answer is the status quo's) and, **borrowed from `status-quo`** and flagged on the board: the orbital decay of
  binary pulsars, the post-Keplerian parameters, the Nordtvedt effect, the constancy of G, the preferred-frame
  coefficients, the delay of gravitational waves in a potential, the frame-dragging rate; also the response of a
  trapped ion to a matter speed different from c. These cells show that the fork is consistent with the status
  quo there. They are not evidence for the fork and not predictions of the medium.

## What a unified model buys here

One number fitted to supernovae by the author, K = R_h0 = 4200.4 Mpc, fixes a0 = c²/(2πK) = 1.10 × 10⁻¹⁰ m/s².
With F1 that number, and nothing fitted to any galaxy, gives the SPARC rotation curves, the radial acceleration
relation and the Tully–Fisher relation at the level at which `mond` gives them with an a0 fitted to the
galaxies (1.1 × 10⁻¹⁰). On weak lensing, where the lenses are at redshift 0.2 and the model's a0 is lower by
1/(1+z), the shape holds and the zero point is worse than `mond`'s in every reduction (see below). That link between the cosmological and the galactic scale is
the model's strongest card and the fork keeps it whole. Two caveats, both declared: the factor 1/(2π) is
asserted, and the coincidence a0 ≈ cH0/2π has been known since Milgrom (1983), so it is a postulate informed
by data (3 bits); and the shape of the law between the two limits was fitted to these galaxies by others (10
bits, in-sample). With F1 the fork's galaxy cells are `mond`'s cells and are drawn so. What the fork adds over
`mond` on the board is therefore one thing: a0 is not a free number. What it adds off the board, the fall of a0
with redshift, fails (PR-002, below).

## What fails, and what is not resolved

- **The expansion law** is the part that does not survive. DESI BAO FAIL (11.5σ on DR2); Pantheon+ nodes FAIL
  at 5.3σ (marginal, in-sample); the other supernova node evals are in TENSION. (The background temperature failed
  at 53σ in session 2 on a misreading; see the top of this page.) The law has no matter term and no sound horizon, so the acoustic scale and the absolute BAO evals are
  out of scope. I found no change inside the model that fixes this without a fitted matter density, which
  would make the expansion law ΛCDM in all but name. BAO and supernovae use different distances (r_true, r_opt).
- **K5 against F2.** ~~The fork postulates Einstein's equations for the symmetric part and keeps a static
  exponential potential for cosmology. I have not shown that the second is a solution of the first with any
  source, and I do not believe it is. The two are held side by side, not unified.~~ *Session 2, on a misreading.*
  The author's background is a coasting expansion, a ∝ t, and that is a solution of Einstein's equations for a
  total equation of state w = −1/3, which he postulates ("an elastic w = −1/3 vacuum"). What is still not inside
  F2 is the second distance: the supernova law uses r_opt, while a coasting solution has d_L = (1+z) K ln(1+z).
- **The epoch dependence a0(z) = a0/(1+z) fails where it has been tested.** The fork keeps the factor, so it
  inherits the outcome of PR-002 in [evals/galaxies/prereg](../../evals/galaxies/prereg/README.md): against the published KMOS3D
  Tully–Fisher evolution the predicted shift has the wrong sign and is off by 0.6 to 0.8 dex (FAIL as
  registered; registered by the lead, not by the model's author). It is not an eval on the board, so no cell
  shows it. I kept the factor because it is the author's printed formula and the fork's only distinctive
  prediction against `mond`, and because I had not read that record; it should be dropped in a next version.
- **F1 is algebraic.** It is a law for g given g_N, like MOND's; the fork gives no field equation from which
  it follows and no account of how it sits inside F2.
- **Weak lensing out of sample** (three reductions of the KiDS-1000 lenses by Mistele et al., none counted: the
  counted `galaxies/kids-lensing-rar` is Brouwer et al.'s reduction of the same lenses, a marginal PASS). The
  shape of the law holds to 1 Mpc; the zero point is low by 15% in speed (`mond`: 9–10%), which is 2.8 to 2.9
  times the stellar-mass systematic the authors quote. It reads PASS on the reduction with a profiled common
  mode (`galaxies/lensing-rar-deprojected`: χ²/dof 0.57, `mond` 0.57), and FAIL on the two Tully–Fisher evals as
  scored, with the systematic per stack (`lensing-btfr` 4.41, `mond` 1.75; `lensing-circular-velocity` 4.97,
  `mond` 2.40); PASS and TENSION if the systematic is treated as one common offset (1.98 and 2.34; `mond` 1.06
  and 1.60; [review/lensing_btfr_common_mode.py](../../review/lensing_btfr_common_mode.py)). The tie of a0 to the
  Hubble radius, with the 1/(1+z) at the lenses' redshift, makes the zero point worse than `mond`'s fitted a0 in
  every reduction. Nothing was retuned.
- **Rotation curves** pass only marginally and in-sample: median galaxy χ²/n 1.87 with a bootstrap interval
  [1.69, 2.17] that straddles the edge of 2, and TENSION on the holdout. Outer-from-inner is in TENSION.
- **The atom** is Bohr's with reduced mass: every atomic cell FAILS the strict verdict; fine structure and the
  Lamb shift are out of scope; the 9/160 term in the helium closure is asserted.
- **The electron anomaly** FAILS.
- **Asserted nulls.** The isotropy of light and the universality of free fall are the author's assertions; the
  answers do not respond to the evals' handles and are flagged so.
- **Out of scope**: nuclei, hadrons, cross sections, decay rates, the W mass, α and m_p/m_e, the CMB acoustic
  scale and primordial spectrum, condensed matter, intervals within a shell, excited two-electron levels; and
  now also α_s and the Higgs mass.

## Cost

From the last run with probes (the original's numbers are from the final run of the board):

| | original | fork |
|---|---|---|
| knob bits (numbers carried in the source, declared parameters, charges) | 39.9 | 50.9 |
| of which: the author's K = 4200.4 Mpc | 16.6 | 16.6 |
| of which: literals in the code | 23.3 | 13.3 (the 5/16 and 3/16 of the helium closure) |
| of which: the label of the fitted form of F1 | 0 | 6 |
| of which: declared charges (form of F1 10, the 1/(2π) 3, choice of F6 2) | 0 | 15 |
| of which: literals in borrowed modules | 0 | 0 |
| numbers fitted at run time (fit-rank probe) | 0 | 0 |
| bits of the measurements reproduced | 9065 | 10400 |
| counted evals passed | 14 | 22 |
| of those, with an answer of its own (not borrowed) | 14 | 15 |
| closeness of the answers given | 79% | 91% |

The fork moves up and to the right: more is reproduced, and more is carried. Most of the gain in passes is
borrowed general relativity (F2) and is drawn as such; the gain that is the fork's own is the galaxies pack
(which the board draws as "= mond", because with F1 it is MOND with a computed a0), the polarization answer
(which equals the status quo's) and the higher closeness of the failing BAO, hydrogen and ion cells.

No number in the fork was fitted by me. The one fitted number is the author's K (declared `fitted`, in
[observables.d/_shared.yaml](observables.d/_shared.yaml)); the form of F1 is declared as a fitted choice
(`yield_law`, [observables.d/galaxies.yaml](observables.d/galaxies.yaml)). The charges are in
[theory.yaml](theory.yaml).
