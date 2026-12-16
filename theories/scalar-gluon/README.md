# scalar-gluon

Quarks of three colours bound by a colour-octet quantum of spin 0 (Yukawa vertex ψ̄ Tᵃ ψ φᵃ)
instead of the spin-1 gluon of QCD. This is the alternative that the three-jet events of PETRA
(1979–80) and of LEP (L3 and OPAL, 1991) were used to exclude.

**What it answers.** `jets.three_jet_energy_sharing`: the lowest-order density of
e⁺e⁻ → q q̄ φ, multiplied out numerically from the Feynman rules. The Dirac algebra and the
integral are the status quo's code (borrowed, declared); the spin-0 vertex and the mixture of
vector and axial quark currents at the given energy are this theory's. A spin-0 emission flips
the quark's helicity, so, unlike in QCD, the axial current of the Z gives a different density
from the vector current: x₃²/((1−x₁)(1−x₂)) for the vector current and the same minus 2(1+x₃)
for the axial one (`derivations/check_closed_form.py` verifies both against the numerical
traces to 10⁻¹³).

**Why it is here.** It is the wrong answer that calibrates
[particle/three-jet-angular](../../evals/particle/three-jet-angular/): it fails there at 12σ
(low by 0.18 in the bin where the fastest jet is nearly at the beam energy).

**What it does not answer.** Everything else. With a spin-0 gluon there is no asymptotic freedom
in the usual sense and no known account of confinement; the theory was never developed beyond
the tree-level jet distributions it was invented to be compared with, and this row does not
develop it.

**Parameters.** None fitted. One postulated number, the relative allowance for the uncomputed
next order, copied from what the status quo states for itself so that both are treated alike.
