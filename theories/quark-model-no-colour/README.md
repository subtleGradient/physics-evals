# quark-model-no-colour

The 1964 quark model taken literally: one copy of each quark, charges +2/3 and
−1/3, no colour quantum number, no gluons.

**What it answers.** `collider.r_ratio` only: R = Σ Q_q² over the flavours above
threshold (2/3 for u, d, s; 10/9 with charm; 11/9 with bottom).

**Why it is here.** It is the textbook wrong answer that the R measurement
killed: the data sit a factor of three higher, which is the number of colours.
It calibrates `particle/r-ratio-continuum`: if that eval could not fail this
theory it would not be measuring anything.

**Parameters.** None fitted. The two thresholds are measured meson masses.

**Added for the jet and parton evals.** Taken literally the model also says that the quarks carry all
of a proton's momentum, that a proton holds no antiquarks, and that electron-positron annihilation
gives two jets and never three (`modules/partons_and_jets.py`). It fails `particle/parton-sums` (the
fits find 59 % of the momentum on quarks, and more anti-down than anti-up) and
`particle/three-jet-rate-energy` (a fifth of the events have three jets). `particle/colour-factors` is
out of scope: there is no force quantum whose couplings could be weighed.
