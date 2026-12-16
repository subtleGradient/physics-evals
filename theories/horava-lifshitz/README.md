# horava-lifshitz

**What it is.** Hořava's proposal (2009, arXiv:0901.3775) for a quantum theory of gravity: give up
Lorentz invariance at short distances, let time scale as the cube of length there, and gravity becomes
power-counting renormalizable in 3+1 dimensions. Spacetime carries a preferred slicing into space and
time. At low energies the theory is general relativity plus a scalar that labels the slices, with three
dimensionless couplings (α, β, γ in the notation of arXiv:1711.08845; λ, ξ, η in Hořava's).

**What it predicts that an eval here can score.** Very little, and that is the finding. The couplings
are free; the theory hopes that they flow to the values of general relativity at long distance and does
not show it. Every low-energy observable is a function of them:

- tensor wave speed c_T² = 1/(1 − β) (arXiv:1711.08845 Eq. 4);
- preferred-frame parameters of size 4(α − 2β)/(1 − β) for α₁ and proportional to (α − 2β) for α₂, both
  zero on the plane α = 2β (its Eq. 12);
- a scalar wave whose speed is "almost unconstrained" (PDF p.1).

The row is declared at β = 0.01 with α = 2β, a point on the plane that was the standard choice before
2017, with β equal to the c₁ + c₃ of `einstein-aether-2008` (the map is Eq. A3). At that point
`gw.speed` gives c/v − 1 = −0.005 and fails dynamics/gw170817-speed, exactly as
`einstein-aether-2008` does; the cell is marked `same_physics_as` that row. After GW170817 the allowed
region is |β| ≲ 10⁻¹⁵ (Eq. 14), where the theory's answers to every eval here are those of general
relativity to within the errors.

**What is not scored.** The statements that are the theory's own are about the ultraviolet: dispersion
relations dominated by k⁶ above a scale M* and power-counting renormalizability.
The gravitational-wave bound on M* is "of the order of eV" (arXiv:1711.08845, PDF p.3) and no eval here
reaches further. The critique in the folder (Charmousis et al., arXiv:0905.2579) is that the original
version becomes strongly coupled at low energy and does not recover general relativity; the extension
of Blas, Pujolàs and Sibiryakov (arXiv:0909.3525) is the answer to it and is the version this row's
infrared limit describes.

**How the general-relativity cells are treated.** Out of scope (treatment 3 of 3: borrow / own
calculation / out of scope). The sources do not say that general relativity holds in any regime; they
say its recovery depends on the couplings. Borrowing the vacuum tests would assert what the theory has
not shown.

**Stances and invokes.** A preferred time, and Lorentz invariance as a low-energy accident; quantum
gravity addressed; signals faster than light allowed (no limiting speed at high energy).
