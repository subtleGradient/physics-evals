# pk-proton: the proton radius puzzle as an eval (third session)

Source folder: `~/Uploads/11_arxiv-subatomic-data-papers` (16 PDFs), which no eval referenced before.
Reviewer for every typed number and for what is counted: `audit-evals-a`.

## What was built

| thing | path | state |
|---|---|---|
| typed numbers, 6 PDFs, file + page + printed text per number | `data/muonic-atoms-typed/` | the hydrogen, deuterium, radius and coefficient entries re-read by audit-evals-a against the PDFs before the red commit; the three helium-3 entries sent for re-reading |
| counted eval, 1 case | `evals/atomic/muonic-hydrogen-lamb-shift` | red commit d9a4726, before any theory answered |
| view, 7 cases, not counted | `evals/atomic/muonic-lamb-shift-by-radius-source` | same commit |
| view, 1 case, not counted | `evals/atomic/muonic-helium3-lamb-shift` | red commit 0f0355f |
| status quo's answer (a lookup) | `theories/status-quo/modules/muonic_lamb_shift.py`, `observables.d/muonic_lamb_shift.yaml` | 285a224 and ad18afb, each committed before its first run |
| calibration row | `theories/muonic-leading-order` | 5b609b0 (run once before the commit, by oversight; unchanged afterwards) |
| tests | `evals/atomic/tests/test_muonic.py` (19) | green; selftests of the three evals green |

New observable: `muonic_atom.lamb_shift` (inputs `nuclear_charge`, `nuclear_mass_u`,
`nuclear_charge_radius_fm`, `lepton_mass_u`; output `lamb_shift_milli_ev`).

## The question, and why this form

*Given the charge radius of the proton as electrons measure it, what is the 2P1/2 − 2S1/2 interval
of muonic hydrogen?* The target is one laser measurement (CREMA 2013, 202.3706(23) meV). The input
is a radius with its own uncertainty, which is carried into the eval's error through the slope
dE/dr = 2 C r of the finite-size term. The reverse question (muonic interval in, electron radius
out) was rejected: a radius is a fitted quantity, an interval is closer to what is measured.

One measurement counts once, and the verdict depends on which electron-side radius is handed over.
The counted input was fixed with the reviewer before any theory ran: CODATA 2022's adjustment of all
electronic hydrogen and deuterium spectroscopy without muonic data, 0.8529(43) fm. The builder did
not choose among single analyses.

## Numbers of the last run (2026-12-15, `--no-board`, with probes)

| eval | row | answer | distance | verdict |
|---|---|---|---|---|
| muonic-hydrogen-lamb-shift (counted) | status-quo | 202.2618 meV vs 202.3706, sigma 0.0384 | 2.83 σ | PASS, marginal (TENSION if errors were 10 % smaller); closeness 89.4 % |
| | muonic-leading-order | 201.2266 meV | 29.8 σ | FAIL; closeness 65.6 % |
| | asymmetric-tensor-fork | declines with a reason | | out of scope |
| muonic-helium3-lamb-shift (not counted) | status-quo | 1257.41 meV vs 1258.61, sigma 5.7 | 0.2 σ | PASS |
| | muonic-leading-order | 1242.79 meV | 2.8 σ | PASS (the eval cannot tell leading order from the full formula) |

The view, status quo, per case: CODATA 2006 5.1 σ, Mainz 2010 4.8 σ, CODATA 2010 7.1 σ, hydrogen
spectroscopy 2010 3.9 σ, PRad 2019 0.7 σ, electronic spectroscopy 2022 2.8 σ, muonic deuterium 3.6 σ.

## What is honest to claim

- The eval reproduces, from numbers typed with page references, the statements the papers print:
  about 7 σ with CODATA 2010 and 4 σ with hydrogen spectroscopy alone (Pohl et al. 2016), 2.8 σ
  with the 2022 electronic adjustment (CODATA 2022), agreement with PRad.
- The puzzle existed with the inputs of 2006 to 2010 and the electron-side data as adjusted in 2022
  no longer exclude the muonic value at three sigma. Both halves belong together.
- This repository derives the leading 99.5 per cent of the interval: its own integral gives
  205.0074 meV for the one-loop vacuum polarization, the value the review prints, and −5.1975
  meV/fm² for the leading finite-size coefficient. That calculation alone fails the eval by 30 σ.

## What is not honest to claim

- That the status quo's PASS is a test of bound-state QED computed here. The cell is a lookup of a
  published formula with one input. It tests the arithmetic from radius to energy and the
  consistency of two radii.
- That the pass is comfortable. It is 2.83 σ, and it rests on reading 0.8529(43) where the same
  paper misprints 0.8529(13) on p. 3 (found by the reviewer; the table's value is confirmed by the
  printed relative uncertainty and by the paper's own "2.8 σ"; recorded in PROVENANCE.md).
- That the error is purely experimental. The slope that carries the input radius's uncertainty into
  meV is a coefficient of the theory under test (stated under `theory_laden`).
- That the view's summed χ² means anything. Six of its cases share one target and their inputs overlap.
- That the deuterium case confirms CODATA's 2.8 σ. It reads 3.6 σ here, because CODATA's figure
  carries an expansion factor of 1.7 on the muonic side as well; the eval's error model was fixed
  beforehand and left alone.
- That the helium-3 pass is evidence for the full formula. A leading-order calculation that misses
  15 meV passes it too. The reviewer ruled it uncounted before it was committed.
- That a rival was tested. No paper in the folder proposes a rival with a number, and none was built;
  a lepton-non-universal force fitted to the 2010 discrepancy would be in-sample.

## (2) Lattice glueball spectra: not added to `particle/glueball-candidates`

That eval is uncounted because of its measurement side: no meson is identified as a glueball and the
targets are spreads of candidates. Three more predictions do not change that, and a lattice spectrum
is a calculation, so an eval with lattice masses as targets would be uncounted by the board's own
convention (as `atomic/hydrogenlike-ionization` is). Nothing was built.

One provenance check came out of the reading, all from the PDFs' text layers. The status quo's lookup
(1653(26), 2376(32), 2561(40) MeV, typed from the PDG review) is consistent with the primary source on
this machine: Athenodorou and Teper (arXiv:2007.06422) print M/√σ = 3.405(21), 4.894(22), 5.276(45) for
0⁺⁺, 2⁺⁺, 0⁻⁺ (Table 17, PDF p. 46) and √σ = 485(6) MeV (Eq. 9, p. 16); the products are 1651, 2374
and 2559 MeV (our arithmetic). The two older quenched calculations print 1730(50)(80), 2400(25)(120),
2590(40)(130) MeV (Morningstar and Peardon, hep-lat/9901004, table on p. 12) and 1710(50)(80),
2390(30)(120), 2560(35)(120) MeV (Chen et al., hep-lat/0510074, table on p. 21). These are theory
values; the reviewer has not re-read them and no eval or manifest uses them.

## (3) `particle/muon-anomaly` against the primary papers: consistent, nothing to change

- Target. The eval has 11659207.15(1.45) × 10⁻¹⁰ from the PDG 2026 listing. The Fermilab letter
  (`muon_g-2_Fermilab_127ppb_PRL2025_2506.03069.pdf`, abstract p. 2 and p. 6) prints
  a_μ(exp) = 116 592 0715(145) × 10⁻¹² for the world average: the same number. The Fermilab-only
  value 116 592 0705(148) × 10⁻¹² matches `muon_anomaly_fnal_only`. The final report
  (`..._final-report_2026_2606.17323.pdf`, p. 51) prints the same two.
- Theory inputs. The 2025 White Paper (`..._white-paper_2025_2505.21476.pdf`, summary table p. 8 and
  Table on p. 170; Eqs. 9.1, 9.3, 9.4 on pp. 171-172) prints HVP LO (lattice) 7132(61), HVP total
  7045(61), HLbL 115.5(9.9), QED 116 584 718.8(2), EW 154.4(4), total 116 592 033(62), all × 10⁻¹¹:
  identical to `data/pdg-2026-typed/g2_review.yaml`. Its WP20 column has 116 591 810(43), the value of
  the row `sm-hvp-dispersive-2020`.
- So the eval uses the 2025 numbers; they were typed from the PDG files, and the primary papers on
  this machine agree digit for digit. The provenance could cite both; no counted target changes.

## Not used from the folder, and why

- `muon_lifetime_MuLan_1211.0960.pdf`: not read (time); `particle/leptonic-decay-rates` may want it.
- `BESIII_X2370_*.pdf`: the η(2370) mass is already in the glueball view from the PDG listing.
- `muonic-deuterium_n2-levels_theory_Krauth_1506.01298.pdf`: an older theory summary for muonic
  deuterium; the eval uses CODATA 2022's coefficients.
- Muonic helium-4: CODATA 2022 prints the measurement (1378.521(48) meV) and the formula, but its
  Table XVI has "No data available" for an electron-side alpha radius and no paper here prints the
  scattering value, so there is no input to ask the question with.

## What I would do next

1. Compute the two-loop vacuum polarization (Källén–Sabry) and the muon self-energy for the 2S–2P
   interval, so that `muonic-leading-order` grows into a derived answer good to about 0.02 meV
   and the status quo's cell stops being a lookup.
2. Split the counted input by method once the numbers are on the machine (the 2017 to 2020 hydrogen
   measurements one by one), as cases of the view.
3. The 2S hyperfine splitting of muonic hydrogen and the fine structure of muonic helium-3
   (144.958(114) meV measured, 144.979(5) calculated; printed in the helium-3 paper) as a QED test
   that does not depend on a radius.

## Data wishes for the owner

- Xiong et al. (PRad), Nature 2019, and Bernauer et al.'s long paper: the PRad radius here is typed from
  the PRad-II proposal.
- CODATA 2010 and 2014 reports: the 2010 radii here are secondary printings from Pohl et al. 2016.
- The hydrogen measurements after 2016 (Beyer 2017, Fleurbaey 2018, Bezginov 2019, Grinin 2020,
  Brandt 2022): the names are from the reference lists of the papers here; no numbers are typed.
- Sick's analyses of electron scattering on helium-3 and helium-4: the alpha radius would open a
  muonic helium-4 case.
- Pachucki et al. 2024 (the theory behind CODATA's Table XV), term by term: needed for item 1.
