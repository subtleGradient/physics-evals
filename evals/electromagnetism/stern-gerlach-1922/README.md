# electromagnetism/stern-gerlach-1922

**Asked.** A beam of silver atoms passes through a strongly inhomogeneous magnetic field. Into how many beams
does it split, and what is the atom's magnetic moment along the field?

**Why.** A classical magnet can point anywhere, so a beam of classical magnetic atoms is only broadened. The
quantum theory of 1916 to 1922 said the orientation is quantized; its authors disagreed on whether silver
should give two beams or three. Gerlach and Stern found two, with no undeflected atoms, and a moment of one
Bohr magneton within 10 %. The explanation accepted at the time (an orbital moment with one orientation
forbidden) was later replaced by electron spin, which gives the same two numbers.

**Data.** W. Gerlach and O. Stern, Z. Phys. 9, 349 and 353 (1922), typed from the scan
(`data/tabletop-originals/gerlach_stern1922.yaml`): the statement of the splitting (p.351) and the table of
two exposures with observed and calculated deflections (p.354: 0.103 against 0.111 mm, 0.15 against 0.146 mm).

**Error model (stated before any theory was run).** Moment: the authors' 10 % "error limit", common to both
exposures, plus the reading error of each deflection. Count: 2 with a conventional sigma of 0.25.

**Who answers (run of 2026-12-16, no probes).** `status-quo` (²S½: two beams, one magneton): PASS, χ²/dof 1.05.
`classical-orbital-magnetism` (a broadened single band, answered as one beam; it declines the moment): FAIL on
the count. `sommerfeld-space-quantization` (three beams, one magneton; our reading, flagged `implied`): FAIL,
χ²/dof 6.4, all of it from the count. All three outcomes were known when the eval was added.

**Weaknesses.** Three numbers. The count is a categorical result scored by convention. The moment depends on a
speed factor the authors chose between two theoretical values. The eval cannot tell Bohr's 1922 explanation
from spin: both give two beams and one magneton; what separates them (the anomalous Zeeman effect, the
gyromagnetic factor of two in `gyromagnetic-barnett-1915`) is elsewhere.
