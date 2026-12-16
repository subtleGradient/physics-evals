# dynamics/solar-system-perihelion-residuals

**Question.** The same as `dynamics/solar-system-extra-acceleration`: beyond GM/r², how much more (or
less) is each planet pulled towards the Sun? Here the answer is compared with the fitted values, not with
zero.

**Why it is here.** The older eval had only the half-widths of the INPOP "supplementary advances of
perihelia" and centred them on zero, because the fitted central values were printed nowhere on the
machine; it is shown and not counted for that reason. The critique of emergent gravity by Hees, Famaey
and Bertone (arXiv:1702.04358, in `~/Uploads/02a_…/verlinde-emergent`) prints them in its Table II:

| planet | supplementary advance, mas per century |
|---|---|
| Mercury | 0.4 ± 0.6 |
| Venus | 0.2 ± 1.5 |
| Earth | −0.2 ± 0.9 |
| Mars | −0.04 ± 0.15 |
| Jupiter | −41 ± 42 |
| Saturn | 0.15 ± 0.65 |

The half-widths are the six numbers the older eval already uses. The data are typed in
`data/modified-gravity-tests/perihelion_residuals.yaml` (PDF p.8; the page image was read as well).

**What the theory sees.** GM of the Sun and the planet's mean distance, as before; the observable is the
same (`orbit.anomalous_acceleration`), so every row that answers the older eval answers this one with the
same number.

**Error model (fixed before any theory was run).** The printed central value, converted to an
acceleration that is constant over the orbit, with the printed half-width as one standard deviation.
Gaussian, PASS for p ≥ 0.0027. The half-widths are not standard errors (see `theory_laden`): they are the
range of imposed perihelion rotation over which the ephemeris fit is not degraded by more than 5%.

**Counted?** As written, yes: measured values with published intervals. It must not be counted together
with `dynamics/solar-system-extra-acceleration` (same numbers); that one is shown and not counted.
Reviewer's ruling (third session): counted, with the verdict as a band in chi2 per degree of freedom (PASS up to 2),
because the intervals are the source's own but are not standard errors. Zero is at 0.27 per degree of freedom and
stays a PASS unless the intervals are 2.7 times narrower than a standard deviation; `mond-simple-mu` fails by seven
orders of magnitude under either reading. The zero-centred twin, `dynamics/solar-system-extra-acceleration`, is shown
and not counted, so the six numbers are counted once.

**Who is favoured by this eval existing.** Every row that adds nothing at the planets: zero is inside all
six intervals (χ² = 1.6 for six values). The rows it fails are the ones the older eval fails, by the same
four or more orders of magnitude. Moving the centre from zero to the fitted values changes no verdict on
the board; it removes the construction that put the status quo's answer at the centre.

**Weaknesses.** Those of the older eval: a rate converted to an acceleration under an assumption about
its radial dependence; six numbers from one fit scored as independent; a general-relativistic ephemeris.
The central values come second-hand.
