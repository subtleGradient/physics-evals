# pk-decisive, session 3: the decisive tests for static universes and for MOND's external field

Helper pk-decisive, 2026-12-16 (UTC). Sources: `~/Uploads/06_arxiv-alt-cosmologies/static-plasma-cosmologies` and
`~/Uploads/02a_, 02b_arxiv-modified-gravity-dark-sector/mond-aqual`. Eight evals, four of them counted; every eval was
committed red (spec, error model, theory-laden list, selftest) before any theory was run against it.

## What was added

| eval | data | numbers | counts | observable (new) |
|---|---|---|---|---|
| `cosmology/supernova-spectral-aging` | Blondin et al. 2008 (arXiv:0804.3595), Table 3 | 35 aging rates, 30% held out | yes | `cosmo.time_dilation` |
| `cosmology/supernova-time-dilation` | White et al. (DES) 2024 (arXiv:2406.05050), abstract and p.9 | 1 (the exponent b) | yes: other supernovae, other instrument, other clock | `cosmo.time_dilation` |
| `cosmology/cmb-spectrum-firas` | Fixsen et al. 1996 (arXiv:astro-ph/9605054), Table 4 | 43 (the monopole spectrum) | yes | `cmb.monopole_spectrum` |
| `dynamics/saturn-external-field-quadrupole` | Hees et al. 2014 as quoted in arXiv:1510.01369, Eq. 13 | 1 (Q2) | yes | `orbit.external_field_quadrupole` |
| `galaxies/wide-binaries-chae2023` | Chae 2023 (arXiv:2305.04613), Table 2 | 2 | no: disputed | `binary.internal_acceleration_ratio` |
| `galaxies/wide-binaries-banik2024` | Banik et al. 2024 (arXiv:2311.03436), Table 3 and Eq. 39 | 1 | no: disputed | `binary.internal_acceleration_ratio` |
| `cosmology/tolman-surface-brightness` | Lubin & Sandage 2001 (arXiv:astro-ph/0106566), Eq. 7 | 2 | no: the verdict is set by an evolution assumption (settled with audit-evals-a before any run) | `cosmo.surface_brightness_dimming` |
| `cosmology/tolman-uv-surface-brightness` | Lerner, Falomo & Scarpa 2014 (arXiv:1405.0275), Table 5 | 8 | no: the static side's own reduction, the mirror of the line above (the lead's word) | `cosmo.surface_brightness_matched_pairs` |

Data are vendored under `data/supernova-time-dilation`, `data/firas-monopole`, `data/cassini-quadrupole`,
`data/wide-binaries`, `data/tolman-surface-brightness`, each with a PROVENANCE.md. The two tables (Blondin's Table 3, Fixsen's Table 4) were extracted
from the PDF text by a regular expression, not retyped, and each has a check script that reproduces numbers the
paper prints elsewhere (χ² = 27.0 and 150.3; χ² = 46 and 50 ppm). The other typed numbers (about ninety, with page
references in the YAML files; the Tolman file has its own consistency script) await a second reader.

Answers, all as additive files (a new `modules/<x>.py` and `observables.d/<x>.yaml`; no existing file of any row edited):

| row | files added | status declared |
|---|---|---|
| `status-quo` | time_dilation, cmb_spectrum, wide_binaries, external_field_quadrupole, surface_brightness, uv_surface_brightness (declines, with the reason) | derived, chains written in the modules; the Tolman answer takes its evolution term from the eval and says so |
| `tired-light` | time_dilation, surface_brightness (derived from its postulates), sky_spectrum (postulated, `stated: false`: our inference) | one new `measured` parameter, transparent_to_redshift = 6.34, with its file |
| `lerner-static-euclidean` | time_dilation (derived, `stated: false`), surface_brightness and uv_surface_brightness (its source's law, distance and statement on evolution) | |
| `milne`, `rh-ct` | time_dilation, surface_brightness, uv_surface_brightness (declines, with the reason) | derived; evolution term from the eval |
| `mond` | external_field (wide binaries), solar_quadrupole (Cassini) | postulated: Milgrom's QUMOND field equation is adopted for the external-field effect and named; two check scripts in derivations/ |
| `wien-1896`, `rayleigh-jeans` | sky_spectrum | their laws at the given temperature |

No new theory row was created: the famous failures these evals need (tired light, Wien, Rayleigh–Jeans, MOND with
the interpolating function of the radial acceleration relation) were rows already.

## Numbers from the last run

`./pe run -t <rows> -e <the six evals> --no-board -q -j 1`, with probes, 2026-12-16 04:26 UTC.

| eval | status-quo | others |
|---|---|---|
| supernova-spectral-aging | PASS, χ²/dof 0.77 | milne, rh-ct: the same answer. tired-light, lerner-static-euclidean: FAIL, 8.2σ |
| supernova-time-dilation | PASS, 0.2σ | milne, rh-ct: the same. tired-light, lerner-static-euclidean: FAIL, 66.9σ |
| cmb-spectrum-firas | PASS, χ² = 44.8 for 43 | wien-1896, rayleigh-jeans, tired-light: FAIL by factors |
| saturn-external-field-quadrupole | PASS, 1.0σ | mond: FAIL, 8.4σ (2.8 × 10⁻²⁶ s⁻² against (3 ± 3) × 10⁻²⁷) |
| wide-binaries-chae2023 (not counted) | FAIL, 9.4σ | mond: TENSION, 3.5σ |
| wide-binaries-banik2024 (not counted) | PASS, 0.4σ | mond: FAIL, 13.8σ |
| tolman-uv-surface-brightness (not counted) | OUT OF SCOPE (needs a size evolution of galaxies no row computes) | lerner-static-euclidean: PASS, χ² 9.03 for 8, by construction of the reduction. tired-light: FAIL, 9.1σ (its own distance law). milne, rh-ct: out of scope |
| tolman-surface-brightness (not counted) | PASS, 2.6σ | milne, rh-ct: PASS, 2.7σ (marginal). lerner-static-euclidean: TENSION, 4.5σ. tired-light: TENSION, 5.0σ. With the evolution systematic uncorrelated between the bands: 0.7 to 1.0σ, 1.9σ, 3.1σ |

Flags from the probes: `insensitive` on every answer that is a constant by derivation (aging rate 1 of the static
rows; the exponent b of every row; the status quo's ratio 1 for binaries); `implied` on the two `stated: false`
answers. No `lookup-like`. The answer scan (`./pe scan`) reads the oracle's results, which do not exist for
the new evals until the lead's full run; by reading, no file added here contains a number it is scored on.

## What is honest to claim

- The time-dilation evals separate expansion from a static universe with tired light, at 8σ with a holdout and at
  67σ with one number. They separate nothing else: every expanding metric gives 1/(1 + z) exactly, so the three
  passes (status-quo, milne, rh-ct) are one answer.
- The FIRAS eval scores the published residual spectrum, so the limits on y and μ are used as measured values
  with errors and not as limits, and not twice. It needs a quantum of radiation and a cosmology in one answer.
  The status quo's pass consists of two textbook results; the distortions the standard model itself predicts are
  below the errors and are not computed.
- The `mond` row fails the Cassini quadrupole at 8.4σ. That is the result published for its interpolating function
  (the source's ν̂₁; its Table 2), reproduced here with the row's own a0; it is a failure of that function, which the
  row needs for galaxies, not of every MOND function (the source finds a family that passes).
- Wide binaries decide nothing on this board. Both analyses are shown, neither is counted, and every row fails
  one of them. One thing the pair adds: `mond` is in 3.5σ tension with the analysis that favours MOND, because its
  boost at g_N ≈ 10⁻⁸·⁹ m/s² is 3.6% where Chae measures 12 ± 3%.

- The Tolman eval ranks expanding rows above static ones and separates none of them firmly. With the paper's
  statistical errors alone every row, the status quo included, is at 3σ or worse; the expanding rows pass
  because they are handed an evolution correction with a wide error from outside.

## What is not honest to claim

- That the Tolman eval refutes a static universe. It does not, and its README says so in its first line; the
  time-dilation evals carry that conclusion.
- That the ultraviolet Tolman eval refutes expansion, or that the static row's pass there is a success: it is the
  static side's own reduction of its own samples, and the expanding rows are out of scope in it.

- That tired light "predicts" the FIRAS answer given here. Zwicky's hypothesis predates the background; the answer
  is the row's postulates plus two statements added by us (thermal emitters; transparency to z = 6.34), declared
  `stated: false`, in the case most favourable to the row.
- That the status quo "passes Cassini at 1σ" as a success: 1σ is the distance of the measured central value from
  zero. Its answer is 10⁻³⁰ s⁻², four orders below the error.
- That the DES eval is probed: it has one number and constant inputs; the answer scan is its only protection.
- That the Cassini number was read from its source: the primary paper is not on this machine.

## Lines for the pack READMEs (not my paths)

- `evals/cosmology/README.md`, table "What is asked": *Do distant clocks run slow by (1 + z)?* counted:
  supernova-spectral-aging, supernova-time-dilation. *Is the background a black body at every frequency?* counted:
  cmb-spectrum-firas. *How does surface brightness fall with redshift?* shown, not counted: tolman-surface-brightness
  (and never as a refutation of a static universe: the reviewer's condition).
- `evals/galaxies/README.md`: wide-binaries-chae2023 and wide-binaries-banik2024, `binary.internal_acceleration_ratio`,
  1 case · 2 points and 1 · 1, counts: no (disputed).
- `evals/dynamics/README.md`: saturn-external-field-quadrupole, `orbit.external_field_quadrupole`, 1 · 1, counts: yes.
- Parts of the status quo (`sync_from_status_quo.py`, the lead's): time_dilation belongs to `lambda-cdm` (a
  Robertson–Walker metric), and so does surface_brightness; wide_binaries and external_field_quadrupole to `general-relativity` (its Newtonian limit
  and the strong equivalence principle); cmb_spectrum to no single part, since it needs Planck's distribution and
  the expansion together. That last cell is out of scope for every part, which is what a two-sector eval should show.

## What a classical continuum model of space has to say to each eval

*Time dilation.* If light is a wave in the medium, wave crests are conserved in flight. A source that emits N
crests in an interval Δt is seen to deliver N crests, and if each arrives with its frequency lowered by (1 + z)
they take (1 + z) Δt to arrive. So a continuum model in which the redshift is a property of the propagating wave
gets b = 1 for free, provided the redshift comes from the optical path between source and observer growing with
time; a static optical path gives no redshift at all. What it cannot be is tired light: an energy loss per
distance with the crest count intact and no dilation is not available to a classical wave. The row has to say
which of the two it is, and if it has a static medium with a redshift, where the crests go.
*The FIRAS spectrum.* Two things. A classical continuum in thermal equilibrium has Rayleigh's spectrum
(equipartition), which fails this eval by factors; the model needs the quantum of radiation as a postulate and
must say so. And the redshift must act on all wavelengths alike with the number of photons per mode conserved,
or a Planck curve does not stay one; the model's answer to cosmology/cmb-temperature follows from the same statement.
*The Tolman test.* The same crest counting gives a wave model two of the four factors of (1 + z) (energy and
arrival rate); the other two are geometry, the source having been closer when the light left, and exist only if
distances between source and observer grow. So the model's exponent is 4 if its optical path grows because
space does, and it has to say what else it could be. Either way the eval cannot hold it to that: the answer is
dominated by how much the stars of the comparison galaxies have faded.
*The Cassini quadrupole and wide binaries.* A continuum model whose galaxy law switches on below an acceleration
scale has to say what the acceleration is measured against. If it is the acceleration relative to the medium
(the natural reading when the medium has a rest frame), the Galaxy's field acts inside the solar system and
inside a binary: the model then predicts a quadrupole of order a0^(3/2)/√(GM), about 10⁻²⁵ s⁻², times a number set
by how fast its law returns to Newton above a0, and Cassini allows only a few per cent of that. If instead only
the internal acceleration counts, the solar system is safe, binaries wider than about 7 kAU are in the full
low-acceleration regime with a boost larger than MOND's, and the model fails Banik's analysis by more than
`mond` does while fitting Chae's no better. Either way the model must print its interpolating law at 10⁴ a0,
not only at a0.

## What I would do next

1. One Tolman eval instead of two one-sided ones: it needs per-galaxy photometry for both papers' samples and a
   size and luminosity evolution from a source that does not assume the answer (see the data list).
2. `milne`, `rh-ct`, `eds`, `w0wa-cdm`, `timescape` on cmb.monopole_spectrum and cosmo.time_dilation (their owners).
3. The status quo's own y and μ (reionization, clusters, Silk damping), so that a future spectrometer eval has
   a row that computes them.

## Data that would change these evals

- The per-supernova light-curve widths of the DES analysis (the paper's data release; Fig. 8 is a figure here):
  1504 numbers with errors and a holdout instead of one fitted exponent.
- The two wide-binary catalogues with per-binary masses, separations, relative velocities and their errors
  (Chae's 26,615 and Banik's 8,611), or the Gaia DR3 wide-binary catalogue of El-Badry, Rix & Heintz 2021 itself:
  one selection and one error cut applied to both would turn a disputed pair into one counted eval.
- Hees, Folkner, Jacobson & Park 2014 (Phys. Rev. D 89, 102002), the primary Cassini paper.
- The FIRAS monopole spectrum file with the channel covariance, and the 2009 recalibration of its temperature.
- For the Tolman test: the per-galaxy tables behind Lubin & Sandage (their Papers I to III) and behind Lerner,
  Falomo & Scarpa (HUDF and GALEX magnitudes, radii, redshifts), and a measured size-luminosity relation of
  galaxies against redshift.
