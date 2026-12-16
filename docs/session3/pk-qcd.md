# pk-qcd, third session: gluons, jets and parton sums

Five evals in `evals/particle/`, built from the owner's uploads `03_hepdata-gluons-jets-alphas` and
`09_lhapdf-parton-distributions`. Every eval was committed before any theory was run against it.
Numbers below are from runs without probes on 2026-12-15.

| eval | numbers | counts | status quo | rivals |
|---|---|---|---|---|
| colour-factors | 8 | yes | PASS, chi²/dof 0.22 | abelian-gluon-model FAIL 196 |
| three-jet-rate-energy | 6 | yes | PASS, 2.23 (lowest order) | fixed-coupling-gluons FAIL 20; abelian FAIL 7177; quark-model-no-colour FAIL 344 |
| alpha-s-jets | 20 | yes | PASS, 1.63 | sm-lowest-order PASS 0.87; fixed-coupling-gluons FAIL 12.8 |
| parton-sums | 2 | yes | out of scope | quark-model-no-colour FAIL 909 |
| three-jet-energy-sharing | 6 | no | FAIL, 23.7 (7.1 with its stated uncertainty) | scalar-gluon-model FAIL 122; abelian = status quo (borrowed) |

## Data wish list

1. **L3, Phys. Lett. B 263 (1991) 551** (the paper behind HEPData ins315954). It would say at what level
   the three-jet means are corrected and how the jets and M23 are defined; with it
   `three-jet-energy-sharing` could be counted or rebuilt.
2. **OPAL 1991, "Measurement of three-jet distributions sensitive to the gluon spin"** (behind ins317142;
   journal reference in its record.json). The record has the x2 and Ellis-Karliner distributions at parton
   level but not the event selection, and three x values are out of sequence. With the paper this is a
   cleaner gluon-spin eval than the L3 one.
3. **Structure-function tables** (F2 of the proton and deuteron from BCDMS, NMC, SLAC, HERA). The owner
   asked for scaling violations of structure functions; the uploads given to me hold jets and fitted
   parton distributions, not F2. With F2(x, Q²) the scaling violation is a data-first eval (slope of
   ln F2 against ln Q² at fixed x), and the quark momentum share becomes a measured integral instead of
   a fit output.
4. **NMC (Gottfried sum) and E866/SeaQuest (d̄/ū) tables.** The sea asymmetry in `parton-sums` is taken
   from global fits; the two experiments are the measurements behind it, and the x range and Q² of my
   integral were recalled from memory of E866.
5. **The ARGUS 1987 paper** (behind ins248655): the record's energy field does not fit its own Λ, so the
   scale of its α_s is unknown and the point is left out of `alpha-s-jets`.
6. **Lattice-QCD values** of the quark momentum fraction at 2 GeV, with errors, as a file: they would let
   a row answer `parton-sums` as a declared borrowed number.

## Not built, and why

- **Four-jet angular distributions themselves.** `colour-factors` scores fitted parameters. The measured
  distributions exist on this machine (Rivet reference data `OPAL_2001_I552446.yoda.gz` inside
  `13_pythia8318-rivet4.1.5-sources/sources/rivet-4.1.5.tar.gz`: Bengtsson-Zerwas, Nachtmann-Reiter,
  Körner-Schierholz-Willrodt angles at parton level, Durham y_cut = 0.008). An eval on them needs the
  tree-level four-parton matrix elements in every row that answers; the Dirac-trace code of
  `qcd_three_jet.py` could be extended to them, which is a day's work, not an evening's.
- **Event shapes** (ALEPH 1992, 41 tables) and **jet cross sections at HERA and the LHC** (ATLAS, CMS, H1,
  ZEUS, several hundred tables). They need second-order matrix elements, parton distributions and a
  hadronisation model in the theory; a lowest-order row would fail for reasons that are not physics
  (see what happened with `three-jet-energy-sharing`).
- **Gross-Llewellyn Smith and Adler sum rules, the gluon momentum share as a separate number.** The
  fits impose the valence numbers and the momentum sum, so the grids return the imposed values.
- **The Gottfried sum down to x = 0.** Below the measured range the three fits extrapolate differently.
- **Quark-jet against gluon-jet multiplicities** (OPAL, DELPHI, ALEPH, CLEO; about twenty records). The
  asymptotic prediction is C_A/C_F; the measured ratio at LEP energies needs three further orders whose
  coefficients I would have had to recall from memory.
- **Upsilon decays from ARGUS 1987** and **α_s from ZEUS 1995**: no stated scale (see the selection rule
  in `alpha-s-jets`).
- **11_arxiv-subatomic-data-papers** (muon g-2, proton and deuteron radii, muonic atoms, glueball
  lattice spectra, MuLan): not touched by me. Other helpers built muon and glueball evals from PDG files;
  the proton-radius papers (Mainz, PRad, muonic hydrogen) are unused as far as I can see and would make a
  two-sector eval (bound-state QED plus nuclear size).

## What a classical continuum model of space would have to say about each eval

- **colour-factors.** The model needs three kinds of strong charge and a force field that carries the
  charge itself: a field whose waves scatter off one another with a strength 9/4 of their coupling to a
  quark. A linear field (anything that superposes, like sound or light in a linear medium) has C_A = 0
  and is excluded at chi²/dof 196. So the medium's strong-interaction sector must be nonlinear in a
  specific, non-commuting way, and the model must say where the number three comes from.
- **three-jet-rate-energy and alpha-s-jets.** The strength of the interaction must fall with the energy
  of the probe: by 15 % from 35 to 91 GeV, and by a factor of three from 1.5 GeV to 1.4 TeV,
  logarithmically. A polarisable medium screens, which makes a coupling grow with energy (the abelian
  row); a scale-free medium gives a constant (excluded at 10 and 14 sigma). The model needs
  anti-screening, which in field theory comes only from the self-coupling of the first bullet.
- **three-jet-energy-sharing** (not counted). The disturbance radiated by a struck quark must behave
  as a transverse vector wave, not as a scalar (pressure-like) one: the scalar row is five times worse.
  A continuum model has to state the polarisation of what its quarks radiate.
- **parton-sums.** In a fast proton 41 % of the momentum is carried by something that electrons and
  neutrinos do not scatter off. A model in which the proton is three localised defects and nothing else
  fails at 42 sigma; the field between the defects must carry momentum in its own right, and the sea it
  produces must hold more anti-down than anti-up.
- In all five, a model with no quarks and no jets has nothing to answer and is out of scope. That is
  the honest outcome for a theory of space alone; the evals become a test only when it claims matter.

## What is honest to claim, and what is not

Honest:

- Eight published colour-factor numbers agree with SU(3) (chi²/dof 0.22) and exclude a neutral gluon.
- The three-jet fraction falls with energy as the running coupling says, to lowest order, given one
  measured point; a constant coupling and a growing one are excluded.
- Twenty α_s extractions that the older eval does not use are reproduced by the status quo's coupling
  (fitted elsewhere) with chi²/dof 1.63, including a 1991 point that pulls against it and was kept.
- The no-gluon quark model fails on the momentum share and on three-jet events.

Not honest to claim:

- That the board has measured the gluon's spin. The one eval for it has no passing row and is not
  counted: the lowest-order spin-1 calculation is 5 to 17 % below data whose level of correction is
  unknown. Spin 1 beats spin 0, and that is all.
- That the status quo "predicts" the colour factors: SU(3) is its postulate. The eval checks the
  postulate; it was known to pass.
- That sm-lowest-order is better than the status quo on `alpha-s-jets`. It scores better (0.87 against
  1.63) because one-loop running happens to come closer to the Crystal Ball point at 1.5 GeV, where the
  extraction itself is of 1991 vintage.
- That `parton-sums` is a measurement. Its targets are outputs of fits that assume QCD evolution and
  impose the momentum sum; the README says which part is data-driven.
- Anything about absolute three-jet rates: the lowest-order rate is about two thirds of the measured
  one at y_cut = 0.08, which is why the eval hands over a reference point.
- The curves of the abelian and scalar rows are my calculations of those models (`stated: false`), not
  published predictions; the axial part of the scalar-gluon distribution was derived here from Dirac
  traces and has not been compared with the LEP papers.

## What the parts of the status quo need at integration

- `theories/standard-model` (generated by its `derivations/sync_from_status_quo.py`) should borrow
  `modules/qcd_jets.py` (`qcd.colour_factors`, `collider.three_jet_fraction`),
  `modules/qcd_three_jet.py` (`collider.three_jet_energy_sharing`) and `modules/parton_sums.py`
  (`proton.parton_sums`, an abstention). `qcd_jets.py` finds the running coupling through
  `sys.modules["theory_module_particle"]`; under `borrow()` the particle module is registered under
  another name (`borrowed_status_quo_particle`), so the three-jet fraction will abstain in the borrowed
  row ("the running coupling of modules/particle.py is not loaded") unless the sync preloads it under
  that name or the lookup is extended. I have not touched the generated row.
- `strong-phenomenology` and the other parts do not need these observables.
- `sm-lowest-order` answers `alpha-s-jets` already (same observable). It could be given the three-jet
  fraction with its one-loop coupling (`same_physics_as: status-quo`); I did not add it.
- The three new historical rows (`abelian-gluon-model`, `fixed-coupling-gluons`, `scalar-gluon-model`)
  answer only the evals named above; every other cell is unanswered by construction.
- Probe runs were started for five cells and had not finished when this was written; the lead's full
  run is the first with probes for the rest.
