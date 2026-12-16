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
