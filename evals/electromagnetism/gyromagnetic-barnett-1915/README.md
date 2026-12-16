# electromagnetism/gyromagnetic-barnett-1915

**Asked.** A steel rod spun about its axis becomes magnetized as if a field had been applied to it at rest.
How strong is that field per revolution per second, and which way does it point?

**Why.** This is the inverse of the Einstein–de Haas experiment (reverse the magnetization of a suspended rod
and it turns) and measures the same thing: the ratio of magnetic moment to angular momentum of whatever
carries the magnetism of iron. If the carriers are electrons in orbits, the ratio is e/2m and the field is
2·(m/e)·Ω, which Barnett printed as his expectation: −7.1 × 10⁻⁷ gauss per revolution per second. He measured
−3.15 × 10⁻⁷, half of it "within the experimental error". Ten years later the factor of two was understood as
electron spin.

**Data.** One number, eq. (13) of S. J. Barnett, Phys. Rev. 6, 239 (1915), typed from the scan
(`data/tabletop-originals/barnett1915.yaml`, with pages). The Einstein–de Haas paper itself is not in the uploads.

**Error model (stated before any theory was run).** Barnett prints no error for the result. He prints a 12 %
average departure of a single set from his fitted line; 12 % of the result is used as one standard deviation.
Verdict by chi-squared band.

**Who answers (run of 2026-12-16, no probes).** `status-quo` (spin, g = 2: −3.57 × 10⁻⁷): PASS, 1.1 σ.
`classical-orbital-magnetism` (g = 1: −7.14 × 10⁻⁷): FAIL, 10.6 σ. Both outcomes were known when the eval was
added.

**Weaknesses.** One number from one early apparatus. Barnett's own later work and others' moved the value
closer to the spin-only figure; those numbers are not on this machine. The calibration assumes that rotation
acts as a field does. The spin-only answer neglects the small orbital part of the moment of iron, which the
status quo's row states as its uncertainty.
