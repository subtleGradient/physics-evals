# Sources

## Data files

| file | content | source |
|---|---|---|
| `data/ionization.csv` | ground-level ionization energies (eV) of the 21 spectra H I ... C VI | NIST ASD 5.12 export `~/Uploads/28_nist-asd-atomic-levels-ionization/ionization/H-C_ionization_energies_eV.csv`, all rows |
| `data/nuclei.csv` | bare nuclear mass (kg) and rms charge radius (m) of 1H, 4He, 7Li, 9Be, 11B, 12C | as in `../hydrogenlike-ions-ground-state/SOURCES.md` |

Written by `evals/atomic/_tools/extract.py`; values and uncertainties copied verbatim from the ASD columns
"Ionization Energy (eV)" and "Uncertainty (eV)"; `N_electrons` = Z - ion charge; `asd_flag` encodes
ASD's brackets; `asd_reference` is ASD's reference code.

## What is measured

- The ten species with three or more electrons (Li I; Be I, II; B I, II, III; C I, II, III, IV) and He I
  carry no brackets in ASD: they are experimental (series limits and measured intervals).
- The six one-electron ions and Li II, Be III, B IV, C V are marked calculated by ASD (see the SOURCES.md of
  `hydrogenlike-ions-ground-state` and `helium-like-ground-state`).

At the 5 % floor of this eval the distinction does not matter: the calculated values are certain to
many orders of magnitude better than that.  They are included so that the eval spans the whole block
(all Z, all charge states) for theories that cover it.

## Judgment calls

- **Floor 5 %** for every point; reason in `eval.yaml`.  It is the first rung for many-electron atoms: it
  asks for shell structure and screening, and forgives the correlation energy.  The reference
  calculation (Hartree-Fock for three or more electrons) passes with its worst point, Be I, at 2.7 sigma
  (-13.7 %); the pulls show plainly where mean-field theory is weakest.
- **Isotopes.** Masses of the most abundant isotopes are supplied; ASD's many-electron values refer to
  the natural mixture or the dominant isotope, a difference of order 1e-6, irrelevant here.
- **Partial answers.** `partial: true`: a theory may answer NaN for species it does not cover (for
  example everything beyond two electrons); its skill is scaled by the fraction covered.  Theories that
  provide only the one- and two-electron level capabilities are routed through the adapters in
  `pe/adapters/atomic.py`.
- Unit conversion: 1 eV = 1.602176634e-19 J (exact).
