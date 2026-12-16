# mechanics/cavendish-1798 (shown, not counted)

**Status.** `counts: false`. The error model is ours, and the status quo's verdict depends on it: it
passes with the errors as stated (chi-squared 3.6 for 2 cases), fails if they are halved (14.4) and passes
if they are doubled. By the rule of this session an eval whose verdict turns on an error chosen by its
author is shown and not summed.

**What is asked.** Cavendish hung two small lead balls from a wire, brought two 158 kg lead spheres near
them, and compared the pull of the spheres with the pull of the Earth. From the comparison he computed the
mean density of the Earth in units of water. The eval gives what he used of the Earth (the length of the
seconds pendulum, which is the local gravity, and the Earth's diameter) and asks for the density he found.

**Why this is a test.** The density of the Earth follows from Newton's law as 3g/(4πGR). A theory that has
a value of G, from any source, predicts the number Cavendish's balance gives. The eval therefore compares
the G that acts between two lead spheres 0.2 m apart with the G a theory uses everywhere else.

**The data.** The table of results on p.520 of the paper: 29 determinations in 17 experiments, 6 with a
first wire (time of vibration 15 minutes) and 23 with a stiffer one (7 minutes). The table was typed from
the page image, because the OCR of that page is unusable; fifteen of the 29 densities are legible in the
OCR and are checked by machine, and the others were read twice on the image at two resolutions.

| case | determinations | mean density | error (ours) | Cavendish's printed mean |
|---|---|---|---|---|
| first wire | 6 | 5.31 | 0.12 | 5.48 |
| second wire | 23 | 5.48 | 0.040 | 5.48 |

The first wire's six printed values do not average to the 5.48 that Cavendish states for it. The targets
are the means of the printed values.

**The error model** is in `eval.yaml`: the standard error of each mean from the scatter of its
determinations. It is ours and was fixed before any theory was run.

**What the status quo scores and why.** 5.52 from today's G: 0.8 standard errors above the second wire
and 1.7 above the first. PASS. Every theory with Newton's law and the same G gives the same number, so the
eval does not rank the theories of gravity on the board against each other; it would fail a theory whose
laboratory G differs from its planetary G by more than about 1.5 %.

**Who is favoured by this eval existing.** Newton's law with one constant, and so every theory that
reduces to it. It was added knowing that the status quo passes: the agreement of Cavendish's number with
the modern one is textbook knowledge. It is named under `selected_for`.

**Known weaknesses.**
- One apparatus, one experimenter, and a reduction taken on trust (checked only to 1.5 % by recomputing
  his uncorrected formula).
- The error is the scatter of the determinations; common errors of the apparatus are not in it.
- The answer is one number asked twice: the two cases differ only in the label of the wire.
