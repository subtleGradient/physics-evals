# pk-quantum: the quantum pack (session 3)

Pack `evals/quantum`: five evals, four counted. Rows added: `quantum-theory` (part of the status quo),
`local-hidden-variables`, `semiclassical-radiation`, `light-corpuscles` (historical), `pilot-wave`
(borrows), `superdeterminism` (out of scope by construction). The status quo answers through one additive
module, `theories/status-quo/modules/quantum_foundations.py`.

## What is honest to claim and what is not

Honest:

- Three Bell tests are scored from counts, not from published S values: the Munich atom–atom event
  tables (my count of the first 5000 events per state reproduces all 64 integers of the paper's Tables S8
  and S10), NIST's per-setting click counts for the published run, and the Innsbruck coincidence counts
  of a scan. Analysis choices are written in each `eval.yaml` before the statistic; where a choice was
  made after seeing numbers, the entry says so (which heralded state is scored in Munich; that only the
  published NIST run is scored).
- The row `local-hidden-variables` uses no quantum formula and answers with the most generous local
  answer. It fails all three Bell evals (5.7σ, 5.7σ, χ²/dof 47) and the GHZ eval. Where it fails, every
  local model with free settings fails, under each eval's stated assumptions.
- Quantum theory passes the same evals with a handful of apparatus numbers drawn from a calibration
  sample (2 per Munich run, 8 for the Innsbruck scan, none for NIST and GHZ), and the harness counts them.

Not honest to claim:

- That any of this was a prediction that could have failed. The builder knew every outcome; the rows
  whose pass was known are under `selected_for`.
- That the coincidences of the NIST experiment were recounted from raw time tags. They were not: the one
  processed file supplied is a run NIST marks "BAD SET, DO NOT ANALYZE" and has no clicks. The counts are
  the NIST analyst's.
- That the Innsbruck and GHZ evals are loophole-free. Both need fair sampling; the GHZ test has no
  space-like separation.
- That the Munich eval alone is overwhelming: the scored samples exceed the local bound by 5.1σ and 2.8σ,
  and the status quo passes at 2.7σ (p = 0.007), marginal, because one visibility and one axis offset
  describe the June run's four correlators imperfectly.
- That the NIST quantum answer (R = 1.096 against 1.109 ± 0.020) tests quantum theory to 2 %: the inputs
  are the paper's design values and the paper says the realised settings varied from slot to slot.
- That the delayed-choice eval is a measurement-grade test. Its error bar (0.1) is mine, chosen knowing
  the numbers; it is `counts: false`.
- That `pilot-wave` or `superdeterminism` are tested: the first borrows every answer, the second gives none.
- That stochastic electrodynamics or objective-collapse models are on the board. They are not: no
  calculation of either was written (collapse models agree with quantum theory for photons and single
  atoms to far below these errors; that statement is from memory and no row asserts it).

## What a classical continuum model of space has to say about each eval

- **bell-atoms-munich-2016.** With local dynamics and free settings it is a local hidden-variable theory:
  its four correlators obey S ≤ 2, at best the answers of `local-hidden-variables` (FAIL, 5.7σ). To give the
  measured values it needs a connection between the atoms outside the light cone, and should then
  declare `ftl: allowed`, `entanglement: real` and say what carries it. No fair-sampling escape: the
  sample is heralded before the settings are chosen.
- **bell-photons-nist-2015.** The same, with R ≤ 1 whatever its waves do and however its detectors fire,
  since every trial counts. A wave-in-a-medium model of light with threshold detectors is exactly the
  kind of model this experiment excludes. It must state its R for the given state, angles and efficiencies.
- **bell-photons-innsbruck-1998.** Four curves with S ≤ 2 at every bias voltage. Reproducing Malus's law
  for each beam is not enough; classical waves with a common random polarization give half the
  measured contrast (a textbook result, recalled, not derived here). It may invoke unfair sampling here
  (5 % detection), and then owes a detection model that also survives the two loophole-free evals.
- **ghz-four-photons-2003.** If each photon carries definite values for both measurements, the asked
  correlation is at least +0.41; measured −0.789 ± 0.012. The model has to produce the opposite sign from
  the one its own elements of reality imply. Escape routes: unfair sampling or communication between
  the four stations (not space-like separated here).
- **delayed-choice-single-photon-2006.** If light is a wave and detectors fire on local intensity, two
  detectors behind a beam splitter fire together at least as often as chance (α ≥ 1; measured 0.12). If
  light is a localised lump on one path, there is no interference (measured visibility 0.94), and the
  decision to recombine is made after the lump is inside. A model with both a wave and a localised
  quantum guided by it gives all three numbers, and then has to say what the empty branch is.

In every case the honest options for such a model are the same three: add a non-local element and
declare it; deny free settings and accept being out of scope; or answer with its own numbers and fail.

## Data wish list

1. **NIST 2015 raw or processed time tags for the published run** (`02_31 ... ClassicalRNGXOR_3`, the
   `processed_compressed/hdf5/2015_09_19/` files) and the paper's Supplemental Material. Then the
   coincidences can be counted here with the window and pulse choices stated first, and the other five
   runs can be scored with inputs that describe them.
2. **Hensen et al. 2015/2016 (Delft) event tables** (public on 4TU/Dataverse): a third loophole-free
   platform (electron spins, 1.3 km), 245 + 300 trials, to be counted like Munich.
3. **Giustina et al. 2015 (Vienna) counts** for the CH–Eberhard test: the paper on disk gives a p-value only.
4. **A double-slit or grating fringe as a table with errors**: for example the electron counts per
   detector bin of Bach et al. 2013, the molecule counts of the Vienna gratings (fringe visibility
   against molecular mass or against collision rate: the decoherence tests that bound collapse models),
   or neutron interferometry. This is the owner's request that could not be met from the uploads.
5. **A README or the paper for the quantum-dot deposit** (Zenodo 18234291): its g2 and Hong–Ou–Mandel
   histograms give g2(0) ≈ 0.01 and a two-photon coincidence dip that no classical wave allows, but the
   deposit does not say how they were taken.
6. **The Innsbruck time tags in a documented format** (or the original reader): the scan could then be
   re-coincidenced with a stated window, and the thirty undocumented runs would need their analyser
   settings from the lab book.
7. **Independent state characterisation for Munich** (atom–photon fidelities per run), so that quantum
   theory could be asked for the correlators without a calibration sample.
8. Data that separate collapse models from quantum theory (bounds on spontaneous heating or X-ray
   emission, LISA Pathfinder noise), for a GRW/CSL row with a parameter plane.

## Not built, and why

- **Double-slit evals from the uploads**: electron data are TIFF images plus simulations; the eraser kit
  has PNG pictures only; Bach 2013, Juffmann 2012, Shayeghi 2019 and Kim 2000 give figures. Nothing was
  digitised by eye.
- **Quantum-dot g2 / Hong–Ou–Mandel eval**: the histograms are in the uploads; the deposit has no
  description of the measurement, and time ran out.
- **Innsbruck published run as its own eval** (S = 2.728 ± 0.024 recounted from `longdist35`): one number
  of a survey already counted through the scan.
- **NV-centre CHSH (Hensen), Leggett inequality (Gröblacher), the MABK value of Zhao 2003, the BIG Bell
  Test, two-photon tomography counts, the photon-subtraction duality data**: typed or raw numbers exist;
  not started.
- **Rows for stochastic electrodynamics and GRW/CSL**: no calculation written; nothing asserted.
- **Unit tests** for the counting code beyond the assertions inside `build.py` (file layout checks, the
  5000-event rule). The claim that the Munich counts reproduce Tables S8 and S10 was checked by eye
  against the PDF text, all 64 integers; the typed tables are not in the repository, so the reviewer has
  to repeat that comparison.
- **Probes**: every run in this session was made with `--no-probes`.

## What the parts of the status quo need at integration

- `theories/status-quo`: two additive files, `modules/quantum_foundations.py` and
  `observables.d/quantum_foundations.yaml`; no constants, no parameters. Nothing else of the status quo
  was touched.
- `theories/quantum-theory` is generated: after any change to the status quo's quantum module run
  `python3 theories/quantum-theory/derivations/sync_from_status_quo.py`. Its copy of the sync script has
  one extra entry in `CUT` ("quantum-theory"); the copies in the other parts do not know this row.
- The other parts (`general-relativity`, `lambda-cdm`, `standard-model`, `strong-phenomenology`,
  `thermodynamics`, `quantum-hydrodynamics`) have no entry for the pack `quantum` in the `reasons` of
  their sync scripts, so their cells on the five new evals read "not implemented" rather than a stated
  reason. Adding `"quantum": "out of scope: ..."` to each `CUT[...]["reasons"]` and re-running the six
  sync scripts fixes that. `standard-model` arguably could borrow the module (quantum field theory
  contains the framework); that is a judgement for the lead.
- `_patchwork`: if it is meant to staple every published answer, it needs the quantum module added to
  its cut.
- The pack README, `evals/quantum/OBSERVABLES.md` and one line of `evals/OBSERVABLES.md` are written.
  `index.html` and `scoreboard/` were rewritten in the working tree by partial runs and were not committed.
- New keys used: `year` and `sectors` on all five evals (`[quantum]` for the atoms, `[quantum,
  electromagnetism]` for the four photon evals); `claims:` on the six new manifests.
