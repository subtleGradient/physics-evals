# Session 3: the outsider theories of everything (helper th-outsiders)

2026-12-15. Brief: put the theories of the owner's "outsider theories of everything" papers on the board, fairly.
The survey of the folders and the reasons for every row and non-row are in
[../THEORIES_FROM_UPLOADS_th-outsiders.md](../THEORIES_FROM_UPLOADS_th-outsiders.md). This note has the results, what
is honest to claim, the data wish list, and what was not built.

## Rows committed (eight; all under `theories/`)

| row | kind | answers of its own | borrowed | declared inferences (`stated: false`) |
|---|---|---|---|---|
| `quantized-inertia` | alternative | galaxy dynamics from the printed Eq. 8; free fall | none | the planets |
| `spectral-standard-model-2006` | historical | Higgs and top masses, recomputed from the printed equations | none | coupling unification |
| `dirac-milne` | alternative | CMB acoustic scale and BAO ruler from the paper's sound horizon | distances from `milne` | none |
| `hydrino-gutcp` | alternative | none | hydrogen from `bohr` | none |
| `e8-lisi` | alternative | Lambda = (3/4) phi^2 | unification from `su5-gut` | both |
| `diosi-penrose` | alternative | none | quantum pack from `status-quo` | none |
| `wolfram-model` | alternative | none | gravity, dynamics, Lorentz from `status-quo` | none |
| `geometric-unity` | alternative | none: every eval out of scope | none | none |

Every manifest has a `claims:` block with page references to the PDFs in `~/Uploads`; every claim used for an answer
has its page in the manifest or the module docstring. No measured number was typed from memory. Numbers typed from
the papers, for the reviewer to re-read: Theta = 8.8e26 m (1709.04918 p. 4); g1, g2, g3 at the Z mass = 0.3575,
0.6514, 1.221 and Lambda = 1e17 GeV (hep-th/0610241 pp. 53-54); 170 MeV, z_end = 3e4, eta = 8.8e-9, z* = 1040
(1110.3054 pp. 11, 11, 5, 11); the coefficient 1.1e12 in R (1110.3054 p. 11). The README of `diosi-penrose` quotes
R0 > 0.54e-10 m and R0 = 0.05e-10 m (2111.13490 pp. 15-17) and that of the uploads table quotes the
Super-Kamiokande limits (1610.03597 p. 2); neither is scored.

## Results of the last run (2026-12-15, each row alone, no probes, board not rebuilt)

- `quantized-inertia`: sparc-rotation-curves PASS at the edge (median chi2 per point 1.93, band edge 2; holdout
  2.26 TENSION; `mond` with a fitted a0: 1.87 and 2.20); sparc-rar-binned TENSION (4.6 sigma); sparc-btfr TENSION
  (7.0 sigma); sparc-outer-from-inner FAIL (it fits nothing); all five lensing evals out of scope (no law for light);
  free-fall-universality PASS; solar-system-extra-acceleration FAIL by four orders of magnitude (implied).
- `spectral-standard-model-2006`: higgs-mass 169.1 GeV FAIL (4.3 of its own sigma); top-mass 183.1 GeV FAIL
  (PASS within its own +- of 9.3 GeV, vagueness 49%); gauge-coupling-unification 0.071 FAIL (implied).
- `dirac-milne`: planck2018-acoustic-scale FAIL (1.87 against 1.041; 10.8 of its own sigma);
  desi-dr2-bao-absolute FAIL; borrowed: BAO shape FAIL (9 to 22 sigma), pantheonplus-nodes FAIL (5.7 sigma),
  the two DES node evals TENSION, union3-nodes PASS, full supernova samples, chronometers, distance ladder and
  T(z) PASS.
- `hydrino-gutcp`: hydrogen-levels and hydrogenlike-ionization FAIL (Bohr's answers); the quantum pack out of
  scope.
- `e8-lisi`: gauge-coupling-unification 0.074 FAIL (implied, borrowed); dark-energy-density FAIL by 88 decades
  (implied; the eval is uncounted).
- `diosi-penrose`: the five quantum evals PASS, all borrowed.
- `wolfram-model`: 20 cells of gravity, dynamics and Lorentz PASS, all borrowed.
- `geometric-unity`: nothing answered.

No row has a firm pass of its own where the status quo has none. The one row with passes of its own at all is
`quantized-inertia` (rotation curves at the band edge, and free fall).

## What is honest to claim, and what is not

1. **Quantised inertia** is the only one of these theories that meets data on this board with a formula of its
   own, and on rotation curves it does about as well as MOND with a fitted scale, with one number taken from
   cosmology. Three cautions. The formula is not the consequence of the postulate the paper says it is (the README
   gives the step). The number was changed by a factor 3.4 between the author's papers, the later choice being the
   one that fits. And the same law applied to the planets, as the author applied it to the Pioneer spacecraft,
   fails by four orders of magnitude; that cell is our inference and is flagged so. The theory as published has
   no law for light, so all lensing evals are out of scope. (Version 0.1 of the row answered the three lensing
   evals that reuse the galaxy observables with the acceleration of orbiting matter, and they came out PASS; the
   lead ruled that a theory with no law for light has no answer to a lensing measurement, and version 0.2 declines
   them by a test on the inputs: radius beyond 120 kpc, or acceleration below 1e-12 m/s^2.)
2. **The spectral Standard Model** made a real prediction and it failed; its authors said so in print. The
   reproduction found that the printed Higgs mass needs the measured top Yukawa coupling as an input. That is a
   statement about one paper's arithmetic, checked to three digits against its own printed intermediate value; it
   should be re-derived by someone else before it is repeated outside this repository.
3. **Dirac-Milne** fails the two tests of its own that this board has, and the paper named one of them as decisive.
4. **The hydrino theory cannot be tested on this board.** Its two cells are Bohr's. The honest summary is "not
   distinguishable from Bohr's atom here, and out of scope where it differs", not "fails". Version 0.1 also
   charged it local realism's four failures on the Bell tests, as our inference from "deterministic and Lorentz
   invariant"; the independent reviewer (audit-evals-a) ruled that a theory known here only through its critic
   should not be charged failures on a sentence of the critic's, and version 0.2 declines those evals.
5. **E8, the Wolfram model, Geometric Unity**: the published material offers almost no numbers. The rows record
   that, with pages. Two of the three have formal objections in print (a theorem against chiral fermions in E8; an
   ill-defined operator and an anomaly in GU), stated as their critics state them.
6. **Diosi-Penrose** is the cleanest case of an outsider theory tested and (in its parameter-free form) refuted by
   a dedicated experiment, and the board cannot show it, for want of an eval.

## What a classical continuum model would have to say

The brief for the rows built in this repository is a continuum (fluid) picture. Where these outsider theories
touch the same ground, the board now shows what such a picture is up against:

- *An acceleration scale tied to the horizon.* Quantised inertia gets 2 c^2 / Theta = 2.0e-10 m/s^2 from the
  size of the universe; `fluid4d` and `asymmetric-tensor` use c H0 / 2 pi. A continuum model that claims this
  coincidence must also say why the planets do not feel it (quantised inertia does not) and what light does
  (quantised inertia does not).
- *Bell tests.* A classical, local, deterministic picture of the atom with free settings (what Mills's theory is
  reported to be, though the row is not scored on it) inherits the four failures of local realism. A continuum model must either be non-local in Bell's sense, as the pilot wave is, or deny free settings,
  as 't Hooft does; it cannot be silent.
- *States below the ground state.* A classical charge-density model of hydrogen has no reason to stop at the Bohr
  radius. Mills embraces that and predicts hydrinos; a continuum model of the atom has to say what stops the
  collapse, and the answer is checked by the ionization evals.
- *No expansion history for free.* A coasting universe (Dirac-Milne) gets supernovae nearly right and the sound
  horizon wrong by a factor of two to three hundred. A continuum cosmology is tested hardest by the two
  early-universe evals, not by the supernovae.
- *Collapse.* A continuum model in which the wave function is a real field that localizes by itself predicts
  heating or radiation (Diosi-Penrose); the Gran Sasso bound is the kind of number it has to survive.

## Data wish list: the measurement each theory says would decide it

| theory | measurement | status on this machine |
|---|---|---|
| quantised inertia | baryonic Tully-Fisher relation at z = 1 to 2 (v^4 proportional to 1 + z); wide binaries; a statement by the author on light bending | cited papers (Genzel 2017, Uebler 2017, Hernandez 2018) absent |
| spectral Standard Model | done (the Higgs mass); a revised prediction would need the singlet scalar's mass | nothing further to supply |
| Dirac-Milne | free fall of antihydrogen; primordial abundances with errors | absent |
| hydrino | Mills's own text for the formulas; independent EUV spectroscopy and calorimetry of catalysed hydrogen plasmas | only a critique is here |
| E8 | proton-decay limits (present: 1610.03597) and a lifetime formula from the theory (absent: it has none) | eval not built |
| Diosi-Penrose | the Gran Sasso germanium run (present: 2111.13490, bound as a number, spectrum as a figure; the Supplementary Information has efficiencies) | eval not built |
| Wolfram model | a rule; failing that, nothing quantitative | - |
| Geometric Unity | the author's manuscript | absent |
| 't Hooft | Bell tests with settings from distant quasars or humans (present: 1805.04431) | eval not built |
| conformal cyclic cosmology | Planck maps and simulations for ring statistics | absent |

## Not built, and why

- No eval: this helper's paths were `theories/` and two documents. Seven evals are proposed in the uploads table.
- No row for 't Hooft (the `superdeterminism` row is that position), for proton decay (the GUT rows exist; the eval
  is missing), for conformal cyclic cosmology (no formula for any eval), or for the "historic unified field
  theories" folder (it holds one lunar-laser-ranging paper and no theory).
- No Mills formulas from memory.
- `quantized-inertia` does not answer the mechanics pack or the gravity pack. Its papers use Newton's gravity, and
  a row that borrowed `newton` would show Newton's failures on light deflection and perihelion as if McCulloch had
  claimed them.
- Probes were not run on any row (the brief reserved them for the lead).

## For the lead

- `e8-lisi` answers `cosmology/dark-energy-density` and `spectral-standard-model-2006` and `e8-lisi` answer
  `particle/gauge-coupling-unification`; the failures were known to this helper before the rows were run (both are
  minimal SU(5)'s known miss, and a cosmological constant at the electroweak scale). If `selected_for` is meant
  to list known failures as well as known passes, those evals should name them.
- The `superdeterminism` row can now cite 't Hooft by page (arXiv:1405.1548, p. 10 of the PDF for the definition).
- `geometric-unity` and `wolfram-model` carry generated lists of observables; rerun
  `theories/geometric-unity/derivations/sync_out_of_scope.py` and
  `theories/wolfram-model/derivations/sync_borrowed.py` after evals with new observables land.
