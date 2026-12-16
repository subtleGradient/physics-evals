# Theories found in the modified-gravity, dark-sector and alternative-cosmology uploads

Written by the helper th-modgrav, session 3 (2026-12-15).  Folders surveyed: `~/Uploads/02a_arxiv-modified-gravity-dark-sector`,
`02b_...`, `02c_...` and `06_arxiv-alt-cosmologies` (37 PDFs in 9 sub-folders).  Every PDF was converted with
pdftotext; title and abstract were read for all, and the pages that state a testable formula for the theories that
became rows.  File-name prefixes are the uploader's: `src__` a source of the theory, `crit__` a critique, `test__`
a measurement, `rev__` a review.  Page numbers in the rows' manifests and READMEs are pages of these PDFs.

The folders do not contain f(R) or screened scalar-tensor models, bimetric or massive gravity, fuzzy or
self-interacting dark matter, early or interacting dark energy, or steady-state and cyclic cosmologies, which the
brief listed as likely.  No row was written for a theory with no paper on this machine.

## What became a row

| folder | theory | papers on this machine | row | what is scored | verdicts (2026-12-15, no probes) |
|---|---|---|---|---|---|
| 06/timescape | Wiltshire's timescape cosmology | src gr-qc/0702082; test 1706.07236 (Dam, Heinesen, Wiltshire); test 2412.15143 (Seifert et al.) | `timescape` | the printed tracker solution (1706.07236, App. A): dressed distances and H(z) in the void fraction f_v0 and H0, both fitted (0.85, 72.0 since 2026-12-15, on the supernova nodes, chronometers and ladder; before that 0.71, 72.0 with the DESI DR2 BAO cell in the fit, which the row answers only as our inference) | supernova nodes: DES PASS (0.6 sigma), Pantheon+ PASS (2.1 sigma), Union3 PASS; chronometers PASS; ladder PASS in sample (the author's own H0 = 62 fails it at 11 sigma: the red commit); DESI DR2 BAO shape FAIL at 15.3 sigma, DR1 8.6, eBOSS 5.7 (our geometric inference, flagged implied, not fitted on; with the BAO cell in the fit the numbers were DES 2.9, Pantheon+ TENSION 3.7, DR2 FAIL 6.5); sound-horizon questions out of scope; gravity, dynamics, lorentz borrowed from general relativity |
| 02c/mog-stvg | Moffat's scalar-tensor-vector gravity (MOG) | src gr-qc/0506021; test astro-ph/0702146 (Bullet Cluster) | `mog-stvg` | the printed acceleration law (Eqs. 54-55) with the author's printed M0 = 9.60e11 Msun, r0 = 13.92 kpc, nothing refitted; light bent by the same field (Eq. 75) | SPARC rotation curves FAIL (chi2/dof 9.3), outer-from-inner FAIL, Tully-Fisher TENSION; the three weak-lensing evals FAIL (13 to 160 per dof): the law returns to 1/r^2 beyond a few r0, as its authors say; SLACS PASS; GW170817 PASS on our reading of a one-metric action (implied); four solar-system and pulsar cells borrowed from general relativity |
| 02c/teves-aest | the relativistic MOND of Skordis and Zlosnik (AeST) | src 2007.00082; crit 1710.06168 (Boran et al.) | `aest` | its five stated requirements: own cells gw.speed and gw.potential_delay; MOND's galaxy answers, Lambda-CDM's background and general relativity's weak-field answers borrowed and declared | GW170817 speed and Shapiro delay PASS (own; built to); galaxy pack as `mond`; cosmology pack as flat Lambda-CDM (ladder TENSION 3.9 sigma); preferred-frame, pulsar, strong-field questions out of scope |
| 06/static-plasma-cosmologies | static Euclidean universe with d = cz/H0 (Lerner, Falomo, Scarpa) | src 1405.0275 | `lerner-static-euclidean` | d_L = (cz/H0) sqrt(1+z), transverse distance cz/H0; H0 = 72.5 fitted (ladder only) | supernova nodes FAIL at 7.7, 7.6 and 6.4 sigma (Pantheon+, DES Dovekie, DES 5yr), Union3 PASS (2.7 sigma); BAO shape FAIL by 50 to 100 sigma (our inference); H(z), CMB temperature and sound horizon out of scope |

## Already rows before this session (papers now on this machine; nothing changed by this helper)

| folder | theory | papers | existing row | note for the row's owner |
|---|---|---|---|---|
| 02a/conformal-gravity-mannheim | Mannheim's conformal (Weyl) gravity | rev astro-ph/0505266; test 1011.3495 (rotation-curve fits with a global quadratic potential); crit astro-ph/0605504 (Flanagan); crit 1305.0163 (Yoon) | `conformal-gravity` | the row can now cite pages of 1011.3495 for its potential and of the two critiques for the solar-system objection |
| 02a, 02b/mond-aqual | MOND (Milgrom; AQUAL) | rev 1112.3960 (Famaey and McGaugh, 164 pp.); test 1609.05917 (the radial acceleration relation); crit 1510.01369 (Hees et al.: Cassini bound on the external-field quadrupole); crit 2311.03436 (Banik et al.: Gaia DR3 wide binaries; the abstract, p.1, says the data exclude MOND at 16 sigma); test 2305.04613 (Chae: wide binaries, a MOND-like boost); crit astro-ph/0608407 (Clowe et al.: Bullet Cluster) | `mond`, `mond-simple-mu` | three evals are waiting in these papers: see the wish list in docs/session3/th-modgrav.md |
| 02a/verlinde-emergent | Verlinde's emergent gravity | src 1001.0785, src 1611.02269; test 1612.03034, test 2106.11677; crit 1612.07288, 1702.04355, 1702.04358, 1706.00785, 1710.00946 | `verlinde-emergent` | 1702.04358 (Hees, Famaey, Bertone) gives the solar-system prediction; 1706.00785 the dwarf-galaxy test |
| 02c/superfluid-dark-matter | Berezhiani and Khoury's superfluid dark matter | src 1506.07877, src 1507.01019; test 2201.07282; crit 2303.08560 (weak lensing), crit 1812.08169 (Milky Way) | `superfluid-dark-matter` | 2303.08560 is the paper behind that row's lensing failures |
| 02c/teves-aest | Bekenstein's TeVeS | src astro-ph/0403694; crit 1710.06168 | `teves` | the row cites Will's review only; Bekenstein's paper is now on this machine and its free function F and couplings could be cited by page |

## What did not become a row, and why

| folder | what | why no row | what would make it testable here |
|---|---|---|---|
| 02a/mond-aqual, rev 1112.3960 | the other relativistic MOND theories the review lists (generalized Einstein-aether, BIMOND, nonlocal models, dipolar dark matter) | the review describes each in a page or two; a row per theory needs its own source and a definite prediction that differs from `mond`'s on some eval; on the evals of this board they would all be copies of `mond` | an eval on which they differ: gravitational-wave speed (done: `teves` against `aest`), the CMB and matter power spectra, or the external-field effect |
| 02c/mog-stvg, test astro-ph/0702146 | MOG on the Bullet Cluster | the claim is a fit to two-dimensional maps that are figures in the paper; nothing to score without the maps | the convergence and X-ray surface-density maps of 1E0657-558 as data files |
| 06/static-plasma-cosmologies | plasma cosmology as a physical theory (Alfven, Lerner) | the one source here (1405.0275) says it proposes "no physical model" (p.3); the row scores its kinematic hypothesis only | a source that states the mechanism of the redshift and of the microwave background |
| 06/static-plasma-cosmologies, crit papers | supernova time dilation (0804.3595, 2406.05050), the Tolman test (astro-ph/0106566), the FIRAS spectrum (astro-ph/9605054) | these are measurements, not theories; they are evals waiting to be written, and outside this helper's paths | see the wish list in docs/session3/th-modgrav.md |
