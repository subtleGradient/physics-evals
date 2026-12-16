# electromagnetism/hertz-wave-speed-air

**What is asked.** An oscillating current acts on a detector 7.5 m away through the air. How much later does
its action arrive there? Measured (Hertz, 1888): the delay that corresponds to 320,000 km/s, with his own
statement that the speed "can scarcely be greater than half as much again, and can scarcely be less than
two-thirds" of that. One number: 2.3e-8 s, with a sigma of 21 %.

**Why it is here.** It is the experiment that decided between the two electrodynamics of the 1880s. In the
theories of Weber and Neumann the forces between charges and currents act at a distance without delay; in
Maxwell's the action is carried by the field at the speed of light. Hertz set out to find a delay in air and
found one of the right order. The eval ranks those two on the number he printed.

**Error model, stated before any theory was run.** Hertz's two bounds are read as plus and minus two standard
deviations of the delay. That reading is ours.

**How far the number can be trusted.** Not far, and Hertz says so. It rests on a period computed with a theory
he calls doubtful, and on a ratio of the speed in air to the speed on a wire (75 : 47) that he later attributed
to the resonances of his lecture room. In 1892 he called the quantitative part of this research doubtful and kept
only the first conclusion, that the action is not instantaneous. The eval is built to test exactly that much:
with a sigma of 21 %, it separates "no delay" (4.8 sigma) from "delayed at about the speed of light" (0.3 sigma) and
nothing finer. The passages are quoted in [the data file](../../../data/hertz-electric-waves/finite_velocity.yaml).

**Who is favoured.** Maxwell's theory and everything that contains it; both answers were known when the eval was added (`known_when_added` in eval.yaml).

**Expected, written before running.** Speed of light: delay 2.50e-8 s against 2.34e-8 s, 0.32 sigma, PASS. No
delay: 4.8 sigma, chi-squared 23, FAIL.

**Weaknesses.** One number; an error read out of a sentence; a measurement its author half withdrew. The
clean later measurements (Sarasin and de la Rive 1893, from the secondary literature) are not on this machine.

Data: [data/hertz-electric-waves/](../../../data/hertz-electric-waves/PROVENANCE.md).
