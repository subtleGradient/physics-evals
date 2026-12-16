# aest-skordis-zlosnik

**What it is.** The relativistic theory of MOND by Skordis and Złośnik (2020, arXiv:2007.00082), often
called AeST (aether-scalar-tensor). Its authors list five requirements and build the action to meet
them (PDF p.1): (i) general relativity where the potential gradient is far above a₀, (ii) the MOND law
where it is below, (iii) the measured cosmology, (iv) lensing of isolated objects without dark-matter
halos, (v) tensor gravitational waves at the speed of light.

**What this row adds to the board.** It descends from `teves` and differs from it in the two cells
that killed TeVeS:

| observable | teves | this row | why |
|---|---|---|---|
| `gw.speed` (dynamics/gw170817-speed) | fails | zero | "the tensor mode speed equals the speed of light in all situations" (PDF p.2) |
| `gw.potential_delay` (dynamics/gw170817-shapiro-delay) | fails | zero | one metric for matter, light and waves; Ψ = Φ (PDF p.3) |

Both are true by the construction of the action, after the measurement: they are `derived` from the
action, and they are not predictions that could have failed.

**What is borrowed.** Galaxies: the MOND law with the interpolating function of `theories/mond` (the
paper leaves its function J free), at the paper's a₀ = 1.2 × 10⁻¹⁰ m/s². Those cells are flagged as
borrowed and `postulated`. Wide binaries: the external-field limit of an aquadratic field equation,
from the module added to `theories/mond` in this session; it agrees with Chae's analysis and fails
Banik's, like MOND.

**What is not computed, and it is the paper's main result.** The fit to the microwave background and the
matter power spectrum (its Fig. 1-2), where the scalar field's oscillation plays the part of cold dark
matter. Reproducing it needs the theory's linear perturbation equations in a Boltzmann code; the
cosmology pack is out of scope for this row, and the row's `invokes` says what stands in for dark
matter there.

**How the general-relativity cells are treated.** Borrowed, declared (treatment 1 of 3: borrow / own
calculation / out of scope): requirement (i). The six observables of the gravity pack come unchanged
from `theories/status-quo`. The paper notes that corrections from the scalar at Mercury's orbit must be
suppressed below 10⁻⁴ by screening or tracking (PDF p.2); that is a condition on the free function and
the row does not test it.

**Stances and invokes.** A preferred direction of time (the vector), a scalar with a free function, a
cosmological constant. The shares entered for the scalar's dust-like phase and for Λ are those of the cold dark
matter and the Λ of `theories/status-quo`, which they replace in the fit; the paper prints none.
