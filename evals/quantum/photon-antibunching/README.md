# quantum/photon-antibunching — light of a single emitter behind one beam splitter (shown, not counted)

**What is asked.** A quantum dot is excited once every 12.5 ns and its light falls on a balanced beam splitter
with a detector at each output. How often do both detectors click on the light of the same pulse, compared with
how often they click on the light of two different pulses? The eval asks for that ratio: the area of the
coincidence peak at zero time difference over the mean area of the far peaks.

This is the sharpest single statement a wave theory of light makes about photon counting. If light is a wave
of intensity I, each detector's click rate follows the intensity it receives and the ratio is ⟨I²⟩/⟨I⟩², which
is at least 1 for any fluctuating quantity and at least as large as the same ratio for two different pulses.
If a pulse carries one indivisible quantum, the two detectors cannot both click and the ratio is 0.

**Data.** Zenodo record 18234291 in the owner's uploads: `g2.txt` and `g2_with_laser.txt`, coincidence
histograms of 7000 bins of 50 ps, read directly. The peak areas are defined as in
[hom-quantum-dot](../hom-quantum-dot/README.md) (every count within half a period of the peak; far level = mean
of the peaks two to thirteen periods away).

| case | zero-delay counts | mean far peak | zero / far | ±1 period / far | ±2 periods / far |
|---|---|---|---|---|---|
| quantum-dot (g2.txt) | 78 140 | 3 654 136 | 0.02138 ± 0.00011 | 1.0205 | 1.0068 |
| quantum-dot-with-laser | 1 009 | 43 361 | 0.0233 ± 0.0007 | 0.9995 | 1.0082 |

**Error model.** Counting error in quadrature with the relative scatter of the far peaks, taken whole: the rule
of hom-quantum-dot, fixed before any theory was run there and used unchanged here.

**What the rows say.**
- `classical-wave-light`: at least 1, and at least the neighbouring fractions: 1.02 and 1.01. It is wrong by
  a factor of fifty; no choice of window or background changes that.
- `classical-particle`: 0, one particle per pulse. It is 0.02 away, which at these errors is also a FAIL
  (200 of them); the closeness column is the fairer summary (47 per cent, against 1 per cent for the wave,
  which is 9340 of the errors away).
- The status quo declines, with the reason: quantum optics allows any value from 0 up, gives 0 for an ideal
  emitter, and does not predict the residual of a real source, which is measured and then used as an input
  (in hom-quantum-dot). An answer of 0 from it would be the particle row's answer under another name.

**Who is favoured by this eval existing.** Nobody passes. It exists to put a number on the statement "a
classical field cannot give fewer coincidences at zero delay than at other delays", which every theory that
takes light to be a wave in a medium, and detection to follow the local intensity, has to answer. Such a
theory is in the position of `classical-wave-light` here unless it says what else decides a click.

**Known weaknesses.**
- The layout is inferred from the histograms and file names; the upload has no description of the record.
- The target depends on what is attributed to the zero-delay peak (78 140 counts in the whole window, 42 412
  within 2 ns of zero); the ranking does not.
- With the status quo declining and both classical rows failing, the eval ranks two wrong pictures and
  nothing else. It is not counted.
- The same two histograms are inputs of hom-quantum-dot.
