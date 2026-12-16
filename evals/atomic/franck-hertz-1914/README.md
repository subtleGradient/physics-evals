# atomic/franck-hertz-1914

**What is asked.** Electrons are accelerated through mercury vapour and then have to climb a small retarding
voltage to reach a collector. The collector current, plotted against the accelerating voltage, shows maxima at
equal distances. Given two facts from the spectrum of mercury (the wavelength of its resonance line, 253.65 nm,
and the energy of its series limit, 10.44 eV), how many volts lie between neighbouring maxima?

**Measured.** Franck and Hertz, Verh. Dtsch. Phys. Ges. 16, 457 (1914): all spacings between 4.8 and 5.0 V,
adopted 4.9 V (printed p. 463), measured "to a tenth of a volt" (p. 467). One number, sigma 0.1 V. The paper
prints no table of maxima, only curves; nothing was digitised from them. Typed numbers and pages:
[data/franck-hertz-1914](../../../data/franck-hertz-1914/PROVENANCE.md). Spectroscopic inputs:
[data/nist-asd-spectra](../../../data/nist-asd-spectra/PROVENANCE.md).

**Why two sectors.** The answer joins an electron that has fallen through a voltage (e V, electricity) to a
light quantum of the atom (h nu, quantum), as the photoelectric eval does; the tag follows that precedent. The
number measured is in effect h/e: 4.9 V times 253.65 nm over c.

**Who is favoured, and what was known.** Any theory with discrete stationary states and E = h nu gives
h c / (e lambda) = 4.887 V. The authors made the comparison themselves (4.84 V with the constants of 1914,
p. 465), so this outcome was known when the eval was added; `bohr` is named under `selected_for`. The status
quo's answer to a textbook experiment is always known.

**What calibrates it.** The authors did not read their result that way. For them the collisions were elastic
until the electron could ionize the atom, and 4.9 V was the ionization potential of mercury (summary, point 4).
The row `elastic-until-ionization` keeps that picture and is given what spectroscopy says the ionization energy
is: it answers 10.44 V and fails by 55 sigma. A theory with no discrete energy loss at all (elastic spheres, or
a continuous loss) predicts no maxima and has to abstain; that is out of scope, not a pass.

**Error model, stated before any theory was run.** Sigma is the accuracy the paper states. Contact potential and
initial speeds shift every maximum equally and drop out of the spacing. Two things the paper does not discuss
are taken as covered by its 2 %: the small growth of the spacing with the order of the maximum in a real tube,
and which of the three 6s6p triplet levels (4.667, 4.887, 5.461 eV in the NIST table) is excited most often.

**Weaknesses.** One number. The inputs offer the theory two candidate energies and the physics is the choice
between them, so the eval cannot separate theories that agree on E = h nu; it separates them from pictures
without excitation. It does not test why the resonance line of mercury lies where it does: no row on the
board computes the levels of an atom with eighty electrons.

## Results (first run, 2026-12-16 UTC, with probes)

| row | answer | verdict | closeness | note |
|---|---|---|---|---|
| status-quo | 4.888 V | PASS (0.1 sigma) | 100 % | h c / (e lambda); states 0.03 % for the air wavelength |
| bohr | 4.888 V | PASS (0.1 sigma) | 100 % | the same formula (`same_physics_as`), named under `selected_for` |
| elastic-until-ionization | 10.44 V | FAIL (55 sigma) | 6 % | flagged `implied`: the 10.44 V is our step from the authors' premises |

The jitter probe finds each row responding to the input its physics uses and dead to the other, as it should.

