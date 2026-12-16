# radiation/k-alpha-x-ray-lines

**Asked.** Given only the atomic number Z: the energy of the K-alpha-1 X-ray line (K-L3) and the
splitting of the K-alpha doublet (K-L3 minus K-L2). One case per element, 89 elements from
magnesium (Z = 12) to fermium (Z = 100).

**Why it is in this pack.** These are the fluorescence lines that sit at the low end of every
gamma-ray spectrum (lead at 72.8 and 75.0 keV in the lead-cave spectra used by the other evals), and
they are the oldest precise test of how inner electrons are bound: Moseley used them in 1913 to put
the elements in order.

**Data.** The column "Experimental Energy, Direct" of the NIST X-ray Transition Energies database
(Deslattes et al. 2003), parsed by script from the saved pages into
`data/nist-xray-transitions/transitions.csv`. These are measurements: wavelengths by crystal
diffraction, with printed uncertainties between 3 parts in 10⁷ (copper) and 1 part in 10⁴ (fermium).
Nothing is typed.

**Error model.** The printed uncertainties, as they are. Default verdict (3σ / 5σ on χ², in log10
because the priors are logarithmic). 30 % of the elements are held out.

**What is theory-laden.** The conversion from wavelength to energy; solid targets instead of free
atoms; which isotope; the naming of the two lines. See `eval.yaml`.

**What it can tell apart.**

- Moseley's law of 1913, (3/4)·Ry·(Z − 1)², one line and no doublet, is right to 1 or 2 % up to
  molybdenum and 11 % low at lead.
- Sommerfeld's relativistic formula of 1916 with the same screening is within 2 % to fermium, and his
  doublet formula with screening 3.5 is within 1 % from Z = 40 up: the first quantitative success of
  relativity inside the atom.
- Neither passes. The measurements are three to five orders of magnitude more precise than any
  formula with a screening constant.

**The status quo here.** The calculation that does match exists: the same database prints a
theoretical column (relativistic self-consistent field with Breit and QED corrections). Against the
direct measurements of K-L3 it has χ² = 105 for 95 lines when both uncertainties are used; the one
line beyond 3σ is hafnium. That calculation is not in this repository. The `status-quo` row is
therefore out of scope on this eval, and says so. This is a gap in the implementation, not in the
theory; a row that carried the printed column as a table would be a lookup.

**Who answers (first run, 2026-12-16, no probes; both failures were expected by the builder).**
`moseley-1913`: FAIL, closeness 12 %. `sommerfeld-1916`: FAIL, closeness 57 %. `status-quo`: out of
scope (see above). The ranking is by closeness only; the χ² values (10¹⁰ and 10⁷ per degree of
freedom) say that a percent is not a part per million and nothing more.

**Weaknesses.** No row on the board can pass. The closeness scale is logarithmic and generous: a
formula that is 1 % off keeps most of the bits. The doublet and the line share one measurement.
