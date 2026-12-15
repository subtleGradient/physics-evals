# Galactic predictions drawn from the asymmetric-tensor manuscripts: outcomes

**Who registered these.** Not the author of the model. The predictions were extracted from
the manuscripts and registered, with decision rules and tolerances, by an auditor (Claude,
working for the repository owner) in the audited copy of the author's repository; the author
has not confirmed them. They were registered on the morning of
2026-12-15, before the datasets below were on this machine
(`empirical/prereg/registry.jsonl` at commit `a22fe63` of the audited copy; the
registry is hash-chained and is not modified here). Each one is evaluated **as
registered**: quantity, predicted value and decision rule are copied verbatim;
where the registration left a choice open (an estimator, a sample definition)
every reasonable choice is reported. The scripts read only vendored files under
`data/`; their outputs are stored next to them (`*.out`).

| id | quantity | predicted | measured | rule | outcome |
|---|---|---|---|---|---|
| PR-001 | BTFR zero-point A at slope 4 | 68.2 M☉ (km/s)⁻⁴ | 46.7–49.1 (log₁₀ A_obs/68.2 = −0.14 to −0.17) | FAIL if \|log₁₀(A_obs/68.2)\| > 0.11 | **not blind; for information only**: outside the registered 0.11 dex band, inside 0.2 dex (see below) |
| PR-002 | BTFR zero-point shift in log M_bar at fixed v, z = 0.9 and 2.3 | +0.279, +0.519 dex | −0.44, −0.27 dex (published); −0.46, −0.30 (recomputed, slope 4) | FAIL if off by more than 0.15 (z = 0.9) or 0.20 dex (z = 2.3) | **FAIL** |
| PR-003 | radius where the anomalous lensing of a 200 km/s galaxy ends | R_max = 2.8 Mpc | signal present at 16–20σ between 0.3 Mpc and 0.5 R_max; data end at 2.6 Mpc | FAIL if signal continues ≥ 3σ beyond 4.2 Mpc, or is already consistent with zero inside 1.4 Mpc | **undecided** (no failure in the testable clause) |
| PR-004 | face-on / edge-on ratio of anomalous lensing | 0.35 | — | FAIL if ratio > 0.70 at ≥ 3σ | **not decidable** with data on this machine |

## PR-001 — zero-point of the baryonic Tully-Fisher relation

**This is not a failed preregistered prediction, and must not be quoted as one** (independent
review, F15). Three reasons:

1. *It was not blind.* The registrant wrote in the registration itself that he recalled the
   published zero-point ("about 47 ± 6 for flattened discs"); log₁₀(47/68.2) = −0.16 is outside
   the band he then set.
2. *The band is the registrant's.* 0.11 dex combines 0.10 dex of mass-to-light with a range of H₀.
   With the 0.2 dex stellar-mass systematic that `galaxies/kids-lensing-rar` uses, the same
   measurement is inside the band, and `galaxies/sparc-btfr` scores the same formula PASS (χ²/dof 1.93).
3. *The rule fails standard MOND too.* a₀ = 1.2 × 10⁻¹⁰ m/s² gives A = 62.5, which is −0.11 dex
   from the data: for a disc the deep-limit zero-point carries a geometric factor of about 0.8
   that the point-mass form drops.

What can be said: the formula's zero-point is 0.15 dex from the SPARC value.

**Registered statement.** "Baryonic Tully-Fisher relation with slope exactly 4
and zero-point fixed by a_0 = c H0/(2 pi): M_bar = A v_flat^4 with A = 1/(G a_0).
For the sources' own H0 = 71.4 km/s/Mpc (R_h0 = 4200 Mpc), A = 68.2 M_sun
(km/s)^-4. No adjustable quantity."

**Decision rule.** "FAIL if the zero-point fitted to SPARC galaxies with slope
fixed at 4 (gas mass x 1.33, stellar M/L = 0.5 at 3.6 micron) satisfies
|log10(A_obs / 68.2)| > 0.11."

**Data.** `data/sparc/BTFR_Lelli2019.mrt` (Lelli et al. 2019): the 123 galaxies
with a measured flat velocity; baryonic masses with exactly the registered
conventions (bulges at 0.7).

**Result** (`pr001_btfr_zero_point.py`). log A = ⟨log M_b − 4 log V_f⟩:

| estimator | A_obs | log₁₀(A_obs/68.2) |
|---|---|---|
| unweighted mean | 48.5 | −0.148 ± 0.023 |
| error-weighted mean | 46.7 | −0.165 ± 0.017 |
| median | 49.1 | −0.143 ± 0.029 |

All three are outside the ±0.11 dex band: **FAIL**. The prediction puts 0.14 to
0.17 dex too much mass at a given flat velocity; read the other way, v⁴ = a₀ G M
needs a₀ ≈ 1.55–1.6 × 10⁻¹⁰ m/s² on these data, against c H0/2π = 1.10 × 10⁻¹⁰.

*Not the same question as the eval.* `galaxies/sparc-btfr` scores the same
formula galaxy by galaxy with the published velocity and mass errors and finds
χ²/dof = 1.93, inside its PASS band (≤ 2). The preregistered rule is about the
mean zero-point, which 123 galaxies fix to ±0.02 dex; the eval's χ² is about
individual galaxies, whose mass errors (up to 0.28 dex) absorb a 0.15 dex
offset. Both results stand; the preregistered one is the sharper test.

## PR-002 — evolution of the zero-point with redshift

**Registered statement.** "The acceleration scale falls with redshift as
a_0(z) = a_0/(1+z) (Preprint Sec. 11.6, three places), so at fixed flat rotation
velocity the baryonic mass on the Tully-Fisher relation rises by log10(1+z):
+0.279 dex at z = 0.9 and +0.519 dex at z = 2.3 relative to z = 0."

**Decision rule.** "FAIL if the measured zero-point shift between z = 0 and
z = 0.9 differs from +0.279 dex by more than 0.15 dex, or the shift to z = 2.3
differs from +0.519 dex by more than 0.20 dex."

**Data.** KMOS3D (Übler et al. 2017, arXiv:1703.04321): the paper's Table 2 and
text, typed into `data/kmos3d-ubler2017/paper_values.yaml` with pages, and the
per-galaxy table (VizieR J/ApJ/842/121, 135 galaxies). Local reference: the
SPARC galaxies of PR-001.

**Result** (`pr002_highz_tully_fisher.py`).

| measurement | z ≈ 0.9 | z ≈ 2.3 |
|---|---|---|
| predicted | +0.279 | +0.519 |
| published Δb (slope 3.75, vs Lelli et al. 2016) | −0.44 ± 0.05 | −0.27 ± 0.05 |
| published, without the pressure-support correction | −0.33 | −0.09 |
| recomputed from the table, slope 4, SPARC with v ≥ 112 km/s | −0.46 ± 0.05 | −0.30 ± 0.06 |
| recomputed, slope 3.75 | −0.44 ± 0.05 | −0.26 ± 0.06 |

Every row differs from the prediction by 0.6 to 0.8 dex, four times the allowed
tolerance, and has the opposite sign: **FAIL**. Our recomputation reproduces the
published shifts to 0.01 dex, which checks the reading of the table.

The registration noted that one box of the Cheat Sheet implies the opposite
redshift dependence (a₀ × (1+z)) and treated it as an erratum. For the record,
that reading predicts −0.279 and −0.519 dex; against the published −0.44 and
−0.27 it is off by 0.16 and 0.25 dex, also outside the registered tolerances,
though by little.

Caveats, none of which can move the result by 0.6 dex: the KMOS3D velocities
are maximum modelled circular velocities that include a pressure-support term,
not flat velocities; gas masses come from scaling relations (0.2 dex); the
galaxies are massive star-forming discs (log M_bar 9.8–11.6), compared with
SPARC galaxies of the same velocity range; stellar masses use a Chabrier IMF
while SPARC uses a 3.6 µm mass-to-light ratio of 0.5.

KROSS (Harrison et al. 2017; Tiley et al. 2019) is on this machine but gives
stellar masses only; it cannot decide a statement about baryonic mass.

## PR-003 — where the anomalous lensing ends

**Registered statement.** "The anomalous (non-baryonic) lensing and rotation
support of a disc galaxy terminates at R_max = v_rot/H0: 2.80 Mpc for v_rot =
200 km/s and H0 = 71.4 km/s/Mpc, with a terminal ring where the anomalous
deflection drops to zero."

**Decision rule.** "FAIL if stacked weak lensing around isolated galaxies with
v_flat = 200 +- 30 km/s shows the MOND-like excess surface density continuing at
>= 3 sigma beyond 1.5 R_max = 4.2 Mpc, or shows it already consistent with zero
(3-sigma upper limit below half the inner-profile extrapolation) inside
0.5 R_max = 1.4 Mpc."

**Data.** Brouwer et al. 2021, Fig. 3: excess surface density of isolated
KiDS-bright lenses in four stellar-mass bins, 15 radial bins from 0.035 to
2.6 Mpc, with covariance. The two heaviest bins have lensing speeds of 183 and
215 km/s inside 0.3 Mpc, within the registered 200 ± 30.

**Result** (`pr003_lensing_extent.py`).

- Second clause: between 0.3 Mpc and 0.5 R_max the signal is detected at 16σ
  and 20σ, at 1.44 ± 0.09 and 1.18 ± 0.06 of the inner isothermal level. It is
  not consistent with zero: clause not triggered.
- First clause: needs data beyond 3.9–4.5 Mpc. The profiles end at 2.6 Mpc.
  Not decidable. (Mistele et al. 2024 follow the signal to about 1 Mpc only.)

**Undecided**, with no failure in the part that can be tested. The caveat cuts
against over-reading even that: beyond 0.3 Mpc the authors estimate that missed
satellites raise the signal by about 30%.

## PR-004 — inclination dependence of the anomalous lensing

Needs galaxy-galaxy lensing stacked by disc inclination at matched baryonic
mass. The Brouwer et al. release splits lenses by colour and by Sérsic index,
not by inclination. **Not decidable** here. The related implementation choice
in `theories/asymmetric-tensor/modules/galaxies.py` (mean sin I = π/4 for
randomly oriented discs) makes that theory's `galaxies/kids-lensing-rar`
prediction 21% lower than an isotropic one.
