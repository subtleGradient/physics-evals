# Roadmap: what it would take for the fork to answer more, honestly

Claude (context fork2), 2026-12-15. This page answers the owner's question: *what would it take for the fork
to get closer to 100% on all packs without abandoning the model's core concepts and without merely importing
solutions from other theories?* It is written for the model's author as a research plan. It does not sell
anything: most of the steps below end in "the result would be the status quo's", several end in "this is
already refuted", and two core concepts (a local deterministic medium; orbits without an s-state) are in
conflict with experiment as they stand.

How to read a step. **Needs**: what a derivation from the kept postulates (K1–K7 in README.md and LEDGER.md)
would have to contain. **Fenced by**: the published theorem, critique or measurement that constrains it.
**Only as a postulate**: what could be imported tonight but would then be somebody else's result and would
not count as the fork's. **Difficulty**: my estimate, for a physicist working with the author. **Kill**: the
measurement that refutes the step.

## Three fences and a correction, before the packs

**Fence 1: Lovelock (1971) for the symmetric part.** In four dimensions the only symmetric, divergence-free
tensor built from a metric and its first two derivatives is a G_μν + Λ g_μν. So if the dynamics of the
symmetric part has four properties (it is a tensor equation sourced by the stress of matter; it contains the
symmetric part and no other field of the medium; it is of second order; stress is conserved), the equations
are Einstein's, with or without a Λ. There is no room here for a *different* gravity that keeps the four
properties. The author's own weak-field equation (P Sec. 4.3, the Kröner incompatibility of the strain) is
the linearized Einstein tensor, so the manuscripts already sit on this track. A medium can escape Lovelock
only by giving up a property, and each exit has a price that is on the board: a rest frame u_μ in the
equations (Einstein-aether theories; `evals/dynamics/preferred-frame-gravity`), a scalar (the
compressional mode; `evals/lorentz/gw-polarization`, `evals/dynamics/llr-nordtvedt`), higher
derivatives (ghosts), or non-conservation.

**Fence 2: Damour, Deser and McCarthy (1992) for the antisymmetric part.** "All such 'geometrical' theories
homogeneous in second derivatives violate standard physical requirements: ghost-freedom, absence of algebraic
inconsistencies or continuity of degree-of-freedom content. This no-go result applies in particular to the
old unified theory of Einstein and its recent avatars" (gr-qc/9207003, abstract;
`~/Uploads/05_arxiv-continuum-analogue-torsion/nonsymmetric-gravity/crit__gr-qc_9207003.pdf`). The only
ghost-free kinetic term for a massless antisymmetric potential is the gauge-invariant one; the cure they offer
makes the antisymmetric field massive and short-ranged, which is then not electromagnetism. Clayton
(gr-qc/9505005) adds that the massive version loses Birkhoff's theorem. Consequence for the fork: **the
antisymmetric part cannot get its dynamics from a curvature-like action of the whole non-symmetric tensor.**
What survives is the reading the fork already uses: the antisymmetric part *is* the Maxwell field strength
(dF = 0, d⋆F = 0, both printed by the author, P#L1849–L1876), its dynamics is Maxwell's with Maxwell's gauge
invariance, and it gravitates through its stress. That is the Einstein–Maxwell system. It is consistent, it
is eighty years old, and calling it "one tensor" is book-keeping: nothing new follows from adding the two
parts into one matrix unless the determinant coupling of P Sec. 9 (a Born–Infeld-like non-linearity at the
Schwinger field) is derived and tested.

**Fence 3: Bell (1964), CHSH, and the loophole-free tests of 2015.** K1 makes the medium local (one wave
operator, one speed) and P Sec. 13.3 makes outcomes deterministic. Such a model obeys |S| ≤ 2 when the
settings are free and space-like separated. The author's objection (the probability space depends on both
settings) holds for static settings only. The three exits are: signals faster than c in the medium
(abandons K1); settings that are not free (superdeterminism: no number follows, and it is 't Hooft's programme,
`~/Uploads/01b_arxiv-outsider-toes/thooft-cellular-automaton`, not the author's); or accepting that the
medium's description of a pair is not a local field in three dimensions (a wave in the configuration space
of the two particles, which is quantum mechanics itself). **I know of no fourth exit, and this is the step
on which a continuum model of this kind is most likely to end.** See "quantum" below.

**A correction to the fork's own reading of K5 (found while writing this page; applied the same evening on the reviewer's ruling).** The README calls K5 a "static
expansion law" and last session I inferred from it that the background temperature is the same at every
redshift, T(z) = T0, which fails at 53σ. Reading the CLE Preprint again for this roadmap I found that the
author says otherwise: "The universe has been consistently evolving from a denser past… we adopt the
background kinematic frame R_h = c·t (linear horizon expansion), which is derived formally from an elastic
w = −1/3 vacuum equation of state", and the static potential is "the effective static mapping of an evolving
background", with 1 + z = a(t0)/a(te) ≡ √(g00(r0)/g00(re)) (CLE#L113–L133; also C#L4538–L4546,
1 + z = R_h,obs/R_h,emit). So the author's universe is a **coasting expansion** written in static
coordinates, not a static medium. In a coasting expansion free radiation cools as T0(1 + z). My inference was
a misreading of the source, and `tired-light` is the wrong twin for the fork: the right one is
`rh-ct` (the README already says the BAO cells equal its cells). Because I knew the measured T(z) when I
found this, changing the answer was a change made after seeing data. I reported it instead of applying it; the
reviewer read the passages himself and ruled that it be applied and flagged. The cell is now T0(1 + z), identical
to `rh-ct`'s and the status quo's, listed under `changed_after_data`, and not counted as what the fork adds. It also settles the README's open item "K5
against F2": a scale factor a ∝ t is a solution of Einstein's equations for a total equation of state
w = −1/3 (Melia's R_h = ct universe), so K5 sits inside F2 at the price of one postulated equation of state.
What does not sit inside it is the second distance, r_opt (the refractive correction to the supernova
distances): in the coasting solution d_L = (1+z) K ln(1+z).

**What the published relatives add** (rows and READMEs by the helper th-outsider, each with a section "What this
means for the continuum rows of this repository"):

- `theories/moffat-nonsymmetric-gravity`: the only ghost-free choices for an antisymmetric potential are the massless
  gauge-invariant one and a massive one; a massive antisymmetric field sourced by matter is a short-range fifth
  force with composition dependence, and the exterior of a spherical body is then not guaranteed static (Clayton).
- `theories/einstein-cartan`: torsion is the antisymmetric part of the *connection*, it does not propagate, and it
  vanishes outside matter. The Preprint's Section 12 ("Einstein–Cartan isomorphism") identifies the antisymmetric
  part of the *metric* with torsion; that identification is not available, so the model cannot borrow
  Einstein–Cartan theory's consistency. If macroscopic rotation sourced torsion, Gravity Probe B would constrain it.
- `theories/elastic-spacetime`: in the one published elastic-vacuum cosmology (Tartaglia and Radicella) the strain
  fluid's equation of state runs from +1/3 through a pole to −1 and is never a constant −1/3. **A Hookean elastic
  medium does not give the author's coasting universe**; "an elastic w = −1/3 vacuum" is an equation of state
  postulated, not derived. And an elastic solid has longitudinal waves: a continuum row must say where that mode
  went (property L2 below says it by postulate).
- `theories/superfluid-vacuum-volovik`: an effective metric for excitations comes for free in a medium; Einstein's
  equations do not. A row that shows a metric has shown kinematics, not gravity.

## Pack by pack

Current state is the last run of the board before tonight's work (results/, 2026-12-15); "own" means computed
by the fork's code from its postulates, "= X" means identical to row X.

### gravity (6 counted: 6 pass; 5 own from K2's line element, = general relativity; frame dragging borrowed)

| step | needs | fenced by | only as a postulate | difficulty | kill |
|---|---|---|---|---|---|
| G1. Replace "F2: Einstein's equations by postulate" with the four properties of Fence 1, stated as postulates of the medium, and say the result is general relativity's. | Writing the four properties as statements about the medium: (L1) the symmetric strain responds to the stress of defects and waves; (L2) neither the rest frame u_μ of the continuum nor the antisymmetric part enters that response except through its stress; (L3) second order (the author's incompatibility operator is second order); (L4) the stress is conserved (the author's Sec. 5 "divergence equilibrium"). | Lovelock. L2 is the expensive one: a continuum has a rest frame, and the author uses it (P#L172). | — (it is a postulate either way; the gain is that it is four checkable properties of the medium rather than another theory's equations) | days (done tonight in the README and the manifest) | any of: a scalar mode in gravitational waves, a Nordtvedt effect, a preferred-frame effect, Ġ ≠ 0 |
| G2. Frame dragging computed by the fork. | The gravitomagnetic solution of the author's own linearized equation for a rotating source, then transport of a gyroscope. Not done. (Tonight I typed the Lense–Thirring and Schiff result in place of the borrow; that is retyping, not deriving, and it was reverted on the reviewer's finding P2. The cell is borrowed.) | — | the Lense–Thirring formula | days for the honest version | Gravity Probe B's frame-dragging rate |
| G3. A statement that differs from general relativity in strong fields. | The author's cavitation (α_s → 0, P Sec. 6.3–6.4) as a modification of the interior; what an outside observer sees (shadow size, ringdown) | Birkhoff's theorem fixes the exterior as long as G1 holds; a change needs new structure at the horizon | — | years; no calculation exists | a shadow or a ringdown off Kerr's |

The gravity cells are, and will remain, general relativity's numbers. That is what Lovelock's theorem says
they must be. The fork's honest claim here is consistency, not prediction.

### dynamics (8 counted: 8 pass; 2 own, 6 borrowed from status-quo)

| step | needs | fenced by | only as a postulate | difficulty | kill |
|---|---|---|---|---|---|
| D1. Gravitational waves follow light (GW170817 delay). | Nothing new: K1 gives both parts one wave operator, so both see the index of K2 alike. | — | — | done tonight (a two-line reading of the author's K1 in place of the borrow; the answer is general relativity's and is marked so) | a different arrival time |
| D2. Orbital decay of binary pulsars. | The energy carried by the two transverse modes of the linearized equation, from the changing quadrupole of a Kepler orbit. | It must be shown that the compressional mode does not radiate (in Einstein's equations it is a constraint). The manuscripts say the opposite (P#L825–L830), and a radiating scalar would add dipole radiation, which the pulsars exclude. | the quadrupole formula | a week for the calculation in own code; the constraint argument is G1 | a decay rate off the quadrupole value (measured to 10⁻³) |
| D3. Post-Keplerian parameters of the double pulsar. | Two-body motion at first post-Newtonian order from the field equations (Einstein, Infeld and Hoffmann). From K2's line element alone only the test-body limit follows. (Tonight I computed the three parameters from the fork's own line element and clock factors with the two-body result adopted from memory; the numbers agreed with the status quo's to 2 parts in 10⁵. It was retyping with one assumption borrowed, and was reverted on the reviewer's finding P2. The cell is borrowed.) | Lovelock: the result is general relativity's | the post-Keplerian formulas | weeks (a known calculation), and nothing is gained by it | — |
| D4. Nordtvedt effect, preferred frames, Ġ. | L2 of G1 (no u_μ, no scalar). These are nulls by postulate. | Lunar laser ranging; pulsar limits on α1, α2 | — | none: they are assumptions, and are flagged "asserted" | a non-zero value |

### lorentz (6 counted: 6 pass; three are the author's asserted nulls)

| step | needs | fenced by | only as a postulate | difficulty | kill |
|---|---|---|---|---|---|
| L1. Derive the relativity principle (R in the ledger) instead of assuming it. | A Lagrangian of the medium whose small excitations, **including the defects that make up rods and clocks**, all obey the one wave operator. Then contraction and time dilation follow as in Lorentz's and FitzGerald's programme (J. S. Bell, "How to teach special relativity", which the author cites). The manuscripts assert the two factors; they do not derive them from a defect solution. | Anything in the medium that singles out its rest frame breaks it: the yield law with a0, the viscosity of P Sec. 9.9 (a dissipative medium has a rest frame), a cut-off at the Planck length (vacuum dispersion; `lorentz/vacuum-dispersion-grb`). | special relativity | months: needs a stable defect solution of the field equation, which does not exist yet | an anisotropy of c or of inertia at the levels of `lorentz/*` |

### electromagnetism (new; tonight: five evals answered where a statement of the model is tested; the rest declined)

Chain E of the ledger (Coulomb's force between defects, the author's two vacuum equations, the relativity
principle R) is the Maxwell–Lorentz theory. With it the fork could answer every eval of classical
electrodynamics, the circuits and the cyclotron of the devices pack included, and with K2's weak field every
eval of Newtonian mechanics. **Those cells are not claimed.** A first version of tonight's code answered them; the
reviewer pointed out that retyping another theory's result is the same act as borrowing it, and the lead decided
that the fork answers only where a statement of the model is what is tested. The declined cells and the reason
are in modules/out_of_scope.py. What is answered: the speed of light from the ratio of units (K1's one speed), Fizeau
and Kaufmann (K3's factors with R), Sagnac (a medium that does not turn), Faraday rotation (K6's orbits; fails),
the gyromagnetic factor (K6 with K7; fails).

| step | needs | fenced by | only as a postulate | difficulty | kill |
|---|---|---|---|---|---|
| E1. Maxwell–Lorentz theory from Coulomb's force, the wave operator and R. | Stated tonight as a chain of three premises (two of them adopted from others). The Lorentz force is the part that the manuscripts do not print and that the old unified theories famously failed to produce. | Einstein's and Schrödinger's non-symmetric theories do not yield the Lorentz force for charged bodies (Callaway 1953; from memory, unchecked: the paper is not in the uploads); Fence 2. | Maxwell's equations with sources | the chain is textbook; a derivation *from the medium* needs L1 plus a defect with a conserved charge | any departure from Maxwell–Lorentz |
| E2. Why charge is quantized and equal for proton and electron. | A topological invariant of the defect (the author's Clebsch winding) | — | charge quantization | open; no calculation | a fractional or unequal charge (`electromagnetism/charge-neutrality`) |
| E3. The gyromagnetic factor 2. | A calculation of the core's angular momentum and moment from a defect solution. The author's ½ ("Cauchy–Stokes split", C#L3013–L3048) is an argument, not a solution. | Dirac's equation gives 2 without an argument; a classical spinning charge distribution gives 1 unless mass and charge are distributed differently | g = 2 | months; same prerequisite as L1 | g′ of a spin-only ferromagnet ≠ 2 |
| E4. Magnetism of matter (Barnett in detail, Faraday's magneto-optic anomaly, the Hall effect's sign). | A theory of electrons in solids. | Bohr–van Leeuwen: classical circulating charges in thermal equilibrium have no net magnetism at all. | — | out of reach without quantum statistics | — |
| E5. A test of what the model adds to Maxwell: the determinant non-linearity (P Sec. 9.5, 9.7). | Its coefficient in laboratory units, compared with the Euler–Heisenberg value that the status quo computes; light-by-light scattering and vacuum birefringence measure it. **What I could read off tonight**: the fields enter the tensor in Planck units (E/a_p with a_p = c/t_p, and t_p B; C#L4194–L4210), and the lock of the diagonal to the off-diagonals has the leverage 1/α³, so the medium departs from linearity when E/a_p is of order α^(3/2). For any conversion to volts per metre that I can construct (for instance, reading E as the acceleration of an electron), that is many orders of magnitude above Schwinger's field m²c³/eħ. If that reading is right, the medium itself scatters light by light immeasurably weakly, and the scattering that is observed at the QED rate would have to come from the electron loop, which the fork does not contain. The unit mapping is the author's to confirm. | QED's Euler–Heisenberg Lagrangian; the observation of light-by-light scattering in heavy-ion collisions and the limits on vacuum birefringence (from memory, unchecked: neither paper is on this machine; a data wish) | the Euler–Heisenberg coefficients | hours, once the author fixes the units; **this is the cheapest place where the model says something of its own in the new packs and can be checked** | a measured light-by-light rate at the QED value, if the medium's own non-linearity is the only one the model has |

### quantum (new; tonight: Q0 and de Broglie's argument carry the passes, which are quantum theory's; Bell, GHZ, Stern–Gerlach, Landé fail; the quantized Hall resistance, the photoelectric slope and Franck–Hertz are declined)

| step | needs | fenced by | only as a postulate | difficulty | kill |
|---|---|---|---|---|---|
| Q1. Energy quanta ħω from the medium, instead of Q0. | A reason why a defect exchanges action with the wave field in units of ħ: e.g. adiabatic invariance of the circulation (Ehrenfest), with ħ as the one circulation quantum of the medium. | The photoelectric effect with no time lag and the anticorrelation of single photons at a beam splitter (Grangier 1986) exclude semiclassical fields with classical absorption. | Planck–Einstein | months for the adiabatic argument; the anticorrelation needs Q3 | a coincidence rate at a beam splitter above the classical bound |
| Q2. Matter waves. | Done tonight in de Broglie's way: the core frequency m c²/ħ (P#L1122) and R. Next: the wave equation the phase wave obeys (Klein–Gordon follows from the dispersion relation; Schrödinger's as its slow limit). | The wave of N particles lives in 3N dimensions; a field in three dimensions reproduces one-particle interference only. | Schrödinger's equation | weeks for one particle; see Q3 for more | fringe period ≠ h/Mv |
| Q3. Entanglement. | A representation of two defects that is not a local field in three dimensions. | **Fence 3.** | the quantum correlation rule (then the cells are quantum mechanics', postulated, and K1's locality is given up) | no honest route known | met: `quantum/bell-chsh` and its relatives |
| Q4. States without orbital angular momentum; the Landé factors. | Replacing K6's circular orbits by the standing phase wave of Q2 in the Coulomb force: its l = 0 solutions exist, and the fine structure follows from the core's moment in the orbital field (with the Thomas factor, which R supplies). | This is the road from Bohr to Schrödinger and Pauli; at its end the atomic sector **is** wave mechanics, and K6 is its n-dependence only. | Schrödinger–Pauli or Dirac | months; and the result is the status quo's | Stern–Gerlach: two beams at ±μ_B (met against K6 as it stands) |
| Q5. The quantized Hall resistance. | The closure rule of K6 with the author's gauge statement gives one flux quantum h/e per orbital state. The plateau value h/(i e²) needs one electron per state: the exclusion principle, which the medium does not have (reviewer's finding L2; the eval is declined). The plateaus also need disorder and a gauge argument (Laughlin); fractions need interacting electrons. | Pauli | the exclusion principle | open: a reason why two defects cannot share a state is the same missing piece as in A3 and in the thermal pack | a material-dependent plateau |

### atomic (5 counted before tonight: 0 pass)

| step | needs | fenced by | only as a postulate | difficulty | kill |
|---|---|---|---|---|---|
| A1. Hydrogen to the measured digits. | Q4, then the Lamb shift: the zero-point motion of the antisymmetric field acting on the defect (Welton), with a cut-off the medium must supply. The reviewer's finding A2 of the last session applies: the field that shakes the electron must be the electromagnetic one, coupled with α. | QED does this to 12 digits; any other cut-off is a fitted number | Dirac's levels; Bethe's logarithm | a year, to re-derive what exists | the 1S–2S frequency |
| A2. Helium and two-electron ions. | A variational or perturbative calculation with the wave of Q2 in six dimensions (again 3N). The printed closure (5/16, 3/16, 9/160) is an assertion that fails at 10⁵ σ. | Hylleraas; Fence 3 in its mild form | — | months after Q4 | the ionization energy of helium |
| A3. X-ray K lines. | A screening rule for many electrons: shells, hence the exclusion principle, which the medium does not have. | Pauli | Moseley's law | open | — |

### galaxies (3 counted passes, all MOND's law with a computed a0; in-sample for the form of F1; the same law fails the solar-system quadrupole and the wide binaries)

| step | needs | fenced by | only as a postulate | difficulty | kill |
|---|---|---|---|---|---|
| X1. Derive the yield law F1 (its form between the limits) from the medium. | A constitutive law for the shear of the continuum with a threshold at a0, written as a field equation (not an algebraic rule for g given g_N). The author calls this open (P#L1717). | A field equation of this kind is AQUAL or QUMOND (Bekenstein and Milgrom 1984; Milgrom 2010); it brings the external field effect, which wide binaries and the solar system constrain. | the function ν(y) fitted to SPARC (the present state; charged 10 bits) | a year; and then it is MOND with a reason for a0 | SPARC residuals with a fixed form; the external field effect in Cassini's ephemeris |
| X1b. The same law near home (session 3). | Nothing new is needed to compute it: as a local law F1 acts on the total field, in Milgrom's quasi-linear form. Done tonight with mond's library and the fork's a0. | **Cassini's quadrupole: the prediction, 2.83 × 10⁻²⁶ s⁻², is ten times the measured (3 ± 3) × 10⁻²⁷ (FAIL, 8.4σ). Wide binaries: a boost of 1.33 against 0.99 ± 0.02 (Banik et al.) and 1.43 ± 0.06 (Chae).** | — | The repair inside the model is a yield function that returns to Newton faster near a0 (the eval's note: sharp functions are not excluded by Cassini). The fork says a yield is a threshold, which argues for a sharp function; F1's was nevertheless taken from the galaxy fits. Choosing another now would be a change after seeing data, and it must still fit SPARC: a definite, cheap test for the author (one function, three data sets). | met for F1's function |
| X2. Put F1 inside G1. | A relativistic completion in which light sees the same potential as bodies (F3) and gravitational waves travel at c. | GW170817 killed most completions; the survivor (Skordis and Złośnik 2021) adds a vector and a scalar, i.e. gives up L2 of G1, and is another theory's solution. | — | years | `galaxies/kids-lensing-rar` and the lensing Tully–Fisher evals: the fork's zero point is already 15% low in speed |
| X3. The epoch dependence a0(z) = a0/(1 + z). | Nothing: it is printed. | **PR-002 (KMOS3D): wrong sign, 0.6–0.8 dex.** | — | — | met. The factor should be dropped; I have not dropped it tonight because the instruction is to change nothing after seeing data without recording it; it is recorded here and in the README as failed. |
| X4. Clusters of galaxies. | MOND-like laws leave a residual mass discrepancy in rich clusters. No eval on the board yet. | the Bullet cluster; X-ray hydrostatic masses | — | open for every modified-gravity theory | a cluster eval (data wish) |

What the fork owns in this pack is one relation, a0 = c²/(2πK), with the 2π asserted. Everything else is
MOND's.

### cosmology (12 counted: 5 pass, of which 3 are fits to all supernovae; BAO fails at 11σ)

| step | needs | fenced by | only as a postulate | difficulty | kill |
|---|---|---|---|---|---|
| C0. Read K5 as the author wrote it: a coasting expansion (see the correction above). | Nothing new from the medium. T(z) = T0(1+z) is then Tolman's result, adopted; the supernova stretch (1+z) is the author's own statement. | The reviewer's rule on changes after seeing data. The equation of state w = −1/3 has no derivation: the published elastic-vacuum cosmology does not give it (see "published relatives"). | Tolman's law; w = −1/3 | **applied tonight on the reviewer's ruling**, flagged changed-after-data, a twin of rh-ct | T(z) off (1+z) |
| C1. One geometry for supernovae and BAO. | Either drop r_opt (then supernovae fit worse: this is `rh-ct`) or show what makes standard candles, and not standard rulers, see the index. | Etherington's reciprocity: d_L = (1+z)² d_A for any metric theory in which photons follow null geodesics and are conserved. r_opt for candles with r_true for rulers violates it. **Tested tonight** (cosmology/tolman-surface-brightness, not counted): the two distances put the surface-brightness exponent at 4.3 to 4.7 instead of 4, which is worse than the status quo's 4 on both published analyses (χ²/dof 709 against 498; both fail, neither analysis is corrected for evolution). | — | the inconsistency is structural; I see no fix that keeps both F6 and the author's d_L. The author's own assignment (r_opt for both) keeps reciprocity and fails BAO by more (25σ on DESI DR2 in his row). | the distance-duality tests (SN + BAO at the same z); the Tolman test with evolution modelled |
| C2. The BAO failure (DESI DR2, 11σ) and the supernova nodes. | A matter term: the coasting law has H ∝ (1+z), the data want the bend of a matter era. | Any fit with a free matter density is ΛCDM's expansion history in all but name. | Ω_m | — (no route that keeps K5) | met |
| C3. The acoustic scale, the primordial spectrum, light elements, growth of structure. | A hot early phase with baryons and photons coupled, and something that clusters without pressure. | a coasting universe is too old at early times for standard nucleosynthesis and has no radiation-to-matter transition; the peak heights need non-baryonic clustering matter or a field that mimics it (as in X2) | — | years; this is where every MOND-like cosmology has struggled | the third acoustic peak; the matter power spectrum |

| C4. The author's Λ = 2/R_h0² (Ω_Λ = 2/3). | A reason why a coasting medium should show a cosmological term of that size in anyone's fit, without accelerating. As printed it contradicts K5: a law with that term has q < 0. | Ω_Λ as fitted in ΛCDM (the eval cosmology/cosmological-constant-magnitude prints 0.6847 ± 0.0073): 2/3 is about 2.5σ low. | — | the number is sharp and cheap to test; the inconsistency with K5 is for the author to resolve (either the expansion accelerates and K5 changes, or Λ is not a dynamical term and the comparison with the fitted Ω_Λ is a coincidence of order H0²) | Ω_Λ ≠ 2/3 |

**What a coasting or static universe cannot give** without new ingredients: the bend in H(z) that BAO and
supernovae measure; the sound horizon as a computed length; nucleosynthesis yields; the relative heights of
the acoustic peaks. The fork's expansion law fails the first on the board and is silent on the rest. I do
not see a step inside the model's core concepts that changes this.

### nuclear, particle (out of scope except the lepton anomaly, which fails)

| step | needs | fenced by | difficulty |
|---|---|---|---|
| N1. Any nuclear statement. | The author's nuclear geometry (a separate manuscript, run as `asymmetric-tensor-tables`) is a set of tables; the fork does not use it. A derivation needs a force between nucleon defects. | QCD and its lattice results; the deuteron's binding as a first test | years; nothing to build on |
| P1. The anomaly beyond α/2π. | The second-order coefficient needs the vacuum polarization and vertex structure of a quantized field; the "toroidal phase loop" gives the first term by assertion. The muon's anomaly differs from the electron's by mass-dependent loops the model does not have. | QED to five loops | out of reach |
| P2. Colour, jets, weak decays, masses. | Nothing in K1–K7 carries these. The dropped formulas (α_s = m_e c²/E, λ = 1/8) show what happens when a formula is asserted instead. | — | not on this roadmap |

### thermal, matter, devices

Thermal physics and solids need statistical mechanics and the exclusion principle. The medium has neither;
these packs are out of scope and will stay so until Q4. Devices follow from E1 (circuits are the quasi-static
limit of Maxwell's equations) and the cells are classical electrodynamics'.

## The cheapest honest steps, in order (what was done tonight is marked)

1. Predictions before the run (LEDGER.md). **Done**, and amended once on the reviewer's findings before any run.
2. G1: the four properties instead of "Einstein's equations by postulate". **Done** (README, manifest).
3. The new packs, answered where a statement of the model is tested and declined elsewhere; D1 as a direct
   reading of K1. **Done**; every cell that equals another row's is marked so. Supernova time dilation passes with the
   author's own clock-rate statement (a twin of the status quo's cell).
4. C0: the corrected reading of K5. **Applied on the reviewer's ruling**, flagged.
5. E5: extract the coefficient of the model's vacuum non-linearity and compare it with Euler–Heisenberg. Not
   done; it is the first thing I would ask the author for, because it is the only place in the new packs
   where the model might say something the status quo does not, and be checked.
6. D2, D3, G2: own calculations of the quadrupole decay, the post-Keplerian parameters and frame dragging. Not
   done, and not worth doing by retyping: they are borrowed from the status quo and flagged. They become the
   fork's only when they come out of a field equation of the medium that is not simply Einstein's adopted.
7. L1 and E3 (a defect solution) are the real research programme: without a stable defect of the field
   equation, the contraction of rods, the electron's moment, the charge quantum and the quantum of action all
   remain assertions.

## Where the fork stands on the board tonight, in one sentence

On the mean over packs the fork stands above every other alternative row, and none of that lead is its own: it is
general relativity's cells (F2), MOND's law (F1), special relativity's and Maxwell's cells (R and chain E) and
rh-ct's expansion law, each adopted and marked. The board's column for what a row adds reads 0% for it.

The numbers of the final board: generated 2026-12-16T06:14:34+0000, commit 4903aae; 165 evals, 84 counted: mean closeness over
the counted packs 48.1% (the next alternative row, `superfluid-dark-matter`, 44.2%; above the fork are only the
status quo, its part `lambda-cdm` and fixtures); 43 of 84 counted evals answered; 27 firm passes, of which the
board counts 26 as not the fork's own and 1 as its own (the distance ladder, with K fitted by the author to those
supernovae); 2 marginal passes (galaxies); 1 TENSION; 13 FAIL; 41 out of scope. By pack, counted evals (firm passes
/ FAIL): gravity 6 (6 / 0), lorentz 7 (7 / 0), dynamics 7 (6 / 1, the quadrupole), cosmology 9 (4 / 2),
electromagnetism 7 (3 / 2), galaxies 3 (1 / 0, two marginal), quantum 9 (0 / 4), atomic 7 (0 / 2), particle 18
(0 / 2), mechanics 3 and nuclear 8 (nothing answered). The counts in the headings of "Pack by pack" above are
those of the board before the night's work, as that section says.

## What the board would look like if every step succeeded

Gravity, dynamics, lorentz, electromagnetism, devices, mechanics: passing, **with the status quo's numbers**,
because Lovelock's theorem and Maxwell's equations leave no others. Quantum and atomic: passing only by
becoming wave mechanics, with Bell-type evals passing only if locality (K1) is given up. Galaxies: MOND's
cells with a0 computed. Cosmology: failing on the expansion history unless a matter term is added. The
model's own, checkable content would then be three statements: a0 = c²/(2πK); whatever E5 yields; and
whatever a defect solution (L1, E3) yields for g and for the charge. That is a small core. It is also a
definite one, and a research plan that aims at those three is worth more than a board of borrowed passes.
