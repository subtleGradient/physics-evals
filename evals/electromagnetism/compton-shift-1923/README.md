# electromagnetism/compton-shift-1923

**Asked.** Radiation of a given wavelength is scattered by a light element through a given angle. What is
its wavelength afterwards?

**Why.** In classical electrodynamics a free electron driven by a wave re-radiates at the wave's own
frequency (J. J. Thomson's scattering): no change of wavelength at any angle. Compton found the scattered
X-rays longer by about 0.02 Å at 90°, whatever the primary wavelength, and explained it as a collision of one
quantum with one electron.

**Data.** A. H. Compton, Phys. Rev. 21, 483 (1923), typed from the scan
(`data/tabletop-originals/compton1923.yaml`): the molybdenum K-alpha line before and after scattering by
graphite at 90° (0.708 and 0.730 Å), and Table I, the wavelengths of RaC gamma rays scattered at 45°, 90° and
135° as inferred from their absorption in lead.

**Error model (stated before any theory was run; the paper prints none).** X-ray line: 0.002 Å. Gamma rays: 10 %
each plus 0.0025 Å in common for the primary wavelength, from the spread of the three determinations of the
primary wavelength that the paper quotes. Verdict by chi-squared band.

**Who answers (run of 2026-12-16, no probes).** `status-quo` (λ + (h/mc)(1 − cos θ)): PASS, χ²/dof 0.60.
`classical-wave-light` (no shift): FAIL, χ²/dof 64. Both outcomes were known when the eval was added.

**Weaknesses.** Four numbers; invented errors. The first measured shift was 10 % below h/mc, and the verdict
on the X-ray point depends on the error we chose: with 0.001 Å the status quo would be at 2.4 σ. The
gamma-ray wavelengths are a chain of inferences. Compton's later spectra (Phys. Rev. 22, 409), which resolved the
shifted and unshifted lines at several angles, are not on this machine.
