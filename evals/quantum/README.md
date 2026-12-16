# evals/quantum — foundations and the quantum-era laboratory

The pack asks what is measured in the experiments that made quantum mechanics necessary and in those that test
its strangest claim, entanglement. Several helpers add evals here; each section below belongs to one of them.
The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md).

## Foundations: Bell, GHZ, Leggett, delayed choice, the eraser

Some theories in this repository take the correlations of entangled systems to be carried by a local medium,
some claim to derive them without computing a number, and most have no state of two particles at all
([what each row says](bell-chsh/ROWS_ON_ENTANGLEMENT.md)). These evals make them answer the experiments. Each question is put so that a theory with no
wave function can read it: two (or four) systems are prepared together, the source is described by what was
measured on it beforehand, the analysers are set along stated directions, and the theory is asked for the
combination of correlations or the ratio of counts that the experiment reports.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [bell-chsh](bell-chsh/README.md) | `bell.chsh` | printed S of Innsbruck 1998, Delft 2015-2016 (both runs combined), Munich 2016 (three runs) | 5 (+8 off-grid) | yes |
| [bell-human-choices](bell-human-choices/README.md) | `bell.chsh` | BIG Bell Test 2018: S with settings typed by people, given S with a quantum random number generator, Vienna and Munich | 2 | yes |
| [bell-nist-published](bell-nist-published/README.md) | `bell.ch_ratio` | NIST 2015, the dataset of the paper: the two counts printed in its Table I | 1 | no (one number) |
| [bell-nist-raw](bell-nist-raw/README.md) | `bell.ch_ratio` | NIST 2015: the experiment's own count tables for six runs, read directly | 6 (+4) | no (the published inputs are those of another dataset) |
| [bell-munich-raw](bell-munich-raw/README.md) | `bell.chsh` | Munich 2016: the event files of two runs, read directly, by heralded state | 4 | no (the events behind two cases of bell-chsh) |
| [ghz-mermin](ghz-mermin/README.md) | `ghz.four_photon` | four-photon GHZ test, Zhao et al. 2003: the fourth correlation and the MABK value | 1, two numbers (+5) | yes |
| [leggett-inequality](leggett-inequality/README.md) | `bell.leggett` | Gröblacher et al. 2007: Leggett's combination at 20° | 1 (+8) | no (one number; the verdict on Leggett's bound depends on the error treatment) |
| [delayed-choice](delayed-choice/README.md) | `interference.delayed_choice` | Jacques et al. 2007: fringe visibility with the paths recombined, and not, chosen after the photon entered | 2 (+6) | no (the source prints no errors) |

No quantum-eraser eval: Kim et al. (2000) print no numbers (see the delayed-choice README).

**What the evals can and cannot show.** They rank a theory that predicts the measured correlations above one
that is bound by Bell's inequality; `local-hidden-variables` is in the repository to fail them. They do not
separate quantum mechanics from theories built to give the same statistics (`pilot-wave`, `superdeterminism`):
those rows borrow the status quo's answers, are drawn as borrowing, and differ only in their stances. A theory
that has no account of two systems prepared together is out of scope here, and that is an honest outcome; a
theory that says the correlations are carried by local variables must answer at most 2 and fails.

**Who is favoured by these evals existing.** Quantum mechanics: every experiment here was designed by people who
expected it to pass, the sources are characterised in its language, and the person who added the evals knew
its answers (they are named under `selected_for`). The evals therefore count as places where a known claim is
checked, not as passes that could have failed. What could have failed, and did not, is the experiments
themselves.

**Error model, one rule.** Where a source's characterisation is handed to the theory as an input and has an
uncertainty, the target's error is its printed error in quadrature with that uncertainty carried to the target
(bell-chsh, bell-human-choices, bell-munich-raw, ghz-mermin). The harness has no way to let each theory propagate an input's
uncertainty through its own formula without calling the result the theory's own ±. The price: a theory that
does not use the characterisation (a bound) is compared with a slightly inflated error, in its favour. The
Leggett eval is the exception, says why, reports both treatments and is not counted; ghz-mermin reports both as
well (the reviewer's finding: each choice, as made, favoured quantum mechanics).

**Known weaknesses.** Five to ten numbers per eval; one "typical" run from Innsbruck; for Munich the source is
characterised only by its own preceding run. The CHSH eval states each source by two correlations, which is
already most of a quantum description. The raw NIST counts are not described by the published nominal
parameters at their counting precision (bell-nist-raw), so on those six runs both the status quo and the local
bound fail, on opposite sides.

## The quantum-era laboratory (owner: pk-interference)

The experiments of 1914 to 1923 that a classical particle and a classical wave could not answer, and the quantum Hall effect. Each asks for the number that was read off the apparatus, from inputs a theory has to respond to (an angle, two frequencies, a wave-length, quantum numbers, an integer).

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [double-slit-electrons](double-slit-electrons/README.md) | `matterwave.two_slit_fringes` | Bach et al. 2013: ratio of two lengths read off Fig. 2 | 1 (+4) | no: a figure reading |
| [molecule-diffraction](molecule-diffraction/README.md) | `matterwave.grating_first_order_angle` | Juffmann et al. 2012: first orders of 514 u and 1298 u molecules, read off Fig. 4 | 2 (+4) | no: a figure reading |
| [compton-shift](compton-shift/README.md) | `photon.scattered_wavelength_shift` | Compton 1923: Mo K-alpha at 90°, gamma rays at 45°, 90°, 135° | 4 (+5 off-grid) | no: the source prints no errors |
| [photoelectric-h](photoelectric-h/README.md) | `photoelectric.stopping_potential_difference` | Millikan 1916 (sodium, Fig. 5 and the four pairs of lines of Table II); Loparco et al. 2016 (Sb-Cs photomultiplier) | 6 (+4) | yes |
| [franck-hertz](franck-hertz/README.md) | `electron.inelastic_collision_spacing` | Franck and Hertz 1914, mercury | 1 (+4) | yes |
| [millikan-charge-quantization](millikan-charge-quantization/README.md) | `charge.drop_ladder_integrality` | Millikan, *The Electron*, Tables V and VII: thirteen charges of one oil drop and five of another, each divided by the charge of one captured ion; distance from whole numbers | 2 (+3) | yes; error from the book's stated accuracy (one-half of 1 per cent) |
| [stern-gerlach](stern-gerlach/README.md) | `atom.beam_magnetic_deflection` | Gerlach and Stern 1922, silver: the moment (mean of two photographs) and the count of beams | 2 (+4) | yes |
| [zeeman-lande-g](zeeman-lande-g/README.md) | `atom.lande_g_factor` | NIST ASD: 17 levels of Hg I with measured g | 17 (+5) | no: no errors in the file |
| [quantum-hall](quantum-hall/README.md) | `hall.quantized_resistance` | von Klitzing's table of nine absolute measurements to 1988, as their weighted mean | 1 (+5) | yes |
| [quantum-hall-universality](quantum-hall-universality/README.md) | `hall.plateau_resistance_difference` | Janssen et al. 2012, graphene against GaAs | 1 | yes |

**What these evals can and cannot show.** They fail the two classical pictures that the experiments were built to decide against: light as a wave without quanta (`classical-wave-light`: no Compton shift, photoelectron energy from the intensity) and matter as particles without waves or quantised orientation (`classical-particle`: one broadened band in the Stern–Gerlach magnet). They do not separate quantum mechanics from the old quantum theory of 1913 to 1924, which gives the same numbers for every case here except the g-factors. The two interference evals are figure readings, because the papers print no positions: they show that fringes and diffraction orders exist where a wave of wavelength h/(m v) puts them to about ten per cent, and no more. The row `hydrodynamic-pilot-wave` (the walking-droplet analogue taken as a theory of the electron) declines both, because the droplet experiments in the upload give it no fringe law; it is scored on the Bell evals, where it is a local theory and fails. The quantum Hall evals rank nothing yet: no row in the repository predicts another plateau resistance.

**Who is favoured by these evals existing.** Quantum mechanics. Every one of these experiments is in the textbooks because it came out that way, and the person who added the evals knew the answers (`selected_for`). The old papers print few numbers and fewer errors; where an error is ours the eval says so, and where the source prints none at all (Compton) the eval is shown and not counted.

**Typed numbers.** All in `data/quantum-lab/`, each with the string as printed; `python3 data/quantum-lab/check_typed_numbers.py` finds every string in the source. The scans of 1914 to 1923 were read on the page images as well as in the OCR text, which had lost decimal points, subscripts and one table column.

## Raw records of quantum optics: upload folder 17 (owner: pk-zenodo)

Eight Zenodo records in the owner's uploads. Three evals were built from the two records whose raw counts support
a measured number with an error of its own; the other records are described below with the reason nothing was
built. Nothing is typed from these records: `build.py` reads their files directly (sha256 in each eval.yaml);
the one number typed from a paper (the coincidence window of the Innsbruck experiment) is in
`data/zenodo-quantum/` with its checker.

| eval | observable | data | cases | counted |
|---|---|---|---|---|
| [hom-quantum-dot](hom-quantum-dot/README.md) | `photon.pulse_train_interference` | Zenodo 18234291: four coincidence histograms of a pulsed quantum-dot source, behind one beam splitter and in an interferometer with a one-period delay | 1, two numbers (+5) | no: one case; the upload has no description of the record and the layout is read off the histograms |
| [photon-antibunching](photon-antibunching/README.md) | `photon.zero_delay_coincidences` | the same record: the two histograms behind one beam splitter | 2 (+5) | no: the status quo declines (the number is a property of the source); it ranks the two classical pictures only |
| [bell-innsbruck-raw](bell-innsbruck-raw/README.md) | `bell.chsh` | Zenodo 7185335: the time tags of eight 10 s runs of the Innsbruck 1998 experiment; coincidences found here | 2 (two runs each) | no: the experiment behind one case of bell-chsh |

**What they show.** *hom-quantum-dot* is the one place in the repository where the two classical pictures of
light are asked the same question and fail in different ways: when successive pulses of a single-photon source
meet on a beam splitter, 3.6 per cent of the chance coincidences remain at zero delay; a classical wave cannot
go below 50 per cent (`classical-wave-light`, at its bound), independent particles give 48 per cent
(`classical-particle`), and a photon that is a wave in the interferometer and clicks once gives 25 per cent
(`wave-or-particle-at-entry`, with a two-photon rule added here). Quantum mechanics, told what the same source
did under the reference condition, predicts 0.0357 and 0.773 against 0.0364 ± 0.0012 and 0.767 ± 0.006. The
light itself already contradicts a wave: behind a single beam splitter its zero-delay coincidences are 2.3 per
cent of chance, where any wave gives at least 100. *photon-antibunching* asks for that number by itself: the
wave row answers 1.02 and 1.01 against 0.0214 and 0.0233, one particle per pulse answers 0, and the status quo
declines, because quantum optics allows any value from 0 up and takes the residual of a real source as
measured. *bell-innsbruck-raw* shows that the printed S of the 1998
paper follows from the public time tags (2.726 ± 0.024 for the paper's run with the experimenters' own window,
against their 2.728 ± 0.024), that three more runs of the same afternoon agree, and how S depends on the
coincidence window. `local-hidden-variables`, with fair sampling, fails by 32 standard deviations.

**What they do not show.** Two photons at one beam splitter do not test locality, and `local-hidden-variables`
declines that eval with the reason. The Innsbruck experiment detects one photon in twenty and selects pairs by
time: a local theory that rejects fair sampling is not excluded by it (bell-innsbruck-raw says so under
`theory_laden`); the experiments that close that door are Delft, NIST and Munich, in the section above.

**Who is favoured.** Quantum mechanics; its answers were worked out before the error rules were fixed and the
rows are named under `selected_for`. None of the three evals is counted.

**The records from which nothing was built.**
- *HOM_hyperentangled-photons_18833943.* Coincidences of photon pairs from a down-conversion source on a beam
  splitter against the delay of one arm (within a pair, and between independent pairs), the same resolved by
  polarization for the two states HV + VH and HV − VH in six bases, joint spectra from a time-of-flight
  spectrometer, and the poling pattern of the crystal. The pairs are entangled in frequency bins as well as in
  polarization, so the coincidences beat between a dip and a peak as the delay is scanned. The upload has no
  description of the record, and a question a theory could read (which state, which spectrum, which delay) could
  not be written from the file names alone in the time there was. It is the richest record of the eight: the
  sign of the beat for the symmetric and the antisymmetric state is a statement about entanglement that no
  wave or particle picture makes.
- *wave-particle-duality_photon-subtraction_24148733.* Homodyne quadratures of light heralded by n = 1, 2, 3
  detected photons, at six tap reflectivities, and the phase contrast S of the quadrature variance with
  bootstrap errors (0.046 ± 0.005 to 0.365 ± 0.005). The numbers carry errors, but no prediction can be made
  from the stated apparatus: the record's own first-principles model (two squeezers of stated gain, the tap,
  n clicks, 74 per cent efficiency; `code/labframe_S.py`) gives 0.005 to 0.27 where 0.05 to 0.37 is measured,
  and the paper's comparison goes through a parameter fitted to the same reconstructed state. An eval would
  score the fit, not a theory. No row here has a statement about the quantity either: it is not the
  visibility-against-distinguishability relation of a two-path interferometer.
- *electron_atomic-scale-double-slit_18189081.* Diffraction images of a focused electron probe on silicon at
  300, 500 and 900 K and multislice simulations with correlated and uncorrelated atomic vibrations (arrays of
  321 × 316). The comparison in the paper is image against simulation; the images carry no errors, and the
  prediction needs a multislice calculation with a phonon model (the record's README recommends a GPU; the
  notebook and the force-constant file it lists are not in the upload). Not a question any row but the status
  quo could be asked.
- *multiphoton-interference_entanglement-induced_10927445.* Four-fold coincidences of two pair sources against
  a wave-plate angle for the states Ψ+ and Ψ−, with the singles and the two- and three-fold counts, and
  two-qubit polarization tomography of both sources (36 bases). No description in the upload. The tomography
  gives the correlations of each source in the three bases h/v, d/a, r/l, which a local model can reproduce
  (perfect correlations in a few fixed bases do not test locality), and a CHSH value computed from them would
  assume the linearity of quantum observables. The four-photon interference itself has no row to answer it
  but quantum mechanics.
- *quantum-eraser_open-source-kit_18001275.* Build files of a teaching kit (circuit boards, printed parts, an
  assembly guide) and eight photographs of its output. No measured numbers.
- *Munich_atoms_Bell-test_Rosenfeld-2017_22936124.* Used in the second session: bell-munich-raw, above.
