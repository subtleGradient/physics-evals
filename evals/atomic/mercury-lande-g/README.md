# atomic/mercury-lande-g

**What is asked.** In a weak magnetic field a level of an atom splits into 2J + 1 sublevels, g mu_B B apart. For
twenty levels of neutral mercury, named by their spectroscopic designations, what is g?

**Why this eval.** It is the anomalous Zeeman effect in its cleanest form. A spinless electron on an orbit has
the magnetic moment e/2m times its angular momentum, so every level has g = 1 and every line is a normal
triplet. Mercury's measured values run from 0.499 (6s6d 3D1) to 2.009 (6s9s 3S1). The eval asks for the number
that the electron's spin, its g of about 2, the addition of angular momenta and the mixing of singlet with
triplet have to produce together.

**Data.** The column `Lande` of the NIST ASD level table of Hg I (ver. 5.12; source named by the database:
Saloman 2006), [data/nist-asd-spectra](../../../data/nist-asd-spectra/PROVENANCE.md). All twenty levels that carry
a value are used: seventeen of the configurations 6s ns, 6s np, 6s nd (LS designations) and three of
5d9 6s2 6p (J1K designations). Nothing was typed.

**Inputs.** The designation (quantum numbers as numbers) and, for the 6s nl levels, the measured energies of the
four levels of the configuration. The energies are there because in mercury the spin-orbit interaction mixes
the singlet and the triplet level of equal J, and the amount of mixing can be computed from where the four
levels lie. A theory that does not need them ignores them.

**Error model, stated before any theory was run.** The table prints no uncertainty. Sigma is one unit of the last
printed digit: 1e-6 for 6s6p 3P1, 1e-5 for eight levels, 1e-4 for ten, 1e-3 for one. It is our guess. With it, no
calculation that stops short of a relativistic many-electron treatment passes the strict test, and none on the
board does; what the eval ranks is closeness, the number of printed digits reproduced.

**Who is favoured.** Any theory with electron spin and vector addition of angular momenta. The pure-coupling
values were worked out by hand for a few levels while the eval was designed, so `lande-1923` is named under
`selected_for`.

**Weaknesses.**
- The error model is invented, and the measurements behind the table are not identified in any file here.
- Designations are theory-laden labels. The three J1K levels are strongly mixed with neighbouring series; a
  pure-coupling answer for them is off by 0.05 to 0.11, and nothing among the inputs lets a theory do better.
- One atom. The other level tables of the folder (Na I, Cd I, Ne I, He I, H I, Hg II) carry no g column.
- It does not test the Zeeman patterns of lines directly (no measured splittings are on this machine); a line's
  pattern follows from the g of its two levels.

## Results

RESULTS_TABLE
