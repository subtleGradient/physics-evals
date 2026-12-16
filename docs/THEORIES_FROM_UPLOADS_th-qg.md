# Theories found in the uploads: quantum-gravity programmes, continuum, analogue and torsion models

Read by th-qg in session 3 (2026-12-15 PST).  Folders under `~/Uploads`:
`04a_arxiv-quantum-gravity-programs`, `04b_arxiv-quantum-gravity-programs`,
`05_arxiv-continuum-analogue-torsion`.  Every PDF was converted with pdftotext and surveyed by
title and abstract; the pages cited in the rows were read.  "Row" means a directory under
`theories/`.  A theory became a row when a paper in the folder states something a measurement on
this machine can refuse, or when its claims about waves, Lorentz invariance and the vacuum energy
bear directly on the owner's hypothesis of space as a medium.

| folder / paper | theory | row? | why / what is scored |
|---|---|---|---|
| 04a asymptotic-safety (4 papers) | asymptotic safety | already a row (`asymptotic-safety`), not touched | |
| 04a lqg-lqc (3 papers) | loop quantum gravity, loop quantum cosmology | already rows (`loop-quantum-gravity`, `lqg-linear-dispersion`), not touched | |
| 04b string-m-theory: Witten hep-th/9503124; the critiques of Smolin (hep-th/0303185) and Woit (physics/0102051) | string theory | already a row (`string-theory`), not touched | |
| 04b string-m-theory: Obied, Ooguri, Spodyneiko, Vafa 1806.08362 | de Sitter swampland conjecture: no cosmological constant, dark energy is a rolling field | **`swampland-quintessence`** | a claim from inside the string programme that differs from the string-theory row's fitted Lambda: V = V0 exp(-phi), slope 1 postulated, Omega_m and H0 fitted; the fit output gives the slope the data prefer |
| 04a causal-sets: Surya 1903.11544; Ahmed et al. astro-ph/0209274; Zwane et al. 1703.06265 | causal set theory, everpresent Lambda | **`causal-sets`** | Lambda ~ H^2 with zero mean: own cell on the new eval `cosmology/dark-energy-density`; Lorentz invariance exact and the classical limit assumed to be general relativity: borrowed |
| same, Ahmed et al. p.1 | zero-point energy with a Planck cutoff | **`vacuum-zero-point-planck-cutoff`** (historical) | the estimate the paper states in order to reject it; calibrates the new eval |
| 04a twistor: Witten hep-th/0312171; Berkovits-Witten hep-th/0406051; Atiyah et al. 1704.07464 | twistor theory, twistor strings | no | a reformulation: it reproduces the amplitudes of N = 4 Yang-Mills theory, and its gravity sector is conformal supergravity, which Berkovits and Witten present as a problem.  The review lists no measurable prediction; the "googly problem" of describing general relativity is called unsolved (1704.07464 p.33) |
| 04b cdt: Ambjorn et al. hep-th/0404156, hep-th/0505113, 1203.3591 | causal dynamical triangulations | **`causal-dynamical-triangulations`** | no own cell: its results (four dimensions emerging, a de Sitter universe with Lambda put in, spectral dimension 4.02 +- 0.1 running to 1.80 +- 0.25) have no measurement.  Gravity and most of dynamics borrowed as postulated; the lorentz pack and the preferred-frame test left out of scope on the review's own statement that Lorentz invariance at large distances is still to be shown (1203.3591 p.13).  On the board for its claims block |
| 05 einstein-cartan-torsion: Poplawski 1007.0587 | Einstein-Cartan-Sciama-Kibble gravity | **`einstein-cartan`** | torsion vanishes in vacuum: every cell borrowed from general relativity; own content is untested (bounce, spin contact force) |
| 05 einstein-cartan-torsion: Mao, Tegmark, Guth, Cabi gr-qc/0608121 | Hayashi-Shirafuji teleparallel gravity (the sigma = 1 end of their family) | **`hayashi-shirafuji-teleparallel`** (historical) | zero gyroscope precession (their Table VI): own cell, FAIL on `gravity/gyroscope-precession` |
| same | teleparallel equivalent of general relativity (TEGR) | no | not stated in the folder; it reproduces general relativity exactly and would be a renamed copy |
| 05 elastic-spacetime: Tartaglia and Radicella 0903.4096 (and 0708.0675, the same theory as a vector field) | space-time as a strained continuum ("cosmic defect") | **`strained-spacetime`** | H(z) with an elastic term; three numbers fitted by script to the cosmology pack |
| 05 elastic-spacetime: Tenev and Horstemeyer 1603.07655 | cosmic fabric (elastic hyperplate) | **`cosmic-fabric`** | linearized gravity by construction: every cell borrowed; on the board for its claims (Poisson ratio 1, shear waves only, density 1.3e96 kg/m^3) |
| 05 elastic-spacetime: Jacobson gr-qc/9504004 | thermodynamics of spacetime | no | derives the Einstein equation from delta Q = T dS on local horizons: it is general relativity by its own result, with no differing prediction in the paper |
| 05 elastic-spacetime: Kleinert and Zaanen gr-qc/0307033 | world crystal in a nematic phase | no | explains the absence of torsion qualitatively; four pages, no formula that a data set here can test |
| 05 superfluid-vacuum: Volovik gr-qc/0005091 | superfluid vacuum (emergent relativistic fields) | **`superfluid-vacuum`** | vacuum energy "of order the matter density" (own cell, new eval); quartic dispersion (own cell, GRB eval); laboratory tests borrowed |
| 05 superfluid-vacuum: Zloshchastiev 0906.4282 | logarithmic nonlinearity, physical vacuum with energy scale E_QG | **`logarithmic-nonlinear-vacuum`** | v = c (1 - E/E_QG): own cell on `lorentz/vacuum-dispersion-grb` |
| 05 analogue-gravity: Barcelo, Liberati, Visser gr-qc/0505065; Visser gr-qc/9712010; Steinhauer 1510.00621 | analogue gravity (acoustic metrics) | no | the review presents analogue systems as models of kinematics, not as a theory of the real vacuum: a condensate "does not fulfil, at any regime, the Einstein equations" (p.125), and a single metric for all excitations "is relatively difficult to arrange" (p.145).  Its scoreable content as a medium hypothesis (emergent Lorentz invariance, superluminal quartic dispersion) is the row `superfluid-vacuum`.  The analogue Hawking temperature would make an eval; see below |
| 05 heim-theory: Tajmar et al. gr-qc/0610015, 0806.2271 | Heim theory / gravitomagnetic London moment | no | the folder holds only two experimental papers by Tajmar's group, no statement of Heim's theory.  They report gyroscope signals near spinning cold rings "up to 18 orders of magnitude larger" than classical frame dragging and "without explanation so far" (0806.2271 p.8) |
| 05 nonsymmetric-gravity: Moffat gr-qc/9411006; Damour, Deser, McCarthy gr-qc/9207003; Clayton gr-qc/9505005 | nonsymmetric gravitational theory (NGT) | no | the 1994 version is built to agree with general relativity in weak fields and differs by having no black holes (p.9); it gives no number for any eval here.  The two critiques find ghosts and bad asymptotics in the earlier versions.  Not to be confused with the collaborator's `asymmetric-tensor` |

## Evals that the folders suggest and that were not built

- **Analogue Hawking temperature** (Munoz de Nova et al., arXiv:1809.00913, in `35_reference-pdfs-3`).
  The paper's text gives the predicted temperature, 0.35 nK, computed from the measured density
  profile (p.6).  The measured spectrum and the horizon gradients are in figures only (Figs. 2, 4).
  Stopped there: nothing was digitised.
- **Gyroscope signals above spinning rings** (Tajmar 0806.2271).  Setup-dependent and later disputed;
  not attempted.

## Built besides the rows

- `evals/cosmology/dark-energy-density` (shown, not counted), with
  `data/planck-2018-dark-energy/` and an additive abstaining fragment for `status-quo`.
