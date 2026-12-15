# CODATA 2022 recommended values of the fundamental physical constants

| file | content | source |
|---|---|---|
| `codata_allascii.txt` | complete ASCII listing of the 2022 CODATA adjustment: value, standard uncertainty, unit for 355 quantities | https://physics.nist.gov/cuu/Constants/Table/allascii.txt ; P. J. Mohr, D. B. Newell, B. N. Taylor and E. Tiesinga, "CODATA recommended values of the fundamental physical constants: 2022", Rev. Mod. Phys. 97, 025002 (2025) |

Supplied by the repository owner on 2026-12-15 (Uploads/05_particle-physics-datasets/data/constants/); unmodified.
sha256 `77fb90e66c40db3e6eb16630bc9c88e4c7c8beddbe5e71be406f2f26e3f67e67`.

What the file is: the output of one least-squares adjustment of all precise measurements that bear on the constants,
using the Standard Model (chiefly bound-state and free-electron QED) to relate them. A recommended value is therefore
not a single measurement. For the quantities used by `evals/atomic/`:

- fine-structure constant: fixed mainly by atom-recoil measurements (h/m of Rb and Cs, with the Rydberg constant and
  mass ratios) and by the electron magnetic-moment anomaly through the QED series; the two routes are combined;
- electron magnetic-moment anomaly: the Penning-trap measurement adjusted together with the above;
- proton-electron mass ratio: Penning-trap mass ratios and HD+ spectroscopy;
- proton and alpha-particle rms charge radii: dominated by the Lamb shift of muonic hydrogen and muonic helium, read
  through bound-state QED;
- masses in u: Penning-trap cyclotron-frequency ratios.

Truncated values in the file ("..." after the digits) are exact constants printed to finite length; the evals do not
use them.
