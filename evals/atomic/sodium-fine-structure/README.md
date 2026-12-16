# atomic/sodium-fine-structure

**What is asked.** For thirteen shells of the valence electron of sodium (3p to 8p, 10p, 11p; 3d to 6d, 10d): the energy of the level J = l + 1/2 minus that of J = l − 1/2. The first case is the splitting of the sodium D lines, 2.132 meV.

**Data.** Differences of unbracketed levels in the NIST Atomic Spectra Database list of Na I (owner's upload folder 08), read by `build.py` with the reader of [sodium-valence-levels](../sodium-valence-levels/README.md). Nothing is retyped. Doublets printed as one value (7d, 8d, 9d, all f) are left out.

**Not counted.** It is a view of levels that sodium-valence-levels counts.

**Error model (fixed in the commit that added the eval, before any row was run).** Quadrature sum of the two printed uncertainties, no correlation: 8e-9 eV for 3p, 3.5e-6 eV for 4p to 8p, 3.5e-7 eV for 10p, 11p and the d doublets. The true errors of the differences are probably smaller.

**Who is favoured by its existing.** Quantum mechanics with electron spin. A row without spin has one level per (n, l) and answers zero. Among rows with spin, the d doublets are inverted (the level of larger J lies lower, by 6.2e-6 eV at 3d), which one electron in a central field cannot give; the expectation written before any run is in `status_quo_note` of eval.yaml.

**What the status quo scores, and why.** To be filled in after the first run.

**Weaknesses.** Thirteen numbers from one compilation; errors that ignore the correlation within a doublet; five of the thirteen are a known failure of every central-field calculation, so the eval cannot be passed by any row that is here or is likely to be written in an evening.
