# electromagnetism/faraday-rotation

**What is asked.** Faraday's effect: a magnetic field along a beam of light in glass turns its plane of
polarization. The eval gives the wavelengths and the measured dispersion of the glass (its Sellmeier
formula) and asks for the rotation per tesla and metre at each wavelength, for a lead flint glass (SF57,
four wavelengths from 632 nm to 1547 nm) and for fused silica (seven wavelengths from 405 nm to 796 nm).

**Why the dispersion is an input.** The classical theory of the effect (H. Becquerel 1897, from Lorentz's
electron theory) says that the field splits every resonance of the bound electrons by the Larmor
frequency, so that left- and right-circular light see the dispersion curve shifted opposite ways:
V = (e/2mc)·λ·|dn/dλ|. It relates two measured properties of one glass through e/m, as the
Clausius-Clapeyron relation does for a fluid. The eval supplies one and asks for the other.

**The data.** `data/classic-experiments/verdet_constants.yaml` (typed from two arXiv papers) and two
files of the refractiveindex.info database copied unchanged. The olive oil of the second paper, its
better-measured sample, cannot be used: no dispersion formula for it is in the owner's files.

**What is scored by whom** (the classical numbers are from a check made while the eval was written, before
any theory was run through the harness).

| theory | answer | expected |
|---|---|---|
| lorentz-electron-theory | Becquerel's formula with the ultraviolet (electronic) resonances | fails: 24 % too high for SF57 at 632 nm, 57 % at 1547 nm; 30 % to 38 % too high for silica |
| status-quo, classical-electrodynamics | decline | out of scope |

The ratio measured/classical is 0.80, 0.72, 0.62, 0.64 for SF57 and 0.72 to 0.83 for silica (2.2 at the
doubted point). It is the "magneto-optic anomaly": in a real atom the levels do not split as a classical
oscillator's do.

**Who is favoured by this eval existing.** Nobody on the board. It fails the classical electron theory and
it shows a gap in the status quo as built here, which declines. A row that computed the anomaly of a glass
from its electronic structure would pass where both do not. The eval is counted: the targets are
measurements with published errors and the error model is the papers'.

**Known weaknesses.**
- Two glasses, eleven numbers, one of them doubted by its authors.
- The dispersion formulas were fitted to other specimens of the same nominal glass.
- Which resonances are electronic is left to the theory; the formula's infrared term is a fit to the
  far tail of the lattice absorption and a theory that treats it as electronic will be far off at 1.5 µm.
