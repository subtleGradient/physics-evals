# quantum/zeeman-lande-g

**What is asked.** A level with quantum numbers L, S, J splits in a weak magnetic field into sublevels g μ_B B apart. What is g?

**Data.** The NIST Atomic Spectra Database list of levels of neutral mercury in the owner's upload, which has a column of measured Landé g-factors. Twenty levels have one; the seventeen whose term is a Russell–Saunders label (³P, ¹P, ³S, ¹D, ³D) are the cases. The CSV is read directly from the upload; nothing is retyped.

**Error model.** The file prints no uncertainty. The eval takes one unit in the last printed decimal, between 1e-3 and 1e-6. This is ours, and it was chosen by someone who had already compared Landé's formula with the values, so the eval is **not counted**.

**What the status quo scores, and why.** Landé's formula with the spin g-factor 2(1 + α/2π) agrees to 2e-4 to 5e-4 where the level has no partner of the same J in its configuration (1.50116 against 1.50100 for 6s6p ³P₂; 0.49884 against 0.49864 for 6s6d ³D₁; 2.00232 against 2.00285 for 6s7s ³S₁). It is off by 0.015 for 6s6p ³P₁ and by 0.06 for 6s6d ¹D₂ and ³D₂, because spin–orbit coupling mixes singlet and triplet in a heavy atom and the formula is told one L and one S. With errors this small the verdict is FAIL (closeness 51 per cent, against 12 per cent for g = 1). That failure is of the approximation the status-quo module makes (one term per level), not of quantum mechanics, and the module does not claim an uncertainty to cover it.

**Who is favoured by its existing.** Quantum mechanics with spin: a classical orbiting charge gives g = 1 for every level (the normal Zeeman triplet), and the measured values run from 0.50 to 2.01. The row `classical-particle` answers 1 and is far from all but the singlets.

**Weaknesses.** One atom. Labels that are approximations. No published errors in the file. A fairer question would ask for the sum of g over the levels of one J in a configuration, which does not depend on the mixing; the measured sums agree with Landé's to 6e-5 for the J = 2 levels of 6s6d (2.16711 against 2.16705) and to 5e-4 for the J = 1 levels of 6s6p (2.50062 against 2.50116).
