# Atomic spectra: a ladder

Eight evals, three capabilities (`spec/capabilities.d/atomic.yaml`).  Every eval states a relative
**floor** in its `eval.yaml` (sigma = max(measured uncertainty, floor x value)) and says there what the
floor separates.  The measurements are usually far better than the floor; the floor is what makes each
eval a rung that a definite piece of physics passes and the piece below it fails.

| eval | points | floor | first passed by | fails |
|---|---|---|---|---|
| hydrogen-gross-structure | 27 | 1e-4 | Rydberg formula with reduced mass (`bohr`) | infinite nuclear mass (5.4e-4) |
| hydrogen-fine-structure | 9 | 1e-2 | Dirac equation (`dirac`) | no spin-orbit structure |
| hydrogen-lamb-shift | 7 | 1e-2 | lowest-order QED radiative shift (`standard`) | any level formula in n and j only |
| hydrogen-levels-ppb | 27 | 1e-9 | QED through alpha (Z alpha)^5 and leading logs (`standard`) | Dirac + recoil (3e-6), leading Lamb shift (2e-8) |
| hydrogenlike-ions-ground-state | 6 | 1e-4 | Dirac equation (`dirac`) | Rydberg formula (4.3e-4 at C VI) |
| helium-like-ground-state | 5 | 1e-6 (He), 1e-4 (ions) | Hylleraas + Breit-Pauli + leading QED (`standard`) | nonrelativistic two-electron theory (1e-5 at He) |
| helium-like-n2-levels | 24 | 1e-3 | nonrelativistic two-electron variational theory (`standard`) | screened one-electron pictures (1 to 30 %) |
| ionization-energies-h-to-c | 21 | 5e-2 | Hartree-Fock (`standard`) | no shell structure |

Data: NIST Atomic Spectra Database 5.12 exports in `~/Uploads/28_nist-asd-atomic-levels-ionization`,
nuclear masses and radii from CODATA 2022 and the IAEA ground-state table.  `_tools/extract.py` rewrites
every `data/` directory from those files.  Each eval's `SOURCES.md` says which numbers are measurements
and which are calculations adopted by ASD (the one-electron ions and the ground levels of Li II ... C V
are calculations; those evals are marked `status: provisional`).

Rungs that would come next, and what they need:

- hydrogen to 1e-11: the remainder of the one-loop self energy (A60 ...), B50 and higher two-loop terms,
  and a Rydberg constant among the harness constants (alpha and m_e as quoted give it only to 2e-11);
- deuterium and the isotope shift, helium fine structure (1s2p 3P), hyperfine structure: no data in
  Uploads yet (hydrogen-like hyperfine splittings would need a capability with nuclear moments);
- helium ground level to 1e-8, n = 2 levels to 1e-5: complete alpha^3 and alpha^4 corrections and
  Breit-Pauli operators for excited states;
- many-electron ionization energies to 1e-3: electron correlation for three to six electrons.
