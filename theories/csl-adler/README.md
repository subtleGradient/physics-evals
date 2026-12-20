# csl-adler

**What this row is: white-noise CSL at Adler's collapse rate.** It fails the one eval it answers for itself. Read
that with three things in mind. The review this row is taken from names the escape: a noise with a frequency
cut-off below about 10¹⁸ s⁻¹ removes the emission, and it was Adler and Ramazanoglu who showed that the emission
depends on the noise spectrum (arXiv:1204.4325, p.112 and Table I caption, p.131); the white-noise version is not
what its author proposed as final. The emission formula is used with a factor 1/r_C² that the review's printed
Eq. 225 lacks and that was put in here from dimensions. And applying it to nuclei at MeV photon energies is this
repository's doing, not the authors' (the cell is flagged `implied`).

Continuous spontaneous localization (CSL) with white noise and the collapse rate proposed by Adler in 2007. Source on this machine:
the review by Bassi, Lochan, Satin, Singh and Ulbricht, arXiv:1204.4325
(`~/Uploads/01b_arxiv-outsider-toes/diosi-penrose-collapse/rev__1204.4325.pdf`; page numbers are of that PDF). The
original papers (Ghirardi, Pearle and Rimini 1990; Fu 1997; Adler 2007) are not on this machine. Built by the
helper pk-limits in session 3, to give the eval `quantum/collapse-radiation-gran-sasso` more than one collapse
model to rank. The row `csl` is the same code with a different collapse rate.

## What is claimed

- A noise field coupled to the mass density makes wave functions collapse, at a rate λ per nucleon over a
  correlation length r_C; for n nucleons within r_C the rate grows as n² (pp.46-48).
- Parameters of this row: λ = 2.2 × 10⁻⁸ s⁻¹ (Eq. 89, p.53; the stated range is two decades either way), r_C = 10⁻⁷ m (Eq. 19, p.31). Both are postulated
  by the model's authors; neither is fitted here.
- The noise shakes charged particles, which radiate: dΓ/dk = e²λħ/(2π²ε₀m₀²c³ r_C² k) for a free charge
  (Eq. 225, p.112).

## What the row does

- **Own cell**, `quantum/collapse-radiation-gran-sasso`: counts = [e²λħ/(2π²ε₀m₀²c³r_C²)] × the eval's sensitivity
  = **9.2 × 10⁶ counts**, against 70 ± 33 beyond the simulated background. **FAIL** (run of 2026-12-16, no probes).
- The five Bell, GHZ and delayed-choice cells are quantum theory's, borrowed from `quantum-theory` (the row it extends) and drawn as
  borrowed: in those experiments the branches do not differ in where mass is, so the noise does nothing.
- Everything else is out of scope.

## What is borrowed, corrected or ours

- The emission formula is adopted from the review (status `postulated`), not derived here.
- The review prints Eq. 225 without r_C². As printed it is not a rate per unit momentum; one factor of
  1/length² is missing and r_C is the model's only length. The factor is put in: our correction. From memory the
  original papers have 4π² where the review prints 2π²; the printed coefficient is used. A factor of two changes
  no verdict here.
- Applying the free-charge formula to a nucleus as one charge Ze at MeV photon energies, and leaving out the
  electrons, is ours (those are the assumptions inside the eval's input). The cell is declared `stated: false`
  and flagged `implied`.

## What is honest to claim, and what is not

- The fail is of the white-noise model with Adler's rate. The review says the same of earlier X-ray data (Table I
  caption, p.131) and adds that a noise with a frequency cut-off below about 10¹⁸ s⁻¹ would remove the emission
  (p.112). A coloured-noise version predicts nothing here and is not tested by this eval; it is not a row.
- The low end of Adler's stated range, 2.2 × 10⁻¹⁰ s⁻¹, gives 9 × 10⁴ counts: the same verdict.
- The proposal's motivation (collapse during latent-image formation) is not tested on this board.
