# GAPS: every eval on the board, what the fork answers, and what it would take

Owner's question: what would it take for this row to get closer to 100% on all packs without abandoning the
author's core concepts and without importing solutions from other theories? This file answers it eval by eval.
It is kept current; the state column is the last run named at the bottom.

**Rule of the row since 0.3 (2026-12-20, docs/DECOMPOSITION.md):** this row carries the model's own answers only,
and only where its own concepts reach. A cell whose number would be another theory's calculation abstains as
`todo: <what the model needs>`. The companion row `asymmetric-tensor-fork-plus-gr` is deleted. Since 0.2 the rule
was "own answers, pass or fail", with two imports from the MOND literature (the smooth F1 and F7); those are gone.

## Changes in 0.3 (read these before the tables below, which were written for 0.2)

Run without probes, 2026-12-20. "todo" is an abstention; the class column of the tables below still applies.

| eval | 0.2 | 0.3 | why |
|---|---|---|---|
| lorentz/gw-polarization | FAIL 36.8% (scalar wave) | **PASS** 100% | the author moved radiation to transverse-traceless shear, #132. A concession, not a prediction. |
| dynamics/binary-pulsar-orbital-decay | FAIL 7% (scalar wave, 1/6 of Einstein) | todo | the scalar wave is withdrawn; the spin-2 equation is open (#129, #132). Class **D → needs the author**. |
| dynamics/pulsar-white-dwarf-orbital-decay | FAIL 7.5σ | todo | the same |
| dynamics/saturn-external-field-quadrupole | FAIL 8.4σ (F7, quasi-linear MOND) | todo | F7 was an import; the author defers multi-body entrainment (P L1759-L1762). Item 16. |
| galaxies/wide-binaries-banik2024, -chae2023 (not counted) | FAIL, TENSION (F7) | todo | the same |
| galaxies/sparc-rotation-curves | PASS 93.7% (χ²/dof 4.4) | TENSION 88.7% (8.0) | F1 is now the printed regimes point by point, not McGaugh's function. |
| galaxies/sparc-rar-binned (not counted) | PASS 99.9% | FAIL 84.1% (10.5) | the same: the binned relation excludes the abrupt change. |
| galaxies/sparc-outer-from-inner, lensing-btfr (not counted) | TENSION | FAIL | the same |
| galaxies/kids-lensing-rar | PASS 90.0% | PASS 87.0% | the same law; still passes |
| galaxies/kmos3d-peak-speed | TENSION 84.4% (2.38) | TENSION 77.7% (3.68) | the same law at a named radius |
| dynamics/solar-system-extra-acceleration | PASS (exponentially small) | PASS (exactly zero) | Zone 1 is Newtonian |
| quantum/bell-* (4), ghz-four-photons-2003 | FAIL ×4, PASS ×1 (delft, not counted) | todo | the local-model numbers were `local-hidden-variables`' and contradict the author's claim; item 11. |
| electromagnetism/units-ratio-light-speed | PASS 93.8% | todo | Maxwell's textbook argument, not printed: needs the sourced antisymmetric equation (item 3). |
| electromagnetism/fizeau-drag-1886 | PASS 100% | todo | special relativity's addition of velocities: needs light in moving matter from the medium. |
| radiation/pair-escape-peaks-hpge | PASS 100% | PARTIAL 23% | annihilation line kept; pair creation in matter is not printed. |
| cosmology/dark-energy-density (not counted) | TENSION 3.3σ | out of scope | Λ = 2/R_h² withdrawn by the author, #130. |

Counted totals: 34 → 31 firm passes, 12 → 4 FAILs, 1 → 2 TENSIONs, 2 → 3 PARTIAL. The author's answers to the
eighteen questions are in [QUESTIONS_FOR_THE_AUTHOR.md](QUESTIONS_FOR_THE_AUTHOR.md#what-the-author-answered-on-2026-12-16).

## The answer in short

It cannot get near 100% on the core concepts alone. Of the 105 counted evals of the final full run (22:10 PST on
2026-12-15) it has 33 firm passes, none of which the status quo lacks; 2 more could come from derivations
inside the core, 6 from new postulates, 10 depend on answers only the author can give, 5 on a port of his nuclear
scripts, and 49 cannot be had without importing another theory whole. The closing section,
[What it would take](#what-it-would-take), has the table and the three answers from the author that would move
the most cells.

## The four classes

- **A**: follows from the core concepts already (an equation or a sentence of the manuscripts). Done, or to do.
- **B**: needs a derivation that looks possible inside the core. The target is written as an equation to obtain.
- **C**: needs a NEW postulate in the spirit of the core. Stated, with its cost and what else it would predict.
- **D**: cannot be had without importing another theory whole. A class D row is a result, not a lack of effort.
- **needs the author**: the manuscripts contradict themselves or are silent, and the choice is his to make.

A pass on the author's assertion, or a twin of a published theory's answer, is not progress and is not counted as
such anywhere in this file: it shows that the model does not contradict the measurement there, no more.

"Twin" means the answer is identical to a published theory's; such a cell shows consistency and adds nothing.
P, C and CLE are the Preprint, the Cheat Sheet and the lensing paper at commit 1e07bee (line numbers of the files).

## What the manuscripts give as dynamics (the ground for every class below)

Worked out in [derivations/FIELD_EQUATION.md](../derivations/FIELD_EQUATION.md), checked by
[derivations/linearised_field_equation.py](../derivations/linearised_field_equation.py).

| printed statement | what it is | what follows at linear order |
|---|---|---|
| T = P_c (U − η), P L233 | a constitutive (Hooke) law, algebraic | no propagation by itself |
| G_lin = Inc(U − η), P L377, with G = 8πG T/c⁴, P L411 | the linearised Einstein operator applied to the whole non-symmetric tensor | on the printed symmetric part (α_s and u): Newton's potential and a gravitomagnetic potential as constraints, **no wave**; on a general symmetric strain: linearised general relativity; on the antisymmetric part: ∂(dA), which **vanishes identically** for every A with dA = 0 |
| L ∝ S□S − r_c²(□S)² − κρS, P L773-813; □U = 0, P L842 | a scalar wave equation with a fourth-order term at the core radius | one scalar ("longitudinal", P L825-830) wave at speed c; quadrupole power 1/6 of Einstein's for a circular orbit |
| ∂_μ A^{μi} = 0 and ∂_[μ A_νλ] = 0, P L1855-1863 | Maxwell's vacuum pair, imposed on the antisymmetric part | transverse waves at c; no source term is printed |
| F_μ ∝ A_μν v^ν, P L2291; Coulomb force αħc/r², C L4022 | the Lorentz and Coulomb forces, asserted (Sec. 16 is labelled a roadmap, P L2215) | electromagnetism is asserted next to the field equation, not obtained from it |

## Gravity of one body

| eval | state | class | what it would take |
|---|---|---|---|
| gravity/black-hole-shadows | own PASS, twin of GR, on the printed line element with a horizon at r_c | A on that reading; **needs the author** | The manuscripts print a second description of the space near a collapsed body, the fourth-order equation ∇²Φ − r_c²∇⁴Φ = 4πGρ with r_c = 2GM/c² (P L812-815). Its point solution, Φ = −(GM/r)(1 − e^(−r/r_c)), has no horizon at r_c and no circular light orbit, hence no shadow edge ([derivation](../derivations/FIELD_EQUATION.md), Result 6): on that reading this cell would FAIL. The cell carries the line element because it is printed in four documents and the horizon is asserted repeatedly (P L754, L1318); which of the two the author means near r_c is his to say. |
| gravity/cassini-shapiro-delay | own PASS, twin of GR | A | Nothing. |
| gravity/gravitational-redshift | own PASS, twin of GR | A | Nothing. |
| gravity/mercury-perihelion | own PASS, twin of GR | A; **B done** | The manuscripts print two static forms that differ at second order: the areal line element (C L761) and the static matrix (P L199-204; the row asymmetric-tensor-isotropic, which fails here). Class B attempt, done: put to the author's full field equation (eq. 32 outside a body: Ricci = 0), the printed covariant tensor with the medium flowing radially and at rest at infinity has exactly one static solution, α_s = (1 + GM/rc²)⁻¹ with v² ≈ GM/4r, and it is Schwarzschild's geometry with areal radius r + GM/c² ([Result 7](../derivations/FIELD_EQUATION.md)); the static matrix is not a solution beyond first order. So the geometry of the areal line element is what the model's own equation gives for its own tensor. It is Schwarzschild's: the cell stays a twin. Open: the solution's flow speed is an eighth (in v²) of the one the manuscripts name (|dh|² = 2GM/r), so the budget equation α_s² = 1 − |dh|²/c² (P L155) does not hold for it. |
| gravity/solar-light-deflection | own PASS, twin of GR | A | Nothing. |
| gravity/gyroscope-precession | geodetic: own PASS, twin. Frame dragging: 0.1 borrowed; 0.2 own from eq. 29 | A | The 0i component of the author's eq. 29 on his own tensor (S_0i is in the printed parametrisation) gives ∇²S_0i = 16πG ρ v_i/c³ and the Lense-Thirring rate. It is the status quo's physics reached through the author's equation, marked same_physics_as. |

## Gravity that moves

| eval | state | class | what it would take |
|---|---|---|---|
| dynamics/binary-pulsar-orbital-decay | 0.1: borrowed PASS. 0.2: **own FAIL** (7%, 1.3 × 10⁴σ): the scalar wave radiates 1/6 of the observed decay (J0737); B1913+16 unanswered (its masses need the two-body periastron advance) | **D** | Two transverse-traceless modes. The printed symmetric part has no such components; with a general symmetric strain eq. 29 is linearised general relativity (2 modes, quadrupole formula). That is an import, and the row that carried it (plus-gr) is deleted. **0.3: todo**: the author now says radiation is transverse-traceless shear and that its wave equation is open (#132, #129). |
| dynamics/pulsar-white-dwarf-orbital-decay (new on 15 December) | **own FAIL** 7.5σ: the same scalar wave, one sixth of Einstein's rate, for three circular orbits of given masses; no dipole assumed | **D** | The same. A scalar wave could in addition carry dipole radiation from a neutron star and a white dwarf if the two sourced it unequally per unit mass; the manuscripts define every body's source strength as its mass (P L642) and say nothing about binding energy, so none is included. It would only add to the loss, and the quadrupole alone is already too small by a factor of six. |
| dynamics/gw-graviton-mass (new on 15 December) | PASS, twin: no dispersion | A | Nothing: every wave of the medium travels at c (P L839-L844). The printed fourth-order action also has a mode with ω² = c²k² + c²/r_c², which the manuscripts do not discuss; with r_c the size of the source it would not propagate below about c/(2π r_c). |
| dynamics/double-pulsar-post-keplerian | 0.1: borrowed PASS. 0.2: PARTIAL 70%: Einstein delay and Shapiro range own (K2, K3 on a Newtonian orbit; χ²/dof 0.24); periastron advance unanswered | A for two outputs, **D** for the advance | The advance of two comparable masses needs the field of two bodies at second order. Eq. 29 is linear; its consistent non-linear completion is Einstein's equations (Deser 1970, from memory). Result 8 (15 December) makes this precise: with four functions the full equation has no solution near two bodies at order 1/c⁴, while its first post-Newtonian part, which is what the advance needs, can be satisfied and is Einstein's. Answering the advance from that part alone would be a reading made after the fact; not done. |
| dynamics/g-dot | 0.2: PASS by the author's assertion (c⁴/G "an invariant geometric constant", P L294), twin of the status quo; the original row abstains (its extraction did not use that line) | A as an assertion | **B** to make it more than a sentence: target: G as a function of the medium's constants alone, with no dependence on R_h. The manuscripts define the medium's density from G (P L287), so G is an input. |
| lorentz/vacuum-dispersion-lhaaso (new on 15 December) | PASS, twin of the status quo: no dispersion | A | Nothing. The printed wave equation of light has no term that depends on the wavelength (P L825-L844, L1855-L1873), so photons of all energies arrive together. The manuscripts speak of a cell of the Planck length but print no dispersive term; if one were added this eval would bound it. |
| particle/proton-decay-superkamiokande (new on 15 December) | out of scope | **needs the author** | The proton is drawn as a three-lobed closed vortex and charge is conserved when vortices reconnect (C L3470). Whether the number of baryons is conserved, and at what rate a reconnection that changes it would happen, is not stated. Question 17. |
| dynamics/gw170817-shapiro-delay (not counted) | 0.1: borrowed PASS. 0.2: out of scope | **B** | P L424 (perturbations bounded by the optical phase speed α_s²c on a loaded background) and P L820 (the wave operator "across the Minkowski baseline") point in opposite directions; the second, read literally, leaves the wave about 1.4 × 10⁷ s (160 days) ahead of the light for the eval's inputs (2GM/c³ · ln(D/r)) and fails. Target: a wave equation for S on a loaded background, □ built with S itself, from which the delay follows. A first draft of 0.2 answered "equal delay"; withdrawn on review. |
| dynamics/gw170817-speed | own PASS (one wave operator, P L842) | A | Nothing. Note that the waves seen in 2017 were not scalar (see lorentz/gw-polarization). |
| dynamics/llr-nordtvedt | 0.1: borrowed PASS. 0.2: out of scope | **B** | P L573 asserts equal acceleration for defects (test bodies) and says nothing about gravitational self-energy. Target: show that the field energy of a body's own α_s field adds the same amount to its inertia and to its response to an external gradient. The linear scalar equation cannot decide it. A first draft of 0.2 answered zero; withdrawn on review. Attempt of 15 December (Result 8): under the author's full equation the printed tensor has no solution near two bodies at order 1/c⁴; the equations of first post-Newtonian order can be satisfied and give Einstein's potentials (β = γ = 1), from which a zero Nordtvedt coefficient would follow. That is a reading of an equation that as a whole cannot hold, so the cell stays out of scope. |
| gravity/short-range-inverse-square (new, counted) | own PASS: the printed fourth-order equation has one Yukawa term of strength −1 and range r_c = 2GM/c² (Result 6), 1.5 × 10⁻²⁷ m for a kilogram, so zero at any laboratory range | A | Nothing. It is Newton's answer in the tested window, reached from a printed equation. The deviation it predicts is forty orders of magnitude below the ranges a torsion balance reaches. |
| cross/big-g-matter-wave (new, counted) | out of scope | **D** | A wave equation for the atom in which gravity appears: quantum mechanics. The manuscripts print no de Broglie relation and no Schrödinger equation; that atoms fall as bulk matter does is asserted (P L573), and "the same G" from that sentence alone would restate the status quo's answer. |
| dynamics/preferred-frame-gravity | 0.1: borrowed PASS. 0.2: PARTIAL 12%: α₁ own from eq. 29 (which contains η and no u_μ; the status quo's physics); α₂, ξ unanswered | A for α₁, **D** for the rest | Second-order field equations. The tensor carries the medium's rest frame u_μ (P L172); nothing printed says whether it enters at second order. |
| dynamics/solar-system-extra-acceleration | own PASS (F1: exponentially small excess) | A given F1 | F1's form is borrowed from McGaugh et al. and charged. **B**, target: a yield law from the Bingham picture of P L1684-1691 whose Newtonian tail is exponentially small. |

## Null tests

| eval | state | class | what it would take |
|---|---|---|---|
| lorentz/electron-isotropy | 0.1: borrowed. 0.2: PASS by inference from the author's sentence (no finite force takes a defect past c, P L573), flagged implied and asserted null; the original row abstains on the same sentence | A as an assertion (B open) | **B**, target: the dispersion relation of a moving defect from the defect's own equations, E² = p²c² + m²c⁴ with the c of light. |
| lorentz/free-fall-universality | own PASS, asserted null | A (B open) | **B**, target: m_inertial = C_m ρ_τ V_τ equals the source strength k/(ρ_τ G) for every species of defect. The manuscripts define M ≡ k/(ρ_τ G) (P L642), which assumes it. |
| lorentz/gw-polarization | 0.1: PASS by F2. 0.2: **own FAIL** (37%; scalar wave; 9.0σ, as the original) | **D** | As for the binary pulsars. Under the other printed dynamics (eq. 29 on the printed tensor) there is no wave at all, which fails too. |
| lorentz/light-speed-isotropy | own PASS, asserted null | A (B open) | **B**, target: the contraction L = L₀α_s of a rod made of defects bound by the fields of P L1855-1863 (Bell's 1976 programme, which the author cites at P L2240). Needs the force law between defects, which is asserted, not derived. |
| lorentz/time-dilation-ives-stilwell | own PASS | A | Nothing. |
| lorentz/vacuum-dispersion-grb | own PASS | A | Nothing. |

## Cosmology

The background is the author's "linear expansion axiom" R_h = ct (C L864; CLE L118), mapped onto an effective
static refractive metric for light (CLE L117-135). Its comoving distance is K ln(1+z) and its expansion rate
(c/K)(1+z): the functions of the published R_h = ct model, with the author's optical-path correction for
supernovae. One fitted number, K.

| eval | state | class | what it would take |
|---|---|---|---|
| cosmology/cmb-temperature | 0.1: FAIL 53σ on the fork's premise "static, so T = T₀". 0.2: out of scope | **needs the author** | The premise was the fork's and the manuscripts contradict it (linear expansion, C L864, CLE L117-135). They use the microwave background as a backlight at z ≈ 1100 (CLE L277) and do not state T(z); the author's repository lists it as under-specified. T₀(1+z) would follow from photons conserved along the null rays of one metric, but that premise also gives distance duality, which the fork's F6 breaks. To claim T₀(1+z) the model must either restore D_M = r_opt (and fail BAO at 25σ) or show why duality fails while the black body survives. The reviewer ruled: out of scope, not a pass. |
| cosmology/cosmic-chronometers | own PASS, H = (c/K)(1+z) | A | Nothing. Same function as rh-ct with K from the author's supernova fit. |
| cosmology/supernova-time-dilation, supernova-spectral-aging (new on 15 December) | PASS, implied twin of the status quo: durations stretch by exactly (1+z) | A as an inference | Nothing. The manuscripts do not mention light curves; they print the redshift as the product of two clock-rate factors and the Doppler factor of a receding source (C L940-L966), and each factor holds for any train of signals. Every expanding model gives this answer; the evals separate expansion from a static universe and nothing else. |
| cosmology/tolman-surface-brightness (new on 15 December, not counted) | own PASS (2.5σ; the status quo 2.6σ): surface brightness falls as (1+z)⁴ (r_opt/r_true)², exponent about 4.3 at these redshifts, the consequence of the fork's F6 | A given F6 | Nothing, and nothing is learned: the fork's broken distance duality, until now untested, is not excluded by these data (the answer is dominated by the luminosity evolution the eval offers). With the author's listed D_M = r_opt the exponent is exactly 4. |
| cosmology/tolman-uv-surface-brightness (new on 15 December, not counted) | out of scope | **D** | The size evolution of disc galaxies at fixed luminosity: galaxy formation. |
| cosmology/shoes-distance-ladder | own PASS, in-sample (K was fitted to these data) | A | Nothing; not a prediction. |
| cosmology/pantheonplus-nodes | own FAIL 5.3σ (marginal), in-sample | **D**; B attempted | The shape of d_L(z). The law has no matter term; adding a fitted matter density makes it ΛCDM in all but name. Class B attempt: the author's field equation with visible matter alone gives an open, nearly empty universe whose distances are Milne's, not the printed ones; the row `milne` shows what that scores (this eval FAIL 5.7σ, DESI DR2 FAIL 22σ): worse than the printed laws ([derivation note](../derivations/FIELD_EQUATION.md), section 5). |
| cosmology/des-dovekie-nodes | own TENSION 3.4σ | **D** | The same. |
| cosmology/des-sn5yr-nodes, union3-nodes (not counted) | own TENSION 3.8σ, 3.5σ | **D** | The same. |
| cosmology/pantheonplus, des-sn5yr, des-dovekie (not counted) | own PASS, marginal | A | Pooled tests; the binned ones above are the sharper ones. |
| cosmology/desi-dr2-bao | own FAIL 11.5σ; twin of rh-ct and tired-light after F6 | **D** | A decelerating era. With a ∝ t at all times D_M/D_H = (1+z) ln(1+z), with no freedom; the data want a matter era. |
| cosmology/desi-dr1-bao, sdss-eboss-bao (not counted) | own FAIL 6.9σ, TENSION 3.5σ | **D** | The same. |
| cosmology/desi-dr2-bao-absolute (not counted), planck2018-acoustic-scale | out of scope: no sound horizon | **C → D** | With a ∝ t the comoving sound horizon ∫c_s dt/a diverges at t → 0. A ruler needs a NEW postulate for the early medium (a start of the plasma era, a sound speed); fitted to the CMB it would be ΛCDM's early universe by another name. |
| cosmology/dark-energy-density | own TENSION 3.3σ (9.3% high): the author's printed Λ = 2/R_h² with the row's one horizon K; selected_for (the author prints the comparison) | A as printed; **needs the author** | With the R_h he quotes (the CMB's expansion rate, not his K) it would be 2.6% low and pass. The model has no accelerated expansion and its Λ falls as 1/t², so the density the eval asks for is, on the model's own account, not there; and under his own field equation his metric needs the full critical density, not two thirds ([Result 5](../derivations/FIELD_EQUATION.md)). Which horizon, and what the vacuum term does in the expansion law, are his to say. Not a cross-sector success. |
| cosmology/planck2018-radiation-density (not counted) | out of scope | **D** | A thermal history of the early universe. |
| cosmology/cmb-spectrum-firas, cross/primordial-helium (new on 15 December) | out of scope | **D** | The same: a thermal history. The manuscripts use the microwave background as a backlight and state neither its origin nor its spectrum; the synthesis of the light elements is not mentioned. With the model's linear expansion the standard calculation of the helium fraction would not apply unchanged, and nothing printed replaces it. |
| cosmology/planck2018-primordial | out of scope | **D** | A mechanism for the primordial spectrum. The manuscripts have none. |

Known inconsistency, kept visible: BAO use D_M = r_true (F6) and supernovae d_L = (1+z) r_opt. Together they
break Etherington's relation d_L = (1+z) D_M by r_opt/r_true (12% at z = 1). The author's own list
(D_M = r_opt) keeps the relation and fails BAO by 25σ. No eval here tests distance duality directly.

## Galaxies

| eval | state | class | what it would take |
|---|---|---|---|
| galaxies/sparc-rotation-curves | own PASS marginal, in-sample for the form of F1; twin of mond with a computed a0 | A given F1; **B** for F1 | **B**, target: a field equation ∇·[μ(\|∇Φ\|/a0) ∇Φ] = 4πGρ from the yield picture of P L1670-1691, which would fix ν(y) instead of borrowing McGaugh's function (10 bits charged). The author calls the matching an open problem (P L1717). Without F1: the printed three zones read globally FAIL (median 7.52, the frozen row); the two regimes applied point by point (a reading made on 15 December after the data were seen, not scored) give TENSION 2.28 here and FAIL 10.2σ on the binned relation ([../derivations/yield_law_readings.out](../derivations/yield_law_readings.out)). So this pass is McGaugh's function with a computed a0. Item 15 of the questions for the author. |
| galaxies/sparc-rar-binned, sparc-outer-from-inner, sparc-btfr (not counted) | PASS in-sample; TENSION; PASS in-sample (F1 at the last measured radius since 15 December; with the far plateau PASS marginal) | A given F1 | The same. |
| galaxies/kids-lensing-rar | own PASS marginal (F1, F3) | A given F1, F3 | The zero point is low by 14-15% in speed at the lens redshift with the printed a0/(1+z). See a0(z) below. All 29 points lie beyond r_t, where the author's printed plateau is g = √(a0 G M)/r; with the fork's one index that gives χ² 38.4 on 29 against F1's 44.9 (table in the README, not scored: the row keeps F1 by the reviewer's ruling). |
| galaxies/lensing-btfr, lensing-circular-velocity (not counted) | own TENSION 3.34, FAIL 4.31 as scored (F1 at the named radius since 15 December; with the far plateau FAIL 4.41, 4.97, and PASS, TENSION with one common offset) | A | The same zero point. |
| galaxies/kmos3d-peak-speed | own TENSION, χ²/dof 2.38 (F1 at 2.2 scale lengths with a0/(1+z)); the fork is under selected_for | needs the author | The printed fall of a0 with redshift makes the cell worse: 1.68 with a constant a0 (mond's cell 1.69), 1.37 with the time form a0(1+z). The author's own law at that radius (Newtonian above a0(z)) gives 3.68, Newton alone 4.32. Question 6: which epoch dependence is meant. |
| dynamics/saturn-external-field-quadrupole (new, counted) | **own FAIL 8.4σ**: F1 completed to the field equation of quasi-linear MOND (a declared import; mond's cell) | needs the author | The author's zones as printed make the solar system Newtonian and pass. The fork's F1 read literally has no quadrupole but a uniform acceleration of the planets relative to the Sun of about 7 × 10⁻¹¹ m/s², so it is not a law for a bound system; completed to a field equation it fails here. A pass needs either the author's abrupt zones (which fail SPARC) or a ν that returns to Newton much faster above a0 than the one fitted to SPARC. Question 16. |
| galaxies/wide-binaries-chae2023, wide-binaries-banik2024 (new, not counted: the two analyses contradict each other) | own TENSION 3.4σ and own FAIL 13.8σ: the same field equation's flux integral (mond's, with the computed a0) | needs the author | No law is printed for a small system inside a galaxy's field (P L1759-L1762 defers it). The author's zones as printed make the solar neighbourhood Newtonian: that passes Banik et al. and fails Chae at 9.4σ. Question 16. |
| galaxies/lensing-rar-deprojected (not counted) | own PASS (shape) | A | Nothing. |
| galaxies/slacs-light-vs-matter | own PASS | A | Nothing. |
| (off the board) PR-002, Tully-Fisher evolution, KMOS3D | FAIL as registered; the printed a0/(1+z) is kept | **needs the author** | The printed a0/(1+z) misses by 0.72 and 0.79 dex. The same box prints the time form c/(2πt) (C L187), which with the author's t(z) = τ₀/(1+z) is a0·(1+z) and misses by 0.16 and 0.25 dex (tolerance 0.15, 0.20); a constant a0 misses by 0.44 and 0.27. All three fail as registered. The reviewer ruled that the row keeps the printed form: the other two would be chosen after seeing the data they are scored on. Which form the author means is a question for him (README, "a0(z): two printed forms"). |

What the model adds in this pack is one relation, a0 = cH₀/2π, known as a coincidence since Milgrom (1983).

## Atoms

| eval | state | class | what it would take |
|---|---|---|---|
| atomic/hydrogen-levels | own FAIL (Bohr levels with reduced mass, 47%) | **D** beyond Bohr | Fine structure needs spin and the Dirac equation; the manuscripts list the Dirac equation as a roadmap entry (P L2263) with no equation of motion for the vortex. **B** would be: the bound states of a Clebsch vortex in the field αħc/r² from the medium's own equations, to order (Zα)⁴. Not attempted; I see no printed equation to start from. |
| atomic/muonic-hydrogen-lamb-shift, muonic-helium3-lamb-shift, muonic-lamb-shift-by-radius-source (new on 15 December; the last not counted) | out of scope | **D** | The same, and more: the interval is mostly the polarization of the vacuum by electron pairs around a bound muon, with a correction for the proton's size. Quantum electrodynamics whole. |
| atomic/hydrogenlike-ionization (not counted) | own FAIL, 50% | **D** | The same. |
| atomic/hydrogen-fine-structure, hydrogen-lamb-shift (not counted) | out of scope | **D** | Dirac; then quantum electrodynamics. |
| atomic/helium-ionization | own FAIL (printed closure) | **D** | The two-electron Schrödinger equation with exchange. The closure's 5/16 and 9/160 are asserted. |
| atomic/heliumlike-ionization (not counted), heliumlike-term-values | own FAIL; out of scope | **D** | The same. |
| atomic/rydberg-from-e-m-h-1924 | PASS, implied twin of `bohr` (selected: the source prints the outcome) | A as an inference | The shell energies and the energy of the wave taken up in a transition are printed (C L4030, L4036-4039), and E = ħω is used for a wave elsewhere (C L1833); one step gives the line frequency. It is Bohr's formula, was written knowing that it passes, and adds nothing. First declared "needs the author"; moved on a second reading of those lines, with the reviewer. The frozen original row does not answer it. |
| atomic/franck-hertz-1914 | PASS, implied twin of the status quo | A as an inference | The same step: an atom takes up the energy of its transitions, so the maxima are hc/(eλ) apart. Adds nothing. |
| atomic/sodium-term-values, mercury-lande-g, sodium-doublets (not counted), valence-electron-ionization | out of scope | **D** | Many-electron atoms: screening of a valence electron by the inner ones; spin, and the coupling of spin and orbit. The model's atom is one electron on a quantised circulation; its g would be 1 for every level, which fails. |
| atomic/fine-structure-constant, proton-electron-mass-ratio | out of scope: inputs of the model | **C** | A NEW postulate that fixes α or m_p/m_e. The manuscripts take both as inputs ("five constants", Nuclear Geometry L95). |

## Nuclei

| eval | state | class | what it would take |
|---|---|---|---|
| nuclear/* (10 evals) | out of scope | **B as a port, and needs the author** | The author's Nuclear Geometry programme is on this machine as eight scripts (trefoil_00 to trefoil_07, about 17,000 lines) with their outputs, and with two couplings calibrated on the deuteron (Nuclear Geometry L830). They compute named nuclides, each with a hand-built basis, candidate geometries and a three-point scale grid; there is no rule that turns an arbitrary (Z, N) into a geometry, so the code cannot answer an eval case by case. The audit in the author's own repository (empirical/nuclear/REPORT.md) found that the headline energies sit on hand-chosen grid edges and move by 5% under the model's own variational principle (⁴⁰Ca: −342 MeV quoted, −359 MeV at the minimum), and that outside the nuclides it was developed on its error is 13 MeV against 2.4 MeV for a one-parameter count of alpha bonds. Making it a row needs (i) a frozen rule for the structural choices, which is the author's to write, and (ii) a port into the sandbox. The printed numbers are the row asymmetric-tensor-tables. I have not attempted it. |

## Particles

| eval | state | class | what it would take |
|---|---|---|---|
| particle/electron-anomaly | own FAIL (α/2π ± (α/π)²) | **D** | Quantum electrodynamics at higher order. |
| particle/alpha-s-running, higgs-mass | dropped in 0.1 (the printed formulas fail) | **D** | Quantum chromodynamics; a measured or derived quartic coupling. |
| particle/w-mass, top-mass, tau-mass, leptonic-decay-rates, hadron-mass-relations, r-ratio-continuum, total-cross-section-pp, neutrino-oscillations, gauge-coupling-unification | out of scope | **D** | The electroweak theory and QCD. The manuscripts map SU(3) onto strain components (P L2290) without a coupling or a spectrum. |

## Ordinary matter (preview pack, not counted) and the cross-sector slot

| eval | state | class | what it would take |
|---|---|---|---|
| matter/* (4 evals) | out of scope | **D** | Thermodynamics and condensed-matter physics of ordinary atoms. The manuscripts use Maxwell's viscoelastic relation for the vacuum medium, not for a laboratory glass. |
| cross/white-dwarf-mass-radius (slot, no data) | out of scope | **C** | The manuscripts print a limiting mass, M_P³/(√2 m_n²) ≈ 1.31 M☉ (C L2002), from E_e = ħc/d, the ultra-relativistic limit only. A radius for a given mass needs an equation of state of cold dense matter from the medium: NEW. The limiting mass is registered as an untested prediction. |

## Quantum foundations (new pack)

| eval | state | class | what it would take |
|---|---|---|---|
| quantum/bell-atoms-munich-2016 | **own FAIL** 5.7σ; the linear (Bell 1964) correlation; identical to local-hidden-variables | **D** | The manuscripts claim the quantum correlations from "a continuous loop" with contextual boundaries (P L2267, roadmap section) and print no formula that yields a number. The medium's signals travel at c or slower, so with free settings at space-like separation the model is local and bound by S ≤ 2. Passing needs quantum mechanics' non-separable state, or an influence faster than light (the model forbids it), or settings that are not free. |
| quantum/bell-spins-delft-2015 (new on 15 December, not counted) | own PASS at 1.3σ: the same linear local correlation | — | Not a success of the model: this first loophole-free test had 245 trials and does not by itself exclude the local bound by much; the same answer fails the three counted Bell tests at 5.7σ, 63σ and 36σ. |
| quantum/bell-photons-innsbruck-1998 | **own FAIL** 63σ | **D** | The same. (This experiment leaves the detection loophole open; a local model that lets detection depend on the hidden orientation could fit it. The manuscripts give no such rule, and the two later experiments close that loophole.) |
| quantum/bell-photons-nist-2015 | **own FAIL** 36σ (R ≈ 0.6; any local model has R ≤ 1) | **D** | The same. |

## Classical electromagnetism and table-top experiments (new pack)

"Twin" here means Maxwell's, Lorentz's or Einstein's answer reached from a kept statement of the manuscripts; such a
cell is declared `same_physics_as` and adds nothing.

| eval | state | class | what it would take |
|---|---|---|---|
| electromagnetism/hertz-wave-speed-air (not counted) | PASS, twin: delay = distance/c | A | Nothing. |
| electromagnetism/inverse-square-cavendish-1773, inverse-square-maxwell-1879 | PASS, twin: q = D − 3 | A | The manuscripts print αħc/r² and assert Maxwell's vacuum pair in 3 + 1 dimensions; the response to the number of dimensions is Gauss's law redone here. **B** to make it the medium's own: target: the static field of a defect from the medium's equations with sources, ∂_μ A^{μν} = J^ν with J the defect's current. The printed field equation cannot supply it (it vanishes on any A with dA = 0). |
| electromagnetism/units-ratio-light-speed | PASS, twin | A | The textbook argument from Coulomb's law and the Lorentz transformation; the sourced Maxwell equations are not printed. **B** as above. |
| electromagnetism/quantum-hall-graphene-gaas-2011, particle/neutrality-of-matter-sf6 (new on 15 December) | PASS, twins by printed statements: R_K = Z₀/(2α) (C L1803; that it is the same in every material is read off the formula, which has nothing of a material in it, and is flagged stated: false); \|Q_p + Q_e\| = 0 and Q(n) = 0 (C L3470) | A as printed | Nothing. The steps of the Hall resistance are not derived; the equality of the two charges is stated as a conservation law of the flux through a closed vortex. |
| lorentz/fine-structure-drift (new on 15 December) | out of scope (a first version answered "no drift" from the manuscripts' silence and passed; withdrawn on the reviewer's ruling) | **needs the author** | α is printed as the ratio of two capacities of the medium (C L307), and this medium changes with epoch (its horizon grows, a0 falls). Whether the ratio stays fixed while it does is not stated. Question 18. A statement either way would turn the cell into a twin or into a prediction. |
| quantum/collapse-radiation-gran-sasso (new on 15 December) | out of scope (a first version answered zero and passed; withdrawn on the reviewer's ruling) | **needs the author**, then **D** | The manuscripts name a "wavefunction collapse" at a measuring boundary (P L1926) and give no rate and no dynamics of a stationary bound state; whether matter at rest radiates cannot be derived from anything printed. |
| electromagnetism/stellar-aberration-1729 | PASS, twin (inference: the medium is not carried along) | A | Nothing more; the manuscripts' account of the Michelson–Morley result (contraction, P L2240) implies a medium at rest. |
| electromagnetism/fizeau-drag-1886 | PASS, twin (inference from the asserted Lorentz transformation of matter) | A as inference; **B** attempted, not reached | Target: the phase speed of the transverse wave in a medium loaded with moving defects, from the medium's own equations: c/n + w(1 − 1/n² − (λ/n)dn/dλ). Attempt: the printed tensor, η/α_s² + (1/α_s² − α_s²)u u, is a conformal factor times Gordon's optical metric of a medium with index 1/α_s² moving with u, so it does contain Fresnel's coefficient, 1 − α_s⁴, for light in a flow of the medium itself. It does not apply to water: water's index is not the medium's admittance (clocks in water do not run 13% slow), and nothing printed gives the index of matter. |
| matter/helium-refractivity-1976, gas-dispersion-vacuum-uv-1976, noble-liquids-clausius-mossotti-1969, noble-condensed-dispersion-1969 (new on 15 December; the last not counted) | out of scope | **D** | The response of atoms and of condensed matter to light: a polarizability needs the quantum mechanics of the atom, and the step from a gas to a liquid needs Maxwell's equations with sources, which the manuscripts do not print. |
| electromagnetism/photoelectric-millikan-1916 | out of scope | **needs the author**, then **C → D** | The manuscripts describe light as a transverse wave (C L3505) and print the energy of the wave an atom takes up in a transition (C L4036-4039). Nothing is printed about photoemission from a metal. If any electron takes up light in indivisible portions ħω (Einstein's postulate, NEW to the model and an import of the quantum) the answer is the status quo's; if not, the classical-wave answer (no linear law), which fails. |
| electromagnetism/compton-shift-1923 | out of scope | **needs the author**, then **C → D** | Nothing is printed about the scattering of a wave by a free electron. With indivisible portions of momentum ħk and a relativistic recoil: the status quo's answer. A continuous wave gives no shift and fails. |
| electromagnetism/gyromagnetic-barnett-1915 | out of scope | **C** | The manuscripts assert the moment μ_B(1 + α/2π) (C L725-727). Missing: the angular momentum of the electron defect (ħ/2 is not derived; the Dirac entry is in the roadmap section, P L2263) and what carries the magnetism of iron. A circulating charged fluid whose charge and mass are distributed alike gives e/2m and fails by a factor two. |
| electromagnetism/stern-gerlach-1922 | out of scope | **C** | The manuscripts give two end states for a defect at a measuring boundary (P L1923). Missing: the rule for an atom in a field gradient, and a shell structure that says which electrons of silver count. |
| electromagnetism/cathode-rays-thomson-1897 | out of scope: m_e and e are inputs | **C** | A NEW postulate that fixes the electron's mass or charge from the medium. |
| electromagnetism/blackbody-radiation-constants (not counted) | out of scope | **D** | Quantised modes (Planck's postulate) and statistical mechanics. A continuous medium with equipartition gives Rayleigh and Jeans's law and fails. |
| electromagnetism/triboelectric-series-polymers, triboelectric-sign-inorganic | out of scope | **D** | A theory of condensed matter. |

## Mechanics (new pack)

| eval | state | class | what it would take |
|---|---|---|---|
| mechanics/principia-third-law | PASS, twin of Newton (from the printed Newtonian limit, P L652) | A | Nothing. |
| mechanics/moon-test | PASS, twin of Newton | A | Nothing. |
| mechanics/cavendish-earth-density-1798 | out of scope: G is an input | **C** | The eval forbids G. The manuscripts call c⁴/G invariant and define the medium's density from G (P L287, L294); nothing yields G from the medium without G, c⁴/G or the Planck length as input. A NEW postulate fixing the medium's density independently would make this the first place the model's gravity could be checked in strength. |
| mechanics/sound-speed-air | out of scope | **D** | Thermodynamics of a gas of atoms. |

## Gamma radiation (new pack)

| eval | state | class | what it would take |
|---|---|---|---|
| radiation/pair-escape-peaks-hpge | PASS, twin: the annihilation line is stated (C L3408-3410: two waves carrying 2mc²); the escape peaks are an inference (pair creation by a gamma ray is not printed) | A as stated and inferred | Nothing more for the line positions. |
| radiation/compton-edge-hpge, compton-cross-section-xcom | out of scope | **needs the author**, then **C → D** | As for the Compton shift. |
| radiation/alpha-decay-half-lives | out of scope | **D** | Quantum tunnelling through the Coulomb barrier. The manuscripts name it in the roadmap section (P L2238); the nuclear scripts compute a few decays with measured Q values typed in. |
| radiation/k-alpha-x-ray-lines | out of scope | **D** | Many-electron atoms: screening and, for the doublet, spin-orbit coupling. |

## Quantum foundations, the other two evals

| eval | state | class | what it would take |
|---|---|---|---|
| quantum/ghz-four-photons-2003 | **own FAIL**, 100σ: a local model's fourth correlation has the opposite sign to the measured one; identical to local-hidden-variables | **D** | As for the Bell tests. |
| quantum/delayed-choice-single-photon-2006 | out of scope | **needs the author**, then **C → D** | A continuous wave divides at a beam splitter and both detectors can fire together (anticorrelation 1, which fails); indivisible portions give 0. The manuscripts do not say which. |
| quantum/photon-antibunching-quantum-dot, hong-ou-mandel-quantum-dot (new on 15 December, not counted; the fork is under selected_for) | out of scope | **needs the author**, then **C → D** | The same question. If a wave divides at the beam splitter and each detector fires in proportion to the intensity it receives, the coincidences at zero delay behind one beam splitter are at least as many as at other delays (ratio ≥ 1, a theorem for any classical wave; in the delay interferometer 1/2 for pulses of unrelated phase), against the measured 0.02 and 0.04: that answer fails. If light is taken up in indivisible portions the answer is quantum theory's. Question 10. |

## Particle evals added tonight

| eval | state | class | what it would take |
|---|---|---|---|
| particle/alpha-s-jets, colour-factors, three-jet-rate-energy, parton-sums, regge-trajectories, glueball-candidates | out of scope | **D** | Quantum chromodynamics. |
| particle/muon-decay-parameters, lepton-universality | out of scope | **D** | The electroweak theory. |
| particle/muon-anomaly | out of scope: the manuscripts state the anomaly of the electron only | **D** | Quantum electrodynamics and the hadronic vacuum polarization. |

## What it would take

Counts from [summarise_gaps.py](summarise_gaps.py) over the results of this row in the final full run with
probes (version 0.2, 22:10 PST on 2026-12-15) and the classes in [gaps_classes.yaml](gaps_classes.yaml):
159 evals, 105 of them counted. The script lists any eval that has no class, so the table can be
redone after the lead's full run.

| what it would take to make it a firm pass of this row | counted | not counted | all |
|---|---|---|---|
| nothing: it is a firm pass now | 33 | 7 | 40 |
| **B**: a derivation inside the core | 2 | 2 | 4 |
| **C**: a new postulate in the spirit of the core | 6 | 0 | 6 |
| **needs the author**: the manuscripts contradict themselves or are silent | 10 | 9 | 19 |
| a port of the author's nuclear scripts, with a rule from him | 5 | 4 | 9 |
| **D**: importing another theory whole | 49 | 31 | 80 |
| | 105 | 53 | 158 |

(The 159th eval is the white-dwarf slot, which has no data yet; it is class C.
Since 20:00 the board gained the
two supernova time-dilation evals, both implied twins and firm passes; the KMOS3D speeds, TENSION, which needs the
author; two atomic evals, out of scope; the inverse-square law at short range, a firm pass from the printed
fourth-order equation; Cassini's quadrupole, a counted FAIL of the fork's repair F1; the atom gravimeter, the FIRAS spectrum, the primordial helium
fraction and proton decay, all out of scope; the absence of vacuum dispersion, a twin and a firm pass; and the two
disputed wide-binary analyses, not counted. The uncounted sparc-btfr moved from B to a firm pass that is F1's,
in-sample.)

What the 33 firm passes are. Thirty-two are Newton's, Maxwell's, Lorentz's, Bohr's or Einstein's answer (or, for
the two supernova time-dilation evals, every expanding model's),
reached from a statement the manuscripts keep, assert or imply; the thirty-third is the distance ladder, to which
the author fitted his one number. The status quo passes every one of them. Where the model's own statements
differ from the status quo's, its answer fails: 13 counted FAILs.

What class B has given so far. Attempted and reached: the one-body geometry from the author's field equation
and tensor (Result 7: Schwarzschild's, so the cells stay twins). Attempted and negative: two bodies (Result 8: in the tidal field of a
second mass the printed tensor cannot satisfy the full equation at order 1/c⁴, for any flow; the equations of
first post-Newtonian order can be satisfied and give Einstein's potentials, a reading on which no cell is
changed); radiation from the
printed tensor (none under eq. 29; a scalar wave at a sixth of the rate under the other printed dynamics);
the expansion law from the field equation with visible matter (Milne's distances, a worse fit than the printed
laws); the source the printed cosmology needs (the whole critical density, unseen); the fourth-order equation
near a collapsed body (no horizon, no shadow); the unification of electromagnetism (the field equation does not
contain it). Attempted and not reached: light in moving water. Not attempted, targets written in the rows
above: the yield law, the weight of gravitational self-energy, a wave equation on a loaded background, the
contraction of moving bodies from the defect's own equations, sourced Maxwell equations, G from the medium.
(The weight of gravitational self-energy was approached through Result 8 and not reached: see the row for
dynamics/llr-nordtvedt.)
None of these, if reached, would add a pass that the status quo lacks; they would turn assertions into
derivations.

What it would take in the galaxy sector, in numbers. The smooth law F1 passes the SPARC relation and fails
Cassini's bound; the author's abrupt law does the reverse. A one-parameter family runs between them,
ν_d(y) = [1 − exp(−y^(d/2))]^(−1/d), with d = 1 the fork's F1 and d → ∞ the abrupt law.
[../derivations/sharper_yield_laws.py](../derivations/sharper_yield_laws.py) scores its members in a scratch copy
(output: [sharper_yield_laws.out](../derivations/sharper_yield_laws.out); an exploration made on 15 December after
the numbers for d = 1 were known; no member is adopted):

| d | SPARC binned relation, χ² on 14 (not counted) | rotation curves, median χ²/n (counted) | KiDS lensing, χ² on 29 (counted) | Cassini quadrupole (counted) | wide binaries, Banik et al. / Chae (not counted) |
|---|---|---|---|---|---|
| 1 (F1) | PASS, 9.6 | PASS marginal, 1.87 | PASS marginal, 44.9 | FAIL, 8.4σ | FAIL 13.8σ / TENSION 3.4σ |
| 1.5 | TENSION marginal, 33.9 | 1.92 | PASS, 40.6 | FAIL, 6.6σ | FAIL 5.2σ / FAIL 7.5σ |
| 2 | FAIL marginal, 58.5 | 1.87 | PASS, 39.2 | TENSION, 4.9σ | PASS 1.8σ / FAIL 8.9σ |
| 3 | FAIL, 91.9 | 1.93 | PASS, 38.5 | PASS, 2.4σ | PASS / FAIL 9.6σ |
| 4 | FAIL, 109.9 | 1.90 | PASS, 38.4 | PASS, 1.0σ | PASS / FAIL 9.6σ |
| 6 | FAIL, 126.6 | TENSION marginal, 2.05 | PASS, 38.4 | PASS, 0.1σ | PASS / FAIL 9.5σ |
| 10 | FAIL, 137.1 | TENSION marginal, 2.20 | PASS, 38.4 | PASS, 0.6σ | PASS / FAIL 9.4σ |
| 30 | FAIL, 145.0 | TENSION marginal, 2.24 | PASS, 38.4 | PASS, 0.7σ | PASS / FAIL 9.4σ |

No member passes both the binned SPARC relation, which needs d below about 1.2, and Cassini, which needs d above
about 3. So a sharper function is not the repair: with this field equation the shape that the galaxies ask for
and the quiet that the solar system asks for exclude each other, which is the known difficulty of MOND with
Cassini's bound and is now the fork's. One warning about the table. For d = 3 or 4 the three **counted** cells
would all read PASS (rotation curves marginally, as now): the median over whole rotation curves barely notices
the shape of the transition. The same galaxies, binned by acceleration, reject those members at χ² of 92 to 110
on 14, and that eval is uncounted only because it shares its galaxies with the rotation curves. A row that
adopted d = 4 would look repaired on the counted board and would not be. What it would take is either a
different completion of the law inside a field (none is printed) or the author's answer to question 16.

What the ceiling is. With every class B and C item done, the nuclear port working on every nuclide, and every
open question answered in the model's favour, the row would have 56 of 105 counted passes. To go beyond that it
needs general relativity's ten-component field, quantum mechanics, a matter era and an early universe, quantum
chromodynamics and the electroweak theory, each of which replaces a statement of the core with another theory.

**The three answers from the author that would move the most cells** (questions numbered as in
[QUESTIONS_FOR_THE_AUTHOR.md](QUESTIONS_FOR_THE_AUTHOR.md)):

1. **Does the symmetric part have ten independent components, obeying the field equation for moving sources?**
   (questions 1 and 2.) Six cells: the binary pulsar, the periastron advance of the double pulsar, the
   polarization of gravitational waves, the preferred-frame coefficients, the Nordtvedt effect, the delay of
   gravitational waves in a potential, and since 15 December the orbital decay of the pulsars with white-dwarf
   companions (six counted of seven). If yes, every one of them becomes general relativity's
   answer, and the longitudinal wave of the manuscripts is withdrawn. If no, the three counted FAILs stand, and
   by Result 8 the field equation then has no solution near two bodies at order 1/c⁴.
2. **By what rule is the geometry of a nucleus chosen?** (question 13.) Nine cells, five counted, and the only
   ones in this list that would be the model's own and not another theory's. The audit in the author's
   repository suggests they would not pass out of sample; only a frozen rule and a run can say.
3. **Is light taken up and scattered in indivisible portions ħω with momentum ħk?** (question 10.) Seven cells:
   the photoelectric law, the Compton shift, edge and cross section, delayed choice, and since 15 December the
   two photon-coincidence evals (three counted). If yes,
   they become quantum theory's answers by Einstein's postulate, and the same postulate asks how a portion that
   cannot be divided is also a wave of the medium, which is where the Bell tests already fail.

Next in size, and new on 15 December: **what law holds for a small system inside a galaxy's field** (question
16). Three cells, one counted: Cassini's bound on the quadrupole in the Sun's field, which the author's printed
zones pass and the fork's smooth law fails at 8.4σ, and the two disputed analyses of wide binaries. This question
and question 15 (abrupt or smooth, global or point by point) are one question seen from two sides: on the board
as it stands no galaxy law, printed or imported, passes both the binned SPARC relation and Cassini (table above).
Then: which a0(z) (question 6: three lensing cells, the KMOS3D speeds and the Tully–Fisher evolution), and the
source and horizon of the expansion (questions 5, 7 and 8: the background temperature, the vacuum term, BAO).

## Three numbers, and a fourth

Filled in after each run, in the changelog of [README.md](../README.md): firm passes that are the fork's own
derivations where the status quo has none (the only ones that would be progress); firm passes that are imported
(none counted since 0.2); evals where the model's own answer fails; and, as a bucket of its own, passes that are identical
to Newton's, Maxwell's, Bohr's, Einstein's or MOND's answer by a kept or asserted statement, which show
consistency and add nothing.

Last run: the lead's final full run with probes, every row against every eval, 22:10 PST on 2026-12-15; the
run-time files of this row were frozen at commit 580f771.
