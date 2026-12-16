# Session 3, helper pk-gravity2b: evals from the gravity-test, Lorentz and extra-dimension papers

Source folders: `Uploads/03a_arxiv-gravity-tests-lorentz-extra-dims` (23 PDFs) and
`Uploads/03b_arxiv-gravity-tests-lorentz-extra-dims` (4 PDFs). They contain papers only, no data
files. Five of the papers tabulate or state measured numbers that no eval used; each became an eval.

## 1. What is committed

| eval | source (file, place) | scored numbers | counted | first run |
|---|---|---|---|---|
| gravity/short-range-inverse-square | Kapner et al. hep-ph/0611184 p.4; Lee et al. 2002.11761 p.5 | 2 | yes | status-quo PASS 0; large-extra-dimensions-add-1998 FAIL χ²/dof 1584; gravity-cutoff-dark-energy-length TENSION 3.84 |
| lorentz/vacuum-dispersion-lhaaso | LHAASO 2402.06009 Table I | 2 | yes | status-quo PASS 0.003; lqg-linear-dispersion FAIL 103.5 (TENSION 2.1 on the Fermi eval); ether-lattice FAIL |
| dynamics/pulsar-white-dwarf-orbital-decay | Gupta et al. 2104.04596 Table 1; Will 1403.7377 pp. 71–73 | 3 | yes | status-quo PASS 0.12; newton FAIL 31; brans-dicke FAIL 4 × 10⁶ |
| dynamics/gw-graviton-mass | LVK 2112.06861 Table VII | 1 | yes (ruled by audit-evals-a) | status-quo PASS 1.06; nobody else answers |
| lorentz/fine-structure-drift | Will 1403.7377 Table 1 | 4 | yes | status-quo PASS 0.009; gamow-1967-varying-charge FAIL 3 × 10¹² |

New rows (kind historical): `large-extra-dimensions-add-1998`, `gravity-cutoff-dark-energy-length`,
`gamow-1967-varying-charge`. Additive files in existing rows: `status-quo` (four modules and
fragments: short_range_gravity, white_dwarf_binaries, gw_dispersion, constants_drift), `newton` and
`brans-dicke` (white_dwarf_binaries; with the lead's permission). New observables:
`gravity.yukawa_strength`, `binary.orbital_decay_from_masses`, `gw.dispersion_amplitude`,
`constants.alpha_drift`; `lorentz.photon_time_of_flight` is reused. Every eval passes
`./pe selftest`, has a `check_typed_numbers.py` that finds each typed number on its stated page, and
was committed before any theory was run against it, with one exception stated in the README of
dynamics/gw-graviton-mass (the status quo's zero was run a minute before the commit; the eval's
scoring files were not changed afterwards).

## 2. What is honest to claim, and what is not

- **Claimed.** Three of the five evals reject a famous or published rival that the board could not
  reject before: two large extra dimensions at 1 TeV (by the experiment built to look for them);
  linear vacuum dispersion at the Planck energy (TENSION on the Fermi data, FAIL on LHAASO's);
  dipole gravitational radiation at a coupling of order one, and no radiation at all (pulsars with
  white-dwarf companions).
- **Not claimed.** That the short-range eval constrains "string theory" or extra dimensions in
  general. It has two numbers. It rejects one parameter choice of one model; a fundamental scale
  above about 1.6 TeV in the same formula escapes it. The published exclusion curves would do far
  better and are not on this machine in numbers.
- **Not claimed.** That dynamics/gw-graviton-mass ranks anything. No row fails it.
- **Not claimed.** That lorentz/fine-structure-drift is a two-sector calculation for the status quo.
  It is a postulate there. It is a two-sector question for any row with an evolving medium.
- **Error models are ours in four of the five** (limits turned into Gaussians; a Gaussian
  reconstructed from two one-sided bounds; a scale factor for two discrepant results). Each is written
  in `theory_laden` and the verdicts there are bands in χ²/dof. Only the pulsar eval uses published
  1σ errors as they stand.
- **Secondary sources.** The pulsar eval and the drift eval are typed from papers that quote the
  measurements, not from the papers that made them.
- **One reading against a printed caption** (LVK Table VII, which column is which sign), with two
  internal checks; agreed by the reviewer and recorded.
- **From memory, and marked so:** the strength 4/3 per Kaluza–Klein mode beyond the one printed value
  it reproduces (8/3); the whole history of the Gamow row; the statement that the J0348+0432 and
  J1012+5307 decays are intrinsic values.

## 3. Theories these papers test or propose that are not rows on the board

Each with the one formula that makes it testable here, and where the formula is printed.

| theory | paper in the folder | testable formula | eval that tests it | what to expect |
|---|---|---|---|---|
| Hořava–Lifshitz gravity (low-energy, "healthy" extension) | horava-lifshitz/src__0901.3775, src__0909.3525, crit__1711.08845 | tensor speed c_T² = 1/(1 − β) (1711.08845, Eq. 4); preferred-frame parameters α₁, α₂ as functions of (α, β, λ) | dynamics/gw170817-speed; dynamics/preferred-frame-gravity | \|β\| ≲ 10⁻¹⁵ after GW170817 (same paper); a row at a definite (α, β, λ) of order 0.01 would fail the speed eval exactly as einstein-aether-2008 does |
| Hořava–Lifshitz, ultraviolet | the same | ω² = c²k² + k⁴/M² + … (higher-order dispersion of all three modes) | dynamics/gw-graviton-mass, unscored α = 4 question | passes trivially: the table bounds M only above about 0.01 eV |
| dRGT massive gravity, bimetric gravity | massive-bimetric-gravity/src__1011.1232, rev__1401.4173 | E² = p²c² + m_g²c⁴, i.e. A₀ = (m_g c²)² | dynamics/gw-graviton-mass | PASS for m_g < 1.7 × 10⁻²³ eV; at the mass wanted for cosmic acceleration (ħH₀/c² ≈ 10⁻³³ eV) it is ten orders below the bound |
| Horndeski and beyond (quartic and quintic galileons, Fab Four, …) | scalar-tensor-horndeski/crit__1710.05877, 1710.05893, 1710.05901, 1710.06394 | c_T² = 1 + α_T (1710.06394, p.1) | dynamics/gw170817-speed | \|α_T\| ≲ 10⁻¹⁵; a self-accelerating quartic or quintic galileon has α_T of order one today (to be read from 1710.05901 before a row is written) and fails |
| f(R) gravity | scalar-tensor-horndeski/rev__0805.1726 | equivalent to Brans–Dicke with ω₀ = 0 and a potential; the scalar of mass m adds a Yukawa term of range ħ/mc to the Newtonian potential (the review's footnote 16) | gravity/cassini-shapiro-delay if the scalar is light (γ = 1/2); gravity/short-range-inverse-square if it is heavy | a light scalar fails Cassini; a heavy one needs range below about 40–56 µm if its strength is of order one (the strength 1/3 is from memory; read it from the review before a row is written) |
| Randall–Sundrum warped dimension | extra-dimensions/src__hep-ph_9905221 | masses set by e^(−k r_c π) with k r_c ≈ 50: spin-2 resonances at the TeV scale, no deviation of gravity at laboratory distances | none on the board (would answer 0 to gravity/short-range-inverse-square); a collider eval of di-lepton or di-photon resonances would test it | out of scope today |
| Large extra dimensions with n ≥ 3, or n = 2 at a higher scale | extra-dimensions/src__hep-ph_9803315 | R ~ 10^(30/n − 17) cm × (1 TeV/m_EW)^(1+2/n) | gravity/short-range-inverse-square | n = 3 at 1 TeV gives R ~ 10⁻⁷ cm: answers 0, PASS; tested only by colliders and supernovae |
| "Fat graviton" (Sundrum) and extra time dimensions (Dvali, Gabadadze, Senjanović) | described in extra-dimensions/crit__hep-ph_0611184, p.1; their own papers are not here | gravity weakens below (ħc/ρ_d)^(1/4) ≈ 85 µm | gravity/short-range-inverse-square | the benchmark row gravity-cutoff-dark-energy-length stands in for the first (TENSION by construction); no formula on this machine for the second |
| Quantum-gravity vacuum dispersion as a generic claim (Amelino-Camelia, Ellis, Mavromatos, Nanopoulos, Sarkar) | lorentz-violating-qg/src__astro-ph_9712103 | c²p² = E²[1 + ξE/E_QG]: v ≈ c(1 − ξE/E_QG) | both vacuum-dispersion evals | this is the parametrization that the existing row lqg-linear-dispersion implements with ξ = 1 at the Planck energy; a separate row would duplicate it |
| Standard-Model Extension (a framework, not a theory) | lorentz-violating-qg/rev__gr-qc_0502097 (Table 1), rev__1304.5795 (Table 2) | coefficients c_μν, κ̃ of Lorentz-violating operators | lorentz/light-speed-isotropy, lorentz/electron-isotropy | already the language of those two evals |
| Einstein-aether with neutron-star sensitivities | einstein-aether/test__2104.04596 | dipole term of dP_b/dt with the sensitivity of their Eq. (82) | dynamics/pulsar-white-dwarf-orbital-decay | rows exist (einstein-aether, einstein-aether-2008) and do not answer the new observable yet; the formula is on disk |

Existing rows that could now say something and do not: `string-theory` abstains on
`gravity.yukawa_strength`. The honest answer there is a reason, not a number: the sizes of the
compact dimensions and the masses of the moduli are not fixed by the theory.

## 4. What a classical continuum model of space would have to say about each eval

*Short-range inverse-square law.* If gravity is a static field of the medium obeying Poisson's
equation in three dimensions, the inverse-square law holds down to whatever microscopic length the
medium has (a healing length, a core size, a lattice spacing), and that length must be below about
40 µm if the departure there is of gravitational strength. A model with a *fourth space dimension*
has a sharper problem: if the field lines of a mass can spread into the fourth dimension over a
thickness w, the force steepens towards 1/r³ for separations below w, exactly as for one compact
extra dimension, and the 2006 experiment bounds that at 44 µm. Such a model must state the
thickness, or the mechanism that confines gravitational flux to three dimensions, as a postulate
with a number; "the fourth dimension is there but not felt" is the statement this eval tests.

*Vacuum dispersion (LHAASO).* A medium with structure at a length a carries waves whose speed
depends on wavelength, generically by (a/λ)² and, if the medium has a preferred handedness or a
first-order coupling, by a/λ. Light of 1 TeV from a billion light-years bounds a first-order effect
at a length ten times below the Planck length, and a second-order effect at about 10⁻²⁷ m. A
continuum model must either have no structure above those lengths or explain why light does not
feel it. A healing length set by galactic or laboratory scales is excluded for any medium whose
transverse waves are light.

*Pulsar–white-dwarf orbital decay.* The model needs waves that carry energy away from an orbiting
pair at the quadrupole rate, to 12%, and it needs *no* dipole term between a body bound by gravity
to 20% of its mass and one bound to 0.01%. In a continuum picture where bodies are sinks, sources
or defects of a flow, radiation by compression waves (a scalar) is the natural outcome and it comes
with dipole emission unless the strength of a body as a source is exactly proportional to its
inertia including its gravitational binding energy. That proportionality (the strong equivalence
principle) has to be derived or postulated; a scalar-wave model without it fails here by a factor
of hundreds, as Brans–Dicke does at small ω.

*Graviton mass.* Gravitational waves between 20 Hz and 1 kHz arrive in step after a billion
light-years. The medium's gravitational waves must be gapless to 2 × 10⁻²³ eV (no restoring force at
wavelengths shorter than about 10¹⁷ m) and their dispersion at short wavelength is only weakly
bounded (a length below about 20 µm for a quadratic term). This eval is easy for a continuum model
to pass and does not discriminate.

*Drift of the fine-structure constant.* If the electromagnetic constants are properties of the
medium (its permittivity, the charge of a defect), and the medium dilutes, cools or relaxes as the
universe expands, then α drifts at some fraction of the expansion rate. The measured fraction is
below 10⁻⁶. A continuum model must show that α is a ratio in which the state of the medium
cancels, and must do so in the same calculation that gives its cosmology. A polarizable-vacuum
picture in which the permittivity tracks the gravitational potential of the universe is the kind of
model this eval is aimed at.

## 5. Not built, and why

- **The exclusion curves |α|(λ) of both Eöt-Wash papers**: figures only. Lee et al. refer to
  Supplemental Material with the 95 torque measurements and the limits for each sign; not on this
  machine. Kapner et al. promise power-law constraints "as a separate publication"; not here.
- **Fermi GRB 090510 (0908.1832, Table 2)**: the same burst is one of the four in the existing
  lorentz/vacuum-dispersion-grb (a later analysis of the same photons). It would be counted twice.
- **The other seven dispersion powers of LVK Table VII**: typed, asked as unscored questions. The
  eight fits are one fluctuation of the same 43 signals seen eight times, and the correlations are
  not published.
- **The other tables of the LVK paper** (residuals, parametrized post-Newtonian deviations, remnant
  properties, ringdown, echoes): each is a statement in general relativity's own parametrization.
  The parametrized deviations (Table VI) could become an eval if rows can state their own
  post-Newtonian phase coefficients; none on the board does.
- **Gupta et al. Table 2 (α₁ from pulsars)**: posteriors inside Einstein-aether theory, not a
  measurement a rival can be asked about.
- **PSR J1141−6545 (Will, Table 8)**: a pulsar with a white dwarf on an eccentric orbit, a fourth
  case for the dipole test. Its masses come from the periastron advance and the Einstein delay
  *assuming general relativity*; to use it fairly the eval must hand over those timing parameters
  instead of masses, together with what the companion is. The numbers are on disk.
- **The weak coupling and the electron–proton mass ratio in Will's Table 1**: typed in
  data/constants-drift, not asked.
- **GW170817 and Will's other tables**: already used by existing evals.

## 6. Data the owner could supply

1. The Supplemental Material of Lee et al. 2020 (arXiv:2002.11761): the torques and the ± limits on α
   for the 66 ranges. With it the short-range eval goes from 2 numbers to a curve, and a theory
   could be fitted to the torques themselves.
2. Adelberger et al. 2007, "Particle-physics implications of a recent test of the gravitational
   inverse-square law" (power-law and specific-model limits from the 2006 data), and the review
   Adelberger, Heckel and Nelson 2003 (their ref. [2], where the strengths for compact dimensions are
   derived: it would remove the "from memory" on the 4/3).
3. The original timing papers: Freire et al. 2012 (J1738+0333), Antoniadis et al. 2013 (J0348+0432),
   Lazaridis et al. 2009 (J1012+5307), Bhat et al. 2008 (J1141−6545), for the kinematic corrections and
   the mass correlations.
4. The LVK data release behind Table VII (posterior samples of A_α per event and combined): it would
   give the correlations between the eight powers and allow all of them to be scored.
5. The triple system PSR J0337+1715 (Archibald et al. 2018; Voisin et al. 2020): the strong-field
   Nordtvedt test, the sharpest number in this subject, absent from the folder except as a citation.
6. MICROSCOPE's final result and the lunar-laser-ranging equivalence-principle papers are on the
   board already; for large scales, the E_G measurements (lensing against redshift-space
   distortions) and the growth-rate compilation fσ₈(z) would test gravity on cosmological scales,
   which these folders discuss (Horndeski papers) but do not tabulate.
7. Gamow 1967 and Dyson 1967 (Physical Review Letters 19), so that the historical row can cite files.

## 7. For the lead

- The pack READMEs (evals/gravity, evals/dynamics, evals/lorentz) have tables of evals that I did
  not edit (not my paths); they lack the five new rows.
- `general-relativity` (generated by derivations/sync_from_status_quo.py) should pick up
  gravity.yukawa_strength, binary.orbital_decay_from_masses and gw.dispersion_amplitude;
  constants.alpha_drift is a postulate shared by general relativity (local position invariance) and
  the Standard Model.
- Rows of other owners that could answer the new observables with formulas on disk: einstein-aether
  (pulsar–white-dwarf, Gupta Eq. 82), string-theory (a reasoned abstention on the Yukawa question),
  polarizable-vacuum and any evolving-medium row (the drift of α), fluid4d and the fork (the
  thickness of the fourth dimension).
