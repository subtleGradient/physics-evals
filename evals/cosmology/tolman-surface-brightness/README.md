# cosmology/tolman-surface-brightness

**Shown, not counted. A record of a dispute, not a test.**

**Question.** Two galaxies identical in every intrinsic respect, one near and one far. By what power n of
(1 + z) is the bolometric surface brightness of the far one lower?

**Why it is here.** It is the oldest proposed test of whether the redshift is an expansion (Tolman 1930). In
an expanding universe surface brightness falls as (1 + z)⁻⁴: one factor for the energy of each photon, one for
their rate of arrival, two for the apparent area. If the redshift is an energy loss in a static Euclidean
space only the first factor is there: n = 1. A difference of three in the exponent is a factor of 64 at
z = 3. Both camps have published the test from Hubble Space Telescope data and both report success. The
upload folder `06_arxiv-alt-cosmologies/static-plasma-cosmologies` holds one paper from each.

**Data.**

1. *Lerner, Falomo and Scarpa 2014 (arXiv:1405.0275), for the static universe.* Eight pairs of samples of disk
   galaxies, one from GALEX (z = 0.03–0.14) and one from the Hubble Ultra Deep Field (z = 1.0–5.2), observed at
   the same rest-frame ultraviolet wavelength and matched in absolute magnitude. Their Table 5 gives the
   difference of mean surface brightness of each pair in AB magnitudes, from −0.18 to +0.31 mag/arcsec², with a
   χ² for each; their summary is 0.027 ± 0.033 mag/arcsec²: no dimming in AB units, that is n = 1. The tables
   are read from the PDF by `data/tolman-surface-brightness/extract_lerner_tables.py`.
2. *Lubin and Sandage 2001 (arXiv:astro-ph/0106566), for the expansion.* Thirty-four early-type galaxies in
   three clusters at z = 0.76, 0.90 and 0.92, compared at fixed Petrosian radius with nearby ellipticals:
   n = 2.59 ± 0.17 in the R band and 3.37 ± 0.13 in the I band (for q₀ = ½), before correcting for the ageing
   of the stars. Typed in `lubin_sandage2001.yaml` with pages.

**What the theory sees.** Pairs of redshifts. It returns n for identical objects.

**Error model (fixed before any theory was run; partly ours).** Case 1: n = 1 + Δμ/(2.5 log₁₀[(1 + z_high)/
(1 + z_low)]) for each pair, with the error of Δμ recovered from the printed χ² (|Δμ|/√χ²). Case 2: the two
printed exponents with their printed errors. No allowance for evolution in either. PASS for χ²/dof ≤ 2,
TENSION to 4, FAIL beyond, over the ten numbers together.

**What to expect, and what it means.**

| | case 1 (UV disks, n ≈ 1) | case 2 (cluster ellipticals, n ≈ 2.6–3.4) |
|---|---|---|
| expanding, n = 4 | fails by about 3 in the exponent: needs disks of fixed UV luminosity to have been (1 + z)³ brighter per unit area | fails by 0.6–1.4: the amount passive stellar ageing gives, say Lubin and Sandage |
| static with energy loss, n = 1 | passes with no evolution | fails by 1.6–2.4 the wrong way: ellipticals would have to have been *fainter* when their stars were younger; "ruled out at better than 10σ", say Lubin and Sandage |

Last run (2026-12-15), χ² by case (8 and 2 numbers):

| rows | case 1 | case 2 | verdict on the ten numbers |
|---|---|---|---|
| n = 4: status-quo, milne, dirac-milne, elastic-spacetime, timescape | 4,890 | 92.3 | FAIL, χ²/dof 498 |
| n = 1: tired-light, static-plasma-cosmology | 9.0 (the paper's own total, 9.04) | 419.9 | FAIL, χ²/dof 42.9 |

Every row fails, as the eval's note said it would.

Neither failure is a refutation as the eval stands, because the eval leaves out the one thing both sides
argue about: how galaxies change. What can be said is narrower. The static reading needs no evolution for
ultraviolet disks over twelve billion light-years and an implausible one for ellipticals. The expanding
reading needs a strong evolution of disk sizes or star-formation densities, which its practitioners report
independently (from memory, unchecked; no such paper is in the upload folder), and an ordinary one for
ellipticals. A theory row that wants to pass both cases must bring a model of galaxy evolution and be
scored on that model elsewhere.

**Who is favoured by this eval existing.** Nobody on the count (it is not counted). On the page, static
models show a pass on case 1 that expanding models cannot show without evolution; that is the strongest
published argument for the static side and is owed a place. Case 2 is the mirror. The time-dilation eval
(`cosmology/supernova-time-dilation`), which needs no model of evolution, is the counted test of the same question.

**Known weaknesses.** The assumption of no evolution, above all. The errors of case 1 are recovered from
rounded numbers. Each analysis selected its galaxies with its own distance scale. Two bands of case 2 are
scored as independent though they are the same galaxies.
