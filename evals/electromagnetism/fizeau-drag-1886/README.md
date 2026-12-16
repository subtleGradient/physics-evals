# electromagnetism/fizeau-drag-1886

**Asked.** Two halves of a light beam pass through the same moving water, one with the flow and one against.
By how many fringes does their interference pattern shift when the flow is reversed?

**Why.** Fizeau (1851) found that moving water carries light along with less than half of its own speed.
Michelson and Morley repeated it in 1886 with longer tubes and faster water. The number separates three
pictures that were all alive at the time: light carried fully by the moving medium (Hertz's electrodynamics of
moving bodies; Stokes's ether inside matter), not at all, or by Fresnel's fraction 1 − 1/n². Special relativity
gives Fresnel's fraction plus a small dispersion term as a consequence of adding velocities.

**Data.** A. A. Michelson and E. W. Morley, Am. J. Sci. 31, 377 (1886), from the Wikisource transcription in
the uploads (`data/tabletop-originals/michelson_morley1886.yaml`): three series (tube length, water speed on
the axis, fringe displacement reduced to 10 m and 1 m/s). The eval undoes the reduction and asks for the
displacement of each series. The dispersion of water is from a modern formula (Daimon and Masumura 2007).

**Error model (stated before any theory was run).** The paper's "possible error" of ±0.02 on 0.434, read as one
standard deviation common to the three series (4.6 %), plus the 1.6 % scatter of the three reduced values as
the independent part.

**Who answers (run of 2026-12-16, no probes).** `status-quo` (velocity addition with the dispersion term,
coefficient 0.453): PASS, χ²/dof 0.85. `fresnel-ether-drag` (0.438): PASS, 0.67, named under `selected_for`
because its pass was known. `hertz-electrodynamics` (1): FAIL, 27 σ. The measured displacements correspond to
0.442 with the constants as we read them.

**Weaknesses.** It cannot separate Fresnel from relativity: they differ by 3 % and the error is 4.6 %; Zeeman's
later measurements did, and are not on this machine. The transcribed wavelength is wrong by a factor of ten and
was corrected by us; with the constants as printed the paper's own coefficient comes out 0.442 rather than
0.434 (both are in `theory_laden`). The individual readings could not be used from the transcription.
