# pk-kmos: galaxies/kmos3d-peak-speed (session 3)

One eval, asked for by the helper who owns `theories/fluid4d` and built by someone else: *given the redshift,
the baryonic mass and the size of a star-forming disc at z = 0.6 to 2.6, what is its largest circular speed?*
Everything about the eval is in [evals/galaxies/kmos3d-peak-speed/README.md](../../evals/galaxies/kmos3d-peak-speed/README.md).
This note records the order of events, what the first run showed, and what is and is not honest to claim.

## Order of events (UTC, 2026-12-16)

| time | what |
|---|---|
| 04:07 | start; read the rules, the pack, PR-002, and `theories/fluid4d/derivations/11` **including its output** |
| 04:09 | plan sent to the lead; the observable and its inputs sent to fluid-2 and at-fork-2 |
| 04:12 | red commit 868f50a: eval, data, 12 unit tests, `diagnostics.py`; no row had answered. The reviewer's three points on the working tree (wording of "before any theory was run", who the error model favours, his request for the `derivations/11` rule in the diagnostics) were taken before the commit |
| 04:13 | the reviewer ran four rows and found that the "as scored" column of `diagnostics.py` was linear in the speed while the harness scores in log10; fixed in 3239c6b with an assertion against the stored score |
| 04:14–04:16 | first runs of the other rows; `band_split.py` written after seeing that every row shares one redshift trend, and labelled so |

## What was built

- `evals/galaxies/kmos3d-peak-speed/`: `eval.yaml`, `build.py`, `README.md`, `diagnostics.py` (+ `.out`),
  `band_split.py` and `sensitivity.py` (+ `.out`, both post hoc and labelled so).
- `data/kmos3d-wisnioski2019/` (the survey catalogue, unmodified, 286 kB, with provenance);
  `data/kmos3d-ubler2017/peak_speed_values.yaml` (15 typed numbers with pages; re-read by the reviewer, 15 of
  15 identical) and `table1_medians.yaml` (two more rows of Table 1, typed after the first run for a cross-check).
- `evals/galaxies/tests/test_kmos3d.py`: 12 tests (table counts against the paper, the matching tally and its
  chance rate, the thick-disc formula in three limits and against the paper's "3 to 8 per cent", the inputs).
- No theory was created or edited. The eval uses the existing observable `galaxy.tully_fisher`, so 14 rows
  answered at once. The status quo answers with its existing halo recipe; Newton (visible matter only) is the
  famous wrong row and fails.

## Design choices a reader might question

1. **An existing observable with a re-read output.** `v_flat_kms` is read as the peak of the model curve at 2.2
   scale lengths. The alternative, a new observable with arrays and one covariance matrix, would have let the
   common modes be modelled as common but would have left every existing row unable to answer. The price is
   stated in the eval (theory_laden item 9) and paid with a second treatment in `diagnostics.py`.
2. **My own matching rule rather than fluid-2's.** His rule (redshift within 0.001, mass within 0.03 dex) has a
   measured chance rate of 7% per galaxy and about one expected false match; mine (identical mass, redshift
   within 0.0015, unique both ways) has 1% and about 0.2. The two give the same partner for 104 galaxies and a
   different partner for none.
3. **The paper's thick disc, not a thin one.** The target is the peak of a thick-disc template, so the input
   is the same template's Newtonian speed for the baryonic mass. This lowers every prediction by about
   0.03 dex against `derivations/11`.
4. **The response ½ for the mass error.** It is the right response for baryon-dominated discs and the largest
   among the rows; it gives 0.075 dex where the slope of the observed relation would have given 0.04. With
   0.04 no row passes (status quo 2.99, `mond` 3.62, `fluid4d` 4.05), and with the response of `mond`'s own law
   (0.40) the constant-scale rows are in TENSION while the halo recipe still passes: `sensitivity.out`, computed
   after the first run. The order of the rows does not depend on it; the bands do. The choice was
   made before any row answered, but after I had read `derivations/11_output.txt`, and the README says who it
   favours.
5. **counts: true.** PR-002 used the same survey, but as a registry entry and not as a scored cell. If the
   lead counts registry outcomes as a use of the survey, this becomes `counts: false` with one line changed.
6. **sectors: [gravity, cosmology].** The speed is gravity; the redshift dependence of every row's answer
   (halo density, an acceleration scale tied or not tied to the expansion) is cosmology. It is one calculation
   only for the rows that tie the two.

## First run

Scores and the reading of them are in the eval's README ("Scores"). In one paragraph: Newton fails (4.32);
the frozen collaborator's plateau law fails on the level by 0.25 dex (8.75) while having the best shape; every
row that uses the size sits between 1.33 and 2.38. The three answers the eval was built to separate
(constant scale: `mond` 1.69, `fluid4d` 1.88; scale following H(z): `quantized-inertia` 1.33; halo recipe:
`status-quo` 1.43) differ by 0.04 to 0.08 dex in the mean, inside the common-mode allowance of 0.075 dex.
Every one of them leaves the same redshift step of −0.11 dex (5 standard errors).

## Honest to claim

- The eval exists, is red-first, selftested, and its typed numbers were re-read by someone else.
- It fails visible-matter-only gravity and the point-mass plateau reading of the collaborator's law.
- It shows a 0.11 dex redshift step common to halo, constant-scale and H(z) rows, present in the paper's own
  Table 1 medians (−0.138 for visible matter) and not removed by deleting the gas or the pressure correction.

## Not honest to claim

- That the eval favours a scale following H(z) (the best scored row), or the halo recipe over a constant scale,
  or the reverse. The differences are inside the stated common modes.
- That `fluid4d` "passes the high-redshift test": its scored band is PASS (TENSION if the errors were 10%
  smaller), and its own committed rule applied to this eval's inputs says contradicted at z < 1.2 (+0.100
  against 0.075). Both statements are true and both must be quoted together.
- That the redshift step is a discovery. It is the evolution of the Tully-Fisher zero-point that the paper
  reports, seen per galaxy with sizes.

## What a classical continuum model of space would have to say here

Such a model has to commit to four things, each of which this eval touches. (1) What sets its acceleration
scale: a constant property of the medium (then the scale does not change with epoch: `fluid4d`), the expansion
rate (then it grows as H(z)), or a horizon length (the collaborator's 1/(1+z)); the eval cannot yet separate
the first two, and it puts the third in TENSION. (2) Its response inside an extended, flattened source and not
only far outside a point: the frozen row answers with its plateau speed and is 0.25 dex too slow at 2.2
scale lengths, where most of these discs are above the scale; the fork, which applies its galaxy law at the
radius, is within 0.08 dex. (3) Its own distances: the masses (as D_L²) and sizes (as D_A) handed to it were
computed with a Λ-CDM expansion history, and a model with another history must redo them before it is
compared. (4) The redshift step: a medium with an epoch-independent response predicts no step beyond what
the higher accelerations of distant discs give; the data show 0.11 dex more. The model must either predict a
weakening of the response of that size between z ≈ 0.9 and 2.3 (the 1/(1+z) scale goes in this direction, but
the fork's split, −0.108, equals that of a constant scale to 0.005 dex: far too little), or say which input is wrong by how much.

## Next, and data that would help

- The individual velocity errors and the sizes, inclinations and bulge fractions the 2017 modelling actually
  used (Wuyts et al. 2016 tables): they would replace the median 20 km/s and remove the matching.
- Measured gas masses (CO or dust) for a subset: the gas is 32% of the baryons at z < 1.2 and 54% at z > 1.8
  and is predicted, not measured.
- The outer rotation curves of Genzel et al. (2017, 2020) and Lang et al. (2017): a falling or flat curve beyond
  the peak separates a halo from an acceleration law far better than the peak does. The 2020 paper is on this
  machine as a PDF (2006.03046); I did not open its tables.
- A harness feature: one profiled nuisance per eval (or per declared group of cases) for scalar cases, so that
  a common mode can be scored as common instead of being reported beside the score.
- KROSS (Harrison et al. 2017; Tiley et al. 2019, in the same uploads folder) has 586 galaxies at z ≈ 0.9 with
  per-galaxy velocity errors and sizes but stellar masses only. It could be a second, uncounted eval on the
  stellar relation; it was not built tonight.
