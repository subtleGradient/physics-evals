# rayleigh-jeans

What classical physics says about the radiation in a hot cavity, with nothing added.

**Chain.** Maxwell's equations give the field in a cavity 8 pi / lambda^4 modes per unit volume and wavelength.
Each mode is a harmonic oscillator. Classical statistical mechanics gives every oscillator the mean energy kT.
The spectrum is therefore 8 pi k T / lambda^4.

**What it predicts here.** `electromagnetism/blackbody-radiation-constants`: an infinite total emission and no
spectral peak. The module returns the largest and the smallest positive floating-point numbers in their place,
so that the row is drawn as a failure and not as a theory with nothing to say.

**Why it is on the board.** It is the zero of the black-body eval: the answer of any model in which the vacuum is
a classical continuous medium that comes to thermal equilibrium with matter. A continuum theory that wants to
pass that eval has to say which of the two premises it drops, and what replaces it.
