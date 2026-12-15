# Review of the evals and the theory implementations

Reviewer: qa-evals (independent). Written 2026-12-15 against commits 07d7c81 to 7b024ee.
Numbers come from the lead's full run `results/tmp/full2.json` (73 evals, 28 variants, commit
07d7c81 plus the galaxy and preferred-frame evals) and from my own runs
`results/tmp/qa-evals-*.json`. "Verified" below means I re-derived the number or re-ran the
script myself; "from memory" means I could not check it against a file in ~/Uploads.

## Summary

The evals are in good shape. Every data file I tested is reproduced byte for byte by its
extraction script, every SOURCES.md states where the data lean on a theory, and where a
tolerance is a judgment call the file says so, usually with the numbers that show what the
call decides. I found no number typed from memory without a flag. The weak points were in the
harness conventions the evals share (what counts as a null test, what anchors skill, what
counts as a pass) and in the README of claude-medium. Most of those were fixed in commit
7b024ee while this review was being written; I re-ran and confirmed the fixes listed as
"fixed" below. Eight findings remain open.

### Open findings, most important first

| # | severity | finding | smallest fix |
|---|---|---|---|
| 1 | medium | Two extrapolation evals now pass "within slack" where their SOURCES.md says they fail (standard on nuclear-binding-extrapolation: point p = 2.8e-72, verdict PASS‡; bethe-weizsacker on charge-radius-extrapolation: point p = 5.0e-4, PASS‡). | Add `slack: false` to the two eval.yaml files (run.py honours it since 7b024ee), or rewrite the two SOURCES.md paragraphs. |
| 2 | medium | sparc-rotation-curves: the 5 % velocity floor was chosen, by the eval's own account, as "the smallest round value at which the reference passes ... chosen knowing this table". The reference has 134 fitted numbers; MOND and claude-medium@capillary have none and fail at 5 %, pass at 7 %. | State the floor from a theory-free criterion (the file's own polynomial test gives 2 to 3 %) and accept `reference: null` if NFW then fails; or keep 5 % and print "floor-dependent verdict" beside the cells. |
| 3 | medium | A partial answer counts as a full PASS. ionization-energies-h-to-c: bohr and dirac PASS on 29 % of the points (the six one-electron ions, at a 5 % floor), binyamin-at on 52 %. They are in the pass totals. | Show "PART" in the cell and add "(n partial)" to the pass qualifiers in report.py. |
| 4 | low-medium | binyamin-at/theory.yaml says every pair of inequivalent statements in the sources is a variant. Three are not: the clock law Omega_local = alpha_s^2 Omega_0 (Cheat Sheet L2153-L2155), the n = 1 "compliance" binding energy (Cheat Sheet L4031; code path exists, no variant runs it), and the deuteron radius (2.208 fm in the script output, 2.1750 fm in Cavitation Mechanics L1126). | Reword the summary, or add the variants. The first would cost him two evals, see below. |
| 5 | low-medium | binyamin-at answers gravity.weak_field.acceleration_relation although the capability says a law that depends on more than the local g_bar should not; his zones are defined by G M_bar / r^2 with the total mass. It is scored FAIL on sparc-rar (chi2 102.7 / 14) under that reading. | Decline the capability (his own variables are asked in galaxy.rotation_curve and galaxy.outer_circular_velocity, where he fails and passes respectively), or keep it and say so in the leaderboard notes. |
| 6 | low | pe check asks that no noise draw comes within 1.5 sigma rms; the pass criterion is p >= 0.001. On gpb-frame-dragging one of 15 noise seeds lands at 2.16 sigma (p = 0.03) and would pass. About one seed in 20 does (verified by the width of the passing window in the log-uniform range). | In controls.py compare the best draw's p-value with pass_p; declare gpb-frame-dragging a weak test (a single 5 sigma detection). |
| 7 | low | binyamin-at fails hydrogen-gross-structure only because his hydrogen formula carries no reduced mass (faithful: his printed 1.6349e-18 J is the infinite-mass value), while the same section uses the reduced-mass factor for helium. | A line in the leaderboard notes. |
| 8 | low | claude-medium/README.md (new text, open problem 0) says the screened crossover "is one that published analyses disfavour". That rests on my recollection of Hees et al. 2016; I cannot check it here. | "may disfavour (from memory, unverified)". |

### Fixed in 7b024ee (re-checked)

- **Null-test label.** It was "zero in data space within 3 sigma rms". That labelled
  gama-lensing-rar a null test although no lensing at all scores chi2 = 104.6 on 15 points
  (p = 1.8e-15), labelled time-dilation-ives-stilwell a null test although "no time dilation"
  scores chi2 = 7.7e14, and missed gw170817-speed, where a lag of zero scores chi2 = 0. Now
  the zero answer is put to the eval as a theory and the eval is a null test if that passes.
  My re-run: gw170817-speed and nordtvedt-llr are labelled, the other two are not.
- **Skill anchor on logarithmic data.** "Zero" in ln G, ln t or log10 f is a choice of unit.
  It had set the anchor of the five lab evals (Maxwell element on shear-spectrum-dc704: skill
  0.09 with that anchor, 0.38 with the noise anchor). The zero answer now makes the logarithm
  non-finite and is ignored there.
- **Pass qualifiers.** The pass column now counts null, dagger and double-dagger passes. A pass
  whose predictive width exceeds three data sigma is marked double-dagger (standard on
  cmb-acoustic-scale: 0.9 sigma from a 0.03 % datum with a width of 31 sigma; a coincidence).
- **claude-medium README.** See the section on that theory.

## Method

For each domain: read eval.yaml, eval.py, SOURCES.md and the extraction script of every eval;
re-ran the extraction in a copy under /tmp and compared with data/ (never in the tree); looked
up a sample of raw numbers in the cited files; read the capability file for noise ranges; ran
the domain and read every verdict, the noise and zero baselines, and the fitted parameters;
read theories/standard/cap_<domain>.py and the binyamin-at file for the domain, and printed
the source line behind every permalink at upstream commit 1e07bee.

## Domain by domain

### nuclear (14 evals; two more being added)

Sound: `_tools/extract.py` reproduces all 15 data files byte for byte. Spot checks: AME 4He
7073.9156 keV per nucleon x 4 = 28295.6624 keV; IAEA radii of 4He and 40Ca; the 64Ge
replacement is asserted by the script and disclosed. The hash split, the gap 150 <= A < 200
and the removal of the alpha-conjugate nuclei from the training half do what the text says.
Dependence on theory is disclosed (isotope-shift radii use atomic theory; np cross sections
are the PWA93 analysis, flagged in eval.yaml). Floors (3 MeV, 0.5 MeV, 0.1 fm, 0.02 fm,
0.1 dex, 1 %) are declared numbers with reasons; the literature figures behind them are
flagged "from memory". Noise fails every eval by more than a decade.

Findings: open finding 1. Also, before the light-nuclei evals, only 4 + 6 of the 25 nuclides
of binyamin-at-tabulated were scored on binding energy, and the block scored beyond A = 4
(20Ne to 40Ca, rms residual 13 MeV) was its worst while its best (A = 6 to 14, rms 1.0 MeV)
was never asked; `light-nuclei-binding` and `light-nuclei-charge-radius` are being added for
that (not reviewed: unfinished when I stopped). The pass of binyamin-at-tabulated on
few-nucleon-charge-radius is marginal (chi2 15.7 / 4, p = 0.0034): it fails at pass_p = 0.01,
and with the experimental radii the manuscripts themselves compare with (2.128 fm for the
deuteron, Cavitation Mechanics L1213; 1.970 and 1.678 fm for 3He and 4He, Nuclear Geometry
L921 and L925) it has chi2 21.8, p = 2.2e-4; it rises to p = 0.06 if the deuteron radius
2.1750 fm of Cavitation Mechanics L1126 replaces the 2.208 fm of the script output. The table is a faithful copy of Nuclear
Geometry.tex L909-L925, L1302-L1324, L1469-L1481 (all 27 rows compared).

The floors exceed the real scatter of the reference (rms pull 0.44 to 0.71), so p-values are
1.000 and the chi-squared test has little power against a coherent miss. That is what lets
the slack rule of finding 1 absorb a 5 MeV offset on 468 nuclides with a rank-8 parameter
covariance of 0.6 sigma rms.

### particle (9 evals)

Sound: all nine extract.py reproduce data/ byte for byte; PDG lines 277-294 (pp) and 447-455
(pbar p), the ALEPH and ATLAS tables and the PDG pion and Higgs rows match. The covariance
choices for alpha_s are stated with their effect on the fitted alpha_s(m_Z) (0.1173, 0.1194,
0.1210 for the three defensible choices). The "round trip" by which ATLAS quotes alpha_s(Q)
is disclosed in the capability's `assumes`. The Higgs eval says that the reference fits the
mass there. theories/standard/cap_particle.py is what it claims; the typed coefficients of
the R ratio and the beta function are calculated, not measured, and documented; measured
masses are fixed parameters.

Notes: standard passes sigma-tot-pp-lhc at p = 0.037; 12 of its chi2 of 19.3 is the
ATLAS-TOTEM disagreement, which the eval discloses. The pion mass (1.3 ppm) and the Higgs
mass (0.1 %) are scored at measurement precision, so binyamin-at FAILS with skill 0.42 and
0.61 on statements its source offers as identifications to 0.34 % and 1.7 %. That follows the
suite's rule; the leaderboard text now says that FAIL with high skill means close.

### lab (5 evals)

Sound: all five extract.py reproduce data/. No theory enters the data. The error models are
built from repeat campaigns and are written down with their inputs. Three of five evals are
honestly declared open. The inputs eta and omega_peak of the shear evals are landmarks of the
spectra that are scored; the SOURCES.md says so.

Finding (fixed): the skill anchor, above.

### strong (6 evals)

Sound: the three check_sources.py scripts pass; I grepped Weisberg and Huang Table 2 and
Kramer et al. Table IV and Eqs. 35, 41, 44 myself (the corrected omega_dot 16.899806 and its
asymmetric error are right). The masses are nuisance parameters solved identically for every
theory. Model dependence is in eval.yaml for each eval, including the weakest point (the M87
mass prior was chosen after seeing which agreed). The polarisation score for mixtures is the
eval's own interpolation and is marked provisional.

Notes: a theory without gravitational radiation declines the three wave evals and is shown as
"no prediction" there; only the pulsar evals fail it. gw170817-speed is a null test (fixed).

### solar (12 evals)

Sound: numbers grepped in Will 2014 (gamma and beta bounds, 8.43 au, 1.6 R_sun), Everitt et
al., Touboul et al., Williams et al., Vasileiou et al. Table III, Fienga and Minazzoli Table
10. The adapters read gamma and beta off a static metric correctly (checked by hand: the
isotropic form gives beta = 0, advance 4/3 of Einstein's; the areal form is Schwarzschild).
Dependence on the standard framework is disclosed: deflection, Shapiro delay and Mercury are
published as gamma and beta and converted back; the central values of planetary-perihelia are
the Einstein values by construction (caveat in eval.yaml); GP-B uses the published prediction
times a ratio. These evals are exact for metric theories with a post-Newtonian limit and only
indicative otherwise; each SOURCES.md says which.

Findings: open finding 6. The Mercury datum has sigma = 3.0e-5 of the advance (0.0013 arcsec
per century) because it is the ephemeris bound on beta, not the older direct 0.04; no current
verdict depends on the difference.

### cosmology (8 evals)

Sound: all eight extract.py reproduce data/, including the 1590 x 1590 and 1820 x 1820
covariances. The compression of the supernova samples to nodes is theory-free and its effect
is tabulated. Bias corrections, peculiar-velocity corrections and the LambdaCDM origin of
theta_* are disclosed. Overlaps between train and test supernova samples are disclosed.
standard/cap_cosmology.py declares its measured inputs (omega_b, T_cmb, N_eff, z_*) and the
fitting formula for r_d.

Notes: the reference passes its own train eval narrowly (sn-pantheon-plus p = 0.0054, stable
under node spacing, disclosed) and bao-desi-dr2 at p = 0.039. binyamin-at fails sn-union3 at
p = 4.0e-4 and sn-des-dovekie at 2.1e-4, within a factor 5 of the line, and sn-pantheon-plus
at 5e-9, far from it. Theories that leave H0 free pass h0-distance-ladder by calibration
(dagger), which the pass column now shows.

### galaxies (5 evals)

Sound: all five extract.py reproduce data/. The train and test halves are disjoint sets of
galaxies. The bootstrap covariance, the fixed mass-to-light ratios and the profiled nuisances
are explained. kids-lensing-rar is honestly open.

Findings: open finding 2. Also: the function of mond@rar and claude-medium@capillary was
fitted by its authors to all 153 SPARC galaxies, so the test half is not out of sample for
the shape of those two rows (only a0 is refitted on the train half).

### atomic (8 evals)

Sound: `_tools/extract.py` reproduces every data file; ASD rows checked. Values that ASD
marks as calculated are flagged, their evals are provisional and their floors are set far
above the accuracy of the calculations. The floors form a ladder defined by pieces of the
standard theory; the README says so.

Finding: open finding 3.

### preferred-frame (6 evals), formal/

Not reviewed. All six ask gravity.ppn and are null tests.

## Theories

### standard

Each cap file states its approximation level and what is left out; I found no fitted number
that is not a declared parameter. Fixed measured inputs are in parameters.d. The only
parameters fitted on a test eval are the four effective-range lengths, on the fit-mask part
of np-total-cross-section. In galaxies the reference is an NFW halo with two free numbers
per galaxy and wide priors (134 in all, counted on the leaderboard).

### binyamin-at and binyamin-at-tabulated

Faithful: I printed the source line behind every permalink in cap_solar.py, cap_strong.py,
cap_cosmology.py, cap_atomic.py and the parameters.d files, and checked by hand those that
cap_particle.py and cap_galaxies.py cite in short form. Each states the formula attributed to
it. Readings that go beyond the text are labelled as judgment calls in the files (m_H from
mu_EW; H(z) for chronometers from the age-redshift relation; the helium closure used for
Z > 2; local g_bar in the galaxy zones).

Favourable to him and undisclosed on the leaderboard: the clock law alpha_s^2 is not run. By
its formula it gives twice the measured gravitational redshift and a time-dilation deficit
v^2/c^2; as a variant it would fail gravitational-redshift and time-dilation-ives-stilwell
(reasoned, not run). The harness also refits K/r_d where the manuscript fixes 30.24.

Unfavourable and disclosed only in the code: no reduced mass in hydrogen (finding 7); the
acceleration relation (finding 5). I ran the "compliance" ground-state variant in a copy:
hydrogenlike-ions-ground-state chi2 51.8 -> 35.3, no verdict changes.

Stated in the sources and not scored because no eval exists: g_A/g_V = 1.27541, the neutron
lifetime 880.5 s, m_n - m_p = 1.1832 MeV, the 3He-3H splitting, a_e = alpha/2pi, the
evolution a_0(z). The first would pass at present precision; the others would fail at
measurement precision with high skill.

### claude-medium

Derived in the code from medium.py: the static line element, and through the adapters the
shadow, redshift, geodetic precession, deflection, time delay and (since 7b024ee, for river
and elastic) the perihelion advance; the expansion rate; the capillary response and its
perihelion term (I checked -1.33 arcsec per century for a0 = 1e-10 m/s^2); "no frame
dragging" and "no decay" for the river.

General relativity typed in under a stated equivalence, each marked with ctx.assume: the six
post-Newtonian parameters of the elastic variant, the Lense-Thirring rate, the Nordtvedt
answer, all eight post-Keplerian outputs, the wave speed and the polarisation content.

README before 7b024ee overclaimed in four places, all corrected: "a single code core that
answers every capability"; "invisible in the solar system" for the screened crossover (the
external field of the Galaxy is neglected; for this class of law it induces a quadrupole
that is the known solar-system constraint: Milgrom 2009, Blanchet and Novak 2011, Hees et al.
2014 and 2016, all from memory); the screened crossover presented without saying that it is
the empirical fit to the SPARC data the galaxy evals score (on those evals the variant equals
mond@rar to twelve digits); and two cells of the comparison with Binyamin's model ("ether
drift: not addressed", where Preprint L2240 gives a contraction mechanism; "a0 asserted",
where Preprint L1674-L1678 argues it and fixes it with no free number).

Physics claims I checked and agree with: the river is Schwarzschild in Painleve-Gullstrand
form and flat FLRW for v = Hx; it has no waves, no decay and no frame dragging; fixing the
lapse removes the Hamiltonian constraint and leaves irrotational dust (Mukohyama 2009,
Chamseddine and Mukhanov 2013: attributions correct, from memory); the capillary law is
AQUAL in the weak field and of the Blanchet-Marsat type covariantly, has no cold component
and fails the supernova and BAO evals; the simple interpolating function fails Mercury. The
open problems listed are real; the list now includes the ones I found missing.

Remaining: open finding 8. The elastic variant's 0 fails reflect what it declines (galaxies,
the CMB) and what it calibrates (H0), not an advantage over the reference; the pass
qualifiers and "skill (all evals)" show that, "skill (attempted)" does not.

## Leaderboard

The columns do what LEADERBOARD.md says; I checked each against pe/report.py. Numbers that
could mislead: partial passes (finding 3); "skill (attempted)" ranks a theory that declines
hard questions above the reference (0.99 for elastic, 0.93 for standard); the two
rotation-curve verdicts that the floor decides (finding 2).

## Not done

- preferred-frame evals, the einstein-aether and brans-dicke baselines, formal/.
- The two light-nuclei evals (unfinished).
- The internals of theories/standard/atomic_*.py (read the headers only).
- The final full run: results/latest.json had not been regenerated when I stopped.
- The clock-law variant of binyamin-at was reasoned, not run.
