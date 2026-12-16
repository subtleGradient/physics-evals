# electromagnetism/cathode-rays-thomson-1897

**Asked.** What is the mass-to-charge ratio of the carriers of cathode rays, in air, in hydrogen and in
carbonic acid?

**Why.** In 1897 cathode rays were either waves in the ether or charged molecules of the gas. Thomson measured
m/e two ways, found it the same in every gas and about a thousand times smaller than for the hydrogen ion of
electrolysis, and concluded that the carriers are a new, light constituent of all atoms.

**Data.** J. J. Thomson, Phil. Mag. 44, 293 (1897), Wikisource transcription in the uploads: 26 rows by the
first method (heating, charge and magnetic curvature; three tubes) and 7 by the second (electric against
magnetic deflection), extracted by script (`data/tabletop-originals/extract_thomson1897.py`). Four cases, one
per apparatus; each asks for m/e in each gas the apparatus was run with (the mean of the rows for that gas).

**Error model (stated before any theory was run; the paper prints none).** Between apparatus: the standard
deviation of log₁₀ of the four apparatus means, 0.22 (a factor 1.7), common to the gases of one apparatus.
Within: the pooled scatter of single rows over the square root of their number. Verdict by chi-squared band, on
a logarithmic scale.

**Who answers (run of 2026-12-16, no probes).** `status-quo` (the electron: 5.69 × 10⁻⁸ g/emu in every gas):
PASS, χ²/dof 1.78, close to the limit of 2: the apparatus means straddle the electron's value as the error model
expects, but within the deflection tube the single hydrogen and carbonic-acid rows are 25 % above the air rows,
which a gas-independent answer cannot follow. `crookes-radiant-matter` (charged molecules of the gas: 10⁻⁴ g/emu
and more, different for each gas; our reading of that theory, flagged `implied`): FAIL, χ²/dof 442.

**Weaknesses.** The measurement is good to a factor of two, and the error model says so; the eval separates
"electron" from "molecule" by three orders of magnitude and nothing finer. The apparatus means are not really
independent (same experimenter, same coils). A wave theory of the rays is out of scope rather than failed.
