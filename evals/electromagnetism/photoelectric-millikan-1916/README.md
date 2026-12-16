# electromagnetism/photoelectric-millikan-1916

**Asked.** Light of one spectral line ejects electrons from a fresh alkali surface; a retarding potential
stops the fastest. Change the line. By how many volts does the stopping potential change?

**Why.** Einstein's 1905 light quantum predicts a straight line of stopping potential against frequency with
the same slope h/e for every metal. Millikan set out to test it, did not believe the hypothesis, and found the
line and the slope to half a percent. A wave without quanta has no such law.

**Data.** R. A. Millikan, Phys. Rev. 7, 355 (1916), typed from the scan
(`data/tabletop-originals/millikan1916.yaml`): the slope for sodium from his Fig. 5 (4.124 × 10⁻¹⁵ V/Hz), nine
further slopes for sodium from Table II, each between the line 5461 Å and another line, and the mean for
lithium. Six cases: Fig. 5; one per comparison line of Table II (rows with the same line are averaged, since one
question has one answer); lithium. Each case asks for the potential difference between two lines, which is the
printed slope times the frequency difference.

**Error model (stated before any theory was run).** Fig. 5: his "maximum uncertainty" of 0.5 %. Table II: he
gives "1 per cent. to 4 per cent." without assigning rows; 2.5 % per row. Lithium: 1 %, as printed.

**Who answers (run of 2026-12-16, no probes).** `status-quo` (h/e from the defined constants,
4.1357 × 10⁻¹⁵ V/Hz): PASS, χ²/dof 0.34. `classical-wave-light` (no dependence on frequency; our reading of that
theory, flagged `implied`): FAIL. Both outcomes were known when the eval was added.

**Weaknesses.** Millikan's h was 0.9 % below today's because his electron charge was low; the slope in volts per
hertz does not contain his charge, and that is what is scored. Locating the potential where the current vanishes
is a judgement he describes at length. The six cases share an apparatus.
