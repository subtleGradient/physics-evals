# quantum/franck-hertz

**What is asked.** Electrons are accelerated through a vapour whose resonance line has a given wave-length. How many volts apart are the successive maxima of the current that reaches the collector?

**Data.** J. Franck and G. Hertz, Verh. Dtsch. Phys. Ges. 16, 457 (1914), for mercury: "the values of the distance between two neighbouring maxima all lie between 4.8 and 5.0 volts, so that we take 4.9 volts as the right value". The wave-length 253.6 nm is the one they give for the mercury resonance line. The sentence was typed from the OCR text and read on the page image.

**Error model (written before any theory was run).** 0.1 V, half the printed range, as one standard deviation.

**What the status quo scores, and why.** hc/(eλ) = 4.89 V: the electron gives up exactly the energy that lifts the atom to the level from which the resonance line is emitted.

**Who is favoured by its existing.** Quantised atomic levels with Bohr's frequency condition. A classical atom can take any energy and a heavy one takes almost none elastically, so there is no periodic structure to measure; the row `classical-particle` declines the question and says why, which is recorded as out of scope and not as a pass.

**Probes.** With one case the eval cannot be probed properly: the jitter of the one input and four off-grid wave-lengths show only that a theory has a formula in the wave-length, not that the formula is right anywhere else. `./pe scan` looks for the scored number in a theory's files instead, and a match is read by a person.

**Weaknesses.** One case, one vapour (the two modern papers in the upload, physics/0106029 and physics/0402012, discuss the tube and a low-energy resonance and print no spacing with an error). The resonance wave-length is an input, so the eval tests E = hc/λ and the existence of a threshold and not the level structure of mercury. A slow growth of the spacing with order in modern tubes (from memory, unchecked; not in the upload) would be inside the 1914 error. A blind draw from the prior is not a FAIL about one time in 33: one number with an error of 2 per cent on a logarithmic prior three decades wide, so 3 per cent of the prior is PASS or TENSION and 1.8 per cent is PASS (computed from the window and checked with 20 000 draws through the scoring code; the independent reviewer's Monte Carlo gave 3.5 per cent for not-FAIL). The prior was not widened to hide this. A PASS on this eval alone is weak evidence.
