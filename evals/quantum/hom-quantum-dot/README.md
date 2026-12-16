# quantum/hom-quantum-dot — two photons at one beam splitter (shown, not counted)

**What is asked.** A source sends one pulse of light every 12.5 ns through an interferometer whose arms differ
by one pulse period, so that each pulse meets the one before it on a balanced beam splitter. A detector stands
at each output. If the two pulses ignore each other, half of the pairs leave by different outputs and give a
coincidence at zero time difference. The eval asks how many do: the area of the coincidence peak at zero, and
of the peaks at plus and minus one period, as fractions of the peaks far from zero. This is the
Hong–Ou–Mandel experiment in the form used for pulsed single-photon sources.

The three pictures of light answer differently, which is why the eval is here.

| picture | zero-delay fraction | one-period fraction |
|---|---|---|
| independent particles, one per pulse | 1/2 | 3/4 |
| a classical wave, pulses of steady intensity and no fixed phase from pulse to pulse | at least 1/2 | at least 1 |
| quantum field, one photon per pulse, successive photons alike | 0 | 3/4 |

A particle picture gets the side peaks right (they are counting: one particle cannot be at both detectors) and
the middle wrong. A wave picture gets interference in the middle, but a wave divides at every beam splitter, so
it can never empty the middle peak below one half, nor lower the side peaks. Only a theory in which two quanta
interfere as a pair gives both numbers.

**Data.** Zenodo record 18234291, in the owner's uploads (folder 17, `HOM_quantum-dot_hollow-core-fibre`). Four
coincidence histograms, 7000 bins of 50 ps: `g2.txt` and `g2_with_laser.txt` (the light behind a single beam
splitter), `hom.txt` and `hom_with_laser.txt` (the interferometer). `build.py` reads them directly; the pulse
period is found from the histogram. The upload has no description of the record (see "Known weaknesses").

| histogram | coincidences, zero peak | mean far peak | zero / far | ±1 period / far |
|---|---|---|---|---|
| g2.txt | 78 140 | 3 654 136 | 0.02138 ± 0.00008 | 1.0205 |
| hom.txt | 89 548 | 2 547 833 | 0.03515 ± 0.00012 | 0.7836 |
| g2_with_laser.txt | 1 009 | 43 361 | 0.0233 ± 0.0007 | 0.9995 |
| hom_with_laser.txt | 1 505 | 41 381 | 0.0364 ± 0.0009 | 0.7667 ± 0.0031 |

**The case.** One. A theory is told the three numbers that describe the light with the laser (its coincidence
fractions behind a single beam splitter at zero, one and two periods) and what the same source did without the
laser (the reference: the same three numbers, and the two interferometer fractions). It is asked for the two
interferometer fractions with the laser: 0.0364 and 0.7667. The bright measurement is the characterisation and
the faint one the target, so that the error of the inputs is small against the error of the targets.

The measurement without the laser is not a second case, because nothing else in the record says how alike
successive photons of this source are: the interferometer is the only instrument that measures it. A case in
which the overlap is given and the dip is asked would be asking for its own input.

**Error model (fixed before any theory was run).** Counting errors from the raw counts; the relative scatter of
the 24 far peaks, taken whole, as the error of the normalisation; and, in quadrature and one to one, the
counting errors of the inputs that stand in the same place in the question (the pack's rule for a source
characterised by a measurement). The result is 0.0364 ± 0.0012 and 0.767 ± 0.006. The counting errors alone are
0.0009 and 0.003.

**Who is favoured by this eval existing.** Quantum mechanics. The experiment was built by people who expected a
dip, the light is described in the language of quantum optics, and the person who added the eval had worked the
quantum answer out by hand (0.0357 and 0.773) before fixing the error rule. It is a place where a known claim
is checked against raw counts. What the eval can honestly show is the size of the failure of the two classical
pictures, which does not depend on the error rule: one half against 0.036.

**What it does not show.** Entanglement. Two photons leaving a beam splitter together are in an entangled state
of the two output modes, but nothing here tests locality: the photons meet at one place and a local model can
reproduce the counts. A row whose only statement is locality is out of scope, and that is the honest outcome.

**Known weaknesses.**
- The layout is inferred from the histograms and the file names, not from a description. The side peaks at
  three quarters are the signature of the one-period interferometer, and the two are equal to within their
  counting error, as a balanced second beam splitter requires; but no document in the upload says so.
- We do not know what "with laser" changes. The question only assumes the same source in the same
  interferometer. If the interferometer was realigned between the two measurements, the reference is a poorer
  description than the error says.
- Whole-window peak areas mix things. Tails of the neighbouring peaks reach into the zero-delay window (of the
  78 140 counts of g2.txt there, 42 412 lie within 2 ns of zero), and the formulas treat every count in the
  window as light of the pulse itself. The "overlap" 0.950 that the status quo takes from the reference absorbs
  this and is not a clean measurement of how alike the photons are; the prediction for the second condition
  is affected only through the difference between the two conditions, by less than half the error.
- One case, two numbers. Not counted.
- A classical wave is asked a question whose inputs it cannot accept (a zero-delay fraction of 0.023 behind a
  single beam splitter is already impossible for a wave). It answers with its bound.
- The same formulas, with the arms' balance and the overlap taken from the reference, are what the status quo
  uses; a different but equally standard treatment of the slow brightness structure would move the prediction
  for the side peaks by a few parts in a thousand, less than the error.
