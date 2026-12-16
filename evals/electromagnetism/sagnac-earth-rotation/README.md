# electromagnetism/sagnac-earth-rotation

**What is asked.** A square ring laser 3.6 m on a side lies flat on the floor of the Gran Sasso
underground laboratory. Light goes round it both ways. Because the Earth turns, the two beams have
slightly different frequencies and beat against each other. The eval gives the ring's scale factor, the
latitude and the Earth's rotation rate and asks for the beat frequency.

**Why it matters.** This is Sagnac's experiment (1913) with the Earth as the turntable, first done by
Michelson and Gale in 1925. It is the standard evidence against an ether that is carried along by the
Earth: such an ether would show no beat. A stationary ether and special relativity give the same answer to
first order in the rotation, so the eval does not separate those two.

**The data.** One number: the mean beat frequency over 70 days from 1 October 2019, 280.4008 Hz, read
from the legend of Fig. 2 of arXiv:2003.11819 (it is not in the text of the PDF). The geometry and the
latitude are from the text.

**The error model** is the orientation of the ring, 1 mrad, which is 0.31 Hz; see `eval.yaml` for
where the milliradian comes from and for what a pass therefore means. The instrument itself resolves a
microhertz; the absolute prediction is limited by how well the ring's normal is known.

**What is scored by whom.**

| theory | answer | expected |
|---|---|---|
| status-quo, classical-electrodynamics, ether-lorentz, ether-rigid | S Ω sin(latitude) = 280.02 Hz | pass, 1.3 standard errors |
| stokes-dragged-ether | 0 | fail |

**Who is favoured by this eval existing.** Every theory in which light does not take part in the Earth's
rotation. It disfavours the carried ether, and with `fizeau-drag` it leaves that theory no classic
experiment it passes except the one it was invented for.

**Could the pass have failed?** No, and the cells say so (`selected_for`). The 1 mrad is the authors'
reading of the difference between the expected and the measured mean, so every row that answers
S Ω sin(latitude) lands about 1.3 of these standard errors from the measurement by construction (2.6 if
the milliradian is halved, 0.65 if doubled). The pass shows only that the difference is of a size the
experimenters find unremarkable for the mounting of a 3.6 m ring. What the eval does show is the failure
of the carried ether, by hundreds of standard errors in every variant.

**Known weaknesses.**
- One number, with an error that the experimenters infer from the discrepancy itself.
- The measured mean was read from a figure legend and is not machine-checked.
- Michelson and Gale's 1925 paper, with an independent geometry and a printed error, is not in the
  owner's files; Sagnac's 1913 papers are not either.
- The scale factor hides the wavelength and the geometry, so a theory in which the beat depends on them
  differently cannot say so here.
