# lib-sympy-physics: the hydrogen atom as SymPy ships it

**What the code is.** sympy.physics of SymPy 1.14.0, the physics modules of the Python computer-algebra
system. Its hydrogen module gives wavefunctions and energies of one-electron atoms; E_nl_dirac is the
closed formula of the Dirac equation for a point nucleus of infinite mass, in Hartree atomic units, with
the library's built-in inverse fine-structure constant 137.035999037 (a literal in the library's source).
Like scipy.constants, sympy.physics is hidden from ordinary theories by the sandbox; this row is let
through by libraries: [sympy.physics].

**Who uses it.** Teaching, symbolic derivations, checks of hand calculations. It is not a precision
atomic-structure code and does not claim to be.

**What it is asked.** The level intervals of hydrogen and the ionization energies of one-electron ions
(modules/hydrogen.py). The adapter converts Hartree to cm^-1 or eV with the Rydberg constant (consumed,
declared) and adds nothing: no reduced mass, no nuclear size, no Lamb shift.

**Last run (no probes, 2026-12-15).** All four one-electron evals FAIL, as they must at the precision of
the data: atomic/hydrogen-levels (closeness 31%; the missing reduced-mass factor is 5 parts in 10^4, the
data are good to 1 part in 10^12 or better), atomic/hydrogenlike-ionization (41%),
atomic/hydrogen-fine-structure (76%: the Dirac splittings are right to the radiative corrections) and
atomic/hydrogen-lamb-shift (the Dirac equation has no Lamb shift: closeness below zero). It abstains on
every two-electron eval.

**What the row shows.** Where the textbook formula, as shipped, stops: at the fourth digit, for want of
the reduced mass. theories/dirac and theories/status-quo put the missing pieces in and are scored on them;
this row does not, because the library does not.

**What it costs.** The 221 Python files of sympy.physics: 2.7 million bits of description length.

**Who is favoured.** Nobody: the same physics as theories/dirac without the nuclear mass.
