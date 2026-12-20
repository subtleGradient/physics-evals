# The author's field equation, applied to the author's tensor

This note answers one question: what dynamics do the manuscripts give the non-symmetric tensor, and what
follows from it? Every step is either a quotation with a line number or a line of algebra that
[linearised_field_equation.py](linearised_field_equation.py) checks exactly
(output: [linearised_field_equation.out](linearised_field_equation.out)). P is
`AsymmetricTensor/Asymmetric Tensor Preprint.tex` at commit 1e07bee; permalink base
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex

Nothing here is measured or fitted. Results recalled from the literature are marked "from memory".

## 1. What is printed

| | statement | where |
|---|---|---|
| (a) | The tensor: U = S + A, with S = −α_s² u u + h/α_s² (one scalar and a unit four-velocity, on the Minkowski background) and A = α(u ∧ v_⊥)/c + α t_p ω (six components, called E and B) | P L162-L167 |
| (b) | Hooke's law: T = P_c (U − η) | P L233 |
| (c) | "G^{μν}_(lin) ≡ Inc(U)^{μν} = ¼ ε^{μαγρ} ε^{νβδσ} η_{ρσ} ∂_α ∂_β (U_{γδ} − η_{γδ})" (eq. 29) and "G_{μν} = (8πG/c⁴) T_{μν}" (eq. 32), "the macroscopic, unpolarized compatibility condition of the full unified field" | P L377, L411, L414 |
| (d) | The antisymmetric part is said to drop out of (c) by averaging over randomly oriented spins ("Torsion Nullification ... Coarse-Graining") | P L380-L404 |
| (e) | An action for the symmetric part, L ∝ S□S − r_c²(□S)² − κρS, giving ∇²Φ − r_c²∇⁴Φ = 4πGρ in the static limit | P L773-L813 |
| (f) | "□U = 0 ... longitudinal volumetric strain (gravity) and transverse rotational strain (electromagnetism) are forced to propagate at the identical acoustic phase limit", with the symmetric wave called "Longitudinal Propagation" | P L825-L844 |
| (g) | For the antisymmetric part: ∂_μ A^{μi} = 0 "conservation of momentum" and "the Bianchi identity ∂_[μ A_νλ] = 0", from which the wave equation of light | P L1855-L1873 |
| (h) | The Lorentz force "F_μ ∝ A_μν v^ν", in a section whose entries "are presented not as closed derivations, but as a theoretical roadmap" | P L2291, L2215 |

So there is a field equation, (c), and it is the linearised Einstein operator; there is a second dynamics for
the symmetric part, (e)-(f), which is a scalar wave; and Maxwell's vacuum equations (g) are imposed on the
antisymmetric part separately. The three are examined in turn.

## 2. Equation (c) on a general non-symmetric tensor

Write h = U − η and go to plane waves, ∂_α → i k_α. With the identity
ε^{μαγρ} ε^{νβδσ} η_{ρσ} = −det[η^{μν} η^{μβ} η^{μδ}; η^{αν} η^{αβ} η^{αδ}; η^{γν} η^{γβ} η^{γδ}] the operator is

    Inc(h)^{μν} = −¼ [ η^{μν}(□h − ∂^γ∂^δ h_{γδ}) − ∂^μ∂^ν h + ∂^μ ∂_δ h^{νδ} + ∂^ν ∂_γ h^{γμ} − □h^{νμ} ],   h = η^{γδ} h_{γδ}.

**Symmetric part.** For h_{γδ} = h_{δγ} the bracket is twice the linearised Einstein tensor, so
Inc(S) = −½ G_lin[S] (script, A1). The printed "≡" holds up to this constant, which can be absorbed in the
coupling. This is the textbook statement that the double-dual second-derivative operator is the linearised
Einstein tensor.

**Antisymmetric part.** For h_{γδ} = A_{γδ} = −A_{δγ} the trace and the double divergence vanish and what is left is

    Inc(A)^{μν} = −¼ [ □A^{μν} + ∂^μ ∂_δ A^{νδ} + ∂^ν ∂_δ A^{δμ} ] = −¼ ∂_γ H^{γμν},   H_{γμν} = ∂_γ A_{μν} + ∂_μ A_{νγ} + ∂_ν A_{γμ}

(script, A2). H is the cyclic curl dA, the combination the author calls the Bianchi identity in (g). Hence:

> **Result 1.** For every antisymmetric field with dA = 0, Inc(A) = 0 identically (script, A3).

Consequences:

1. The author's step (d) is not needed and is not the reason: a field strength that satisfies his own
   condition (g) drops out of his field equation (c) exactly, polarised or not, averaged or not.
2. Equation (c) therefore contains no electromagnetism. It does not constrain ∂_μ A^{μν}, so it does not give
   the sourced Maxwell equations, and it does not give a force on a charge. In this model Maxwell's equations
   are statement (g) and the Lorentz force is statement (h): two further assertions, not consequences of the
   "unified field equation".
3. What (c) does propagate in the antisymmetric sector is the part with dA ≠ 0, through ∂_γ H^{γμν} = source.
   That is the equation of a Kalb-Ramond field; it has the gauge freedom A → A + dξ and one propagating
   mode of helicity zero (script, B: 3 gauge solutions off the light cone, 4 on it). It is not light.

This is the class of the non-symmetric unified field theories of Einstein and Schrödinger and of Moffat's
non-symmetric gravitation theory. From memory, not re-derived here: in the weak-field expansion of those
theories the antisymmetric part obeys exactly this kind of equation (a divergence condition and a curl-type
wave equation, weaker than Maxwell's), the Lorentz force does not come out of the field equations (Infeld
1950; Callaway 1953), and in Moffat's theory the antisymmetric mode is unstable or a ghost on a curved
background unless further terms are added (Damour, Deser and McCarthy 1993). The collaborator's tensor with
his equation (c) falls in this class at linear order, and Result 1 is the same negative result obtained
directly: the antisymmetric part of a non-symmetric metric, under the one natural second-order operator, is
not the electromagnetic field.

## 3. Equation (c) on the symmetric part as the author parametrises it

The printed S has four functions, α_s and the three components of u. With α_s² = 1 + 2Φ/c² and small
velocities, to first order in G,

    S_00 − η_00 = −2Φ/c²,   S_ij − η_ij = −(2Φ/c²) δ_ij,   S_0i = (1/α_s² − α_s²) u_0 u_i ≈ 4Φ u_i/c³ =: w_i.

Putting this into Inc(h) = 0 in vacuum (script, B):

> **Result 2.** The printed symmetric part has no plane-wave solution of (c), on or off the light cone. The
> 00 component reads ∇²Φ = 0 and the ii components read ∂_t²Φ = 0: the compression is fixed by the sources
> through a constraint, as the Coulomb potential is. With sources, the 00 and 0i components are Poisson
> equations for Φ and for w_i (Newton's potential and a gravitomagnetic potential).

**Frame dragging and α₁.** For a stationary source the 0i component of (c) with (32) is
∇²w_i = 16πG ρ v_i/c³ (from G_0i = −½∇²h_0i + ½∂_i∂_j h_0j in the gauge ∂_j w_j = 0, and T_0i = −ρ c v_i). Outside a
body of angular momentum J this gives w = 2G (x × J)/(c³r³), and a gyroscope whose axis is transported in the
connection of S turns at −(c/2)∇×w = (G/c²r³)[3(J·n)n − J]: Lense and Thirring's rate. The equation contains η
and no rest frame, so the gravitomagnetic field of a body is the same function of its velocity in every
inertial frame: the preferred-frame coefficient α₁ is zero. Both are results of Einstein's linear equation,
which is what (c) is; the numerical factors in this paragraph are the textbook ones, from memory, and the
script checks the operator only.

So the statement (f) that the symmetric wave is the longitudinal compression contradicts (c): under (c) the
compression does not travel. And the printed tensor has no transverse-traceless components at all, so under
(c) it radiates nothing. (The ij components of (c) are ten equations for four functions and are not all
satisfied for moving sources beyond the order of the two Poisson equations; the printed tensor is too
small for the printed equation.)

> **Result 3.** If the symmetric strain is allowed all ten components, (c) with (32) is linearised general
> relativity: 4 gauge solutions off the light cone, 6 on it, two propagating modes (script, B), transverse
> and traceless, at speed c, with Einstein's quadrupole formula.

Result 3 is the only way (c) yields the observed waves, and it is general relativity's result, reached by
adopting general relativity's linear operator. The consistent non-linear completion of that linear theory
coupled to its own energy is Einstein's equations (Deser 1970, from memory). This is why the fork's former
departure F2 is an import; it was a separate row, asymmetric-tensor-fork-plus-gr, deleted on 2026-12-20.

## 4. The other printed dynamics: the scalar wave of (e) and (f)

Keep the manuscripts' own statement instead: gravity radiates as the longitudinal wave. From (e), for
wavelengths far above r_c, □Φ = 4πGρ, with the Lagrangian normalised by the Newtonian limit:

    L = −(1/8πG) [ (∇Φ)² − (∂_tΦ)²/c² ] − ρΦ.

Far from a bounded source, with retarded time t − r/c and n the direction of observation,

    Φ = −(G/r) [ M + n·ṗ/c + n_i n_j Ï_ij/(2c²) + … ],   I_ij = ∫ρ x_i x_j d³x.

M and ṗ are constant for an isolated system (ρ is taken to be the conserved rest-mass density), so the first
radiating term is the quadrupole one. The energy flux of the field is (1/4πGc)(∂_tΦ)², and with
⟨n_i n_j n_k n_l⟩ = (δ_ij δ_kl + δ_ik δ_jl + δ_il δ_jk)/15 the power is

    P_scalar = (G/60c⁵) ⟨ 2 I⃛_ij I⃛_ij + (tr I⃛)² ⟩        against Einstein's   P = (G/5c⁵) ⟨ I⃛_ij I⃛_ij − ⅓ (tr I⃛)² ⟩.

> **Result 4.** For a circular orbit tr I is constant and P_scalar = P_Einstein/6. Averaged over a Kepler
> orbit the ratio is 0.1668 at e = 0.1, 0.1673 at e = 0.3 and 0.1685 at e = 0.7 (script, C; the same orbit
> average reproduces Peters' enhancement factor for Einstein's formula, which checks the averaging).

The wave is a scalar: one polarisation, a breathing of the transverse plane, no tensor part. So the model's
own dynamics gives an orbital decay six times too slow and the wrong polarisation. Both are scored.

Choices made here and not fixed by the manuscripts, all declared in the manifest:

- **The source.** It is taken to be the conserved rest-mass density. If the kinetic energy is part of the source,
  the monopole varies: with K the kinetic energy of the relative orbit, tr Ï = 4K + 2W = 2K + 2E, so
  d(δM)/dt = K̇/c² = tr I⃛/(2c²), and the power becomes (G/c⁵)⟨ I⃛_ij I⃛_ij/30 + (13/30)(tr I⃛)² ⟩. The difference
  to the rest-mass answer, (5/12)(G/c⁵)⟨(tr I⃛)²⟩, vanishes for a circular orbit and is 0.6% of the answer at the
  double pulsar's eccentricity (0.088); the module returns it as the answer's uncertainty. If the whole energy,
  kinetic plus potential, is the source, the monopole is constant and the rest-mass answer stands.
- **The normalisation.** The printed action is written with "∝"; the coefficient is fixed by the Newtonian
  limit and the coupling −ρΦ, with the sign that makes like masses attract and gives the waves positive energy.
- **The eccentric cases.** The cells use the orbit average of the scalar formula itself (the last column of
  the script's table), not one sixth times Peters' factor.
- **Which dynamics.** The cells carry the scalar wave because the manuscripts say that gravitational radiation
  is the longitudinal wave. Under (c) with the printed tensor the answer is no radiation at all (Result 2).
  Both fail; the choice was made knowing the data and is charged one bit.

## 5. The cosmological metric under the same equation

The fork keeps the author's expansion law as the static metric he prints for it,
ds² = −α_s² c²dt² + dr²/α_s² + r²dΩ² with α_s² = 1 − v0²/c² and v0 = c(1 − e^(−r/K))
(Cheat Sheet L971, L1001, L1016). Version 0.1 said it had not been shown to be a solution of any field equation
with any source. Under the author's own eq. (32) the source it needs can simply be read off (script, D):

> **Result 5.** For this metric T^r_r = T^t_t exactly: the radial pressure is minus the energy density at every
> radius. Around the observer the density is the critical density 3c²/(8πGK²), with isotropic pressure −ρc²
> (de Sitter, Λ = 3/K²), and it thins outward: ρ/ρ_crit = 1 − (4/3)(r/K) + …, 0.59 at z = 0.5, 0.41 at z = 1,
> 0.26 at z = 2.

So, taken literally, the model's cosmology is not empty of unseen ingredients: under its own field equation it
needs a vacuum-energy-like source of the full critical density, centred on the observer. Visible matter does
not enter the metric at all. The manuscripts do print a vacuum term, Λ = 2/R_h² (P L309), "the epoch-dependent
cosmological parameter"; that is two thirds of the critical density, and the metric needs three thirds at the
origin, so the two printed statements do not agree with each other through eq. (32).

The author calls the static metric an "effective static mapping" of a linearly expanding background, R_h = ct
(CLE L117-L135), not a literal static spacetime. Read that way the conclusion is the same in kind: in
Friedmann's equations a ∝ t needs ρ + 3p/c² = 0 (the "w = −1/3" the lensing paper names, CLE L118), and with
flat space the total density is again the critical one, of which visible matter is a small part. Either way
the claim "no dark energy" means "no acceleration", not "no unseen source": the manifest's claims block lists
the source under `unseen`.

**What the equation gives with visible matter alone** (class B attempt for the expansion law). Friedmann's
equations with pressureless matter of density parameter Ω and nothing else give an open universe,
H(z) = H₀(1+z)√(1 + Ωz). For small Ω that is close to the empty, coasting model: H ≈ H₀(1+z), which is the
fork's chronometer law and the author's H_BAO, and T(z) = T₀(1+z). But its distances are Milne's,
D_M = (c/2H₀)(1+z − 1/(1+z)), not the printed K ln(1+z), which belongs to the flat coasting model and needs the
source of Result 5. The row `milne` is that limit on this board (last runs on this machine): chronometers PASS,
supernova nodes FAIL at 5.7σ and TENSION at 3.8σ, DESI DR2 BAO FAIL at 22σ, against the fork's 5.3σ, 3.4σ and
11.5σ with the printed laws. So the author's field equation with what is seen does not give the author's
distance laws, and gives a worse fit than they do; the printed laws stay in the row as assertions (K5), with
the source they need declared.

## 6. The printed fourth-order equation near a compact body

The action (e) gives, in the static limit, ∇²Φ − r_c²∇⁴Φ = 4πGρ (P L812), and the text says that the fourth-order
term "governs microscopic boundaries (r → r_c) ... resolving the singularity", with "the Schwarzschild radius
(r_c = 2GM/c²)" as the length for a collapsed body (P L815). Its solution for a point source is Podolsky's
regular potential (script, E):

    Φ = −(GM/r)(1 − e^(−r/r_c)),   so with the printed r_c:   α_s² = 1 + 2Φ/c² = 1 − (r_c/r)(1 − e^(−r/r_c)).

> **Result 6.** This α_s² is positive for every r > 0 and reaches zero only at the centre (α_s² ≈ r/2r_c there):
> there is no horizon at r_c. And α_s²/r² falls monotonically, so there is no circular light orbit and no critical
> impact parameter: no shadow edge. The printed line element with α_s² = 1 − r_c/r, which the manuscripts run
> "down to α_s = 0" at r_c (P L750-L754) and call the event horizon (P L1318), has them at 1.5 r_c and
> (√27/2) r_c. At 1.5 r_c the two printed statements differ by 0.15 in α_s² (0.48 against 0.33).

Result 6 carries a linear weak-field equation (P L800-L812, derived from S_ii to first order in Φ/c²) to
Φ/c² of order one half, where its derivation does not hold; the manuscript itself applies it there (P L815).
So what Result 6 shows is that the two printed statements cannot both hold near r_c, not which one the author
would keep. The shadow diameter under the fourth-order reading is "none": there is no critical impact
parameter, and the ring the Event Horizon Telescope measures would be a FAIL for that reading. The row's cell on
`gravity/black-hole-shadows` carries the first (the areal line element with a horizon, printed in four
documents and asserted repeatedly); under the second the model would have no shadow of that size and would
fail that eval. Far from the body (r ≫ r_c) the two agree to e^(−r/r_c), which is why the solar-system tests
cannot tell them apart.

## 7. The one-body field again: the printed tensor, with the medium in motion, solves the full equation

Sections 2 and 3 used the linear equation. The author calls eq. (29) "the weak-field linearized limit of the
full non-linear Section 12 curvature" (P L375) and writes the full statement as G_μν = (8πG/c⁴)T_μν (eq. 32), so
outside a body the full equation is: the Ricci tensor of the symmetric part vanishes. The manuscripts print
two static forms, the matrix diag(−α_s², 1/α_s², 1/α_s², 1/α_s²) with α_s² = 1 − 2GM/(rc²) (P L199-L204) and
the areal line element (Cheat Sheet L761), and do not say which one solves the equation. The question can be
put to the printed covariant form of the tensor itself (P L167, with h = η + u u, P L173):

    S_μν = −α_s² u_μ u_ν + (η_μν + u_μ u_ν)/α_s² = η_μν/α_s² + (1/α_s² − α_s²) u_μ u_ν,

a scalar α_s and a unit four-velocity u of the medium on the flat background. Take both static and spherically
symmetric, u radial: u_μ = (−γ, γv, 0, 0). Three facts fix the two functions α_s(r) and v(r).

1. The t-r block of S has determinant −1 for any α_s and v, because u is a unit vector:
   det = α_s⁻⁴ · det(η₂) · (1 + (1 − α_s⁴) u·u) = −1.
2. S_θθ = r²/α_s², so the areal radius is R = r/α_s. For Schwarzschild's geometry written with any radial
   coordinate r and any choice of time t + f(r), the t-r block has determinant −(dR/dr)². With fact 1, dR/dr = 1:
   R = r + b, that is α_s = r/(r + b).
3. −S_tt must be 1 − 2m/R, m = GM/c². That gives γ² = (1/α_s² − 1 + 2m/R)/(1/α_s² − α_s²), which tends to
   (b + m)/(2b) far away. The medium is at rest at infinity only for b = m.

> **Result 7.** With α_s = r/(r + m) = (1 + GM/(rc²))⁻¹ and a radial speed of the medium given by
> γ² = 1 + r²m/(4r³ + 6r²m + 4rm² + m³) (so v² ≈ GM/(4rc²) far away, zero at infinity), the printed tensor is an
> exact solution of the vacuum equation: its Ricci tensor vanishes identically (script, F). It is Schwarzschild's
> geometry with areal radius r + GM/c². Among static, spherically symmetric tensors of the printed form with the
> medium at rest at infinity it is the only one.

What follows, and what does not. (Re-derived independently by the reviewer: review/fork_result7_check.py.)

- The solution is Schwarzschild's, as Birkhoff's theorem requires; the content of Result 7 is only that the
  author's restricted form of tensor can represent it, at the price of a flowing medium. It uses eq. (32) as the
  full Einstein equation with S as the metric. That is the author's statement, and the same equation that,
  applied to moving sources, is the import of the plus-gr row: the four printed functions can satisfy it for one
  static body and cannot for moving sources (Result 2).
- The geometry of the areal line element, on which the fork's six one-body cells rest (K2), is then not a second
  printed assertion standing beside the tensor: it is what the author's field equation gives for the author's
  tensor. That is a result inside the model. It is also Schwarzschild's solution, so the cells remain twins of
  general relativity's and add nothing to it.
- It requires the medium to flow. With u = 0 the printed form is the static matrix, and that is not a solution
  beyond first order: R_tt = −2m²/ρ⁴ for α_s² = 1 − 2m/ρ (script, F). The row asymmetric-tensor-isotropic carries
  that matrix and fails Mercury's perihelion and the black-hole shadow.
- The scalar law changes at second order: α_s² = 1 − 2m/r + 3m²/r² − …, not the printed 1 − 2GM/(rc²) exactly, and a
  static clock runs at (−S_tt)^½ = ((r − m)/(r + m))^½, which equals α_s only to first order. The printed
  statements "dτ = α_s dt" and "P_dyn = ρ_τ GM/r" hold to the order at which they have been tested.
- The speed of the flow is not the one the manuscripts name. They attach |dh|² = 2GM/r to the body through
  P_dyn = ½ρ_τ|dh|² (P L151, L647), and the budget equation α_s² = 1 − |dh|²/c² (P L155; written as α_s² = γ⁻² for
  the four-velocity u at P L426) ties the admittance to that speed. The solution has α_s² = 1 − 2m/r + … and
  γ⁻² = 1 − m/(4r) + …: the budget equation does not hold for it, already at first order. So the field equation
  and the budget equation cannot both describe the field of a body with this form of the tensor; which one
  gives way is open.
- That a static black hole can be written as a conformal factor times Gordon's optical metric of a moving
  medium, η + (1 − n⁻²) u u, is known from the analogue-gravity literature (from memory: Liberati, Tricella and
  Visser 2018 for the form without the conformal factor). Here the index is n = 1/α_s², the one the manuscripts
  give light (Cheat Sheet L1009).

## 8. Two bodies: the one-body solution does not survive a second body

Result 7 is exact for one body. The next question is whether the printed tensor can satisfy the same equation
when a second body is present. [two_bodies_post_newtonian.py](two_bodies_post_newtonian.py) answers it to order
1/c⁴, with the medium flowing at speeds of the order of the orbital ones, as in Result 7 (output:
[two_bodies_post_newtonian.out](two_bodies_post_newtonian.out)). Write e for 1/c, α_s² = 1 − 2e²U + e⁴a₄ and
u_i = e w_i. The printed tensor is then (script, A)

    S_00 = −1 + 2e²U + e⁴ g₄,              g₄ = −a₄ + 4U w²
    S_0i = e³ g_i,                          g_i = −4U w_i
    S_ij = (1 + 2e²U) δ_ij + e⁴ h_ij,       h_ij = (4U² − a₄) δ_ij + 4U w_i w_j.

**What the four functions can do.** For a metric of this form with U, g₄, g_i and h_ij arbitrary, the Ricci tensor
has (script, A)

    R_00 at e⁴ = −½∇²(g₄ + 2U²) + 4U∇²U + ∂_t ∂_i g_i − 3∂_t²U,        R_0i at e³ = −½∇²g_i + ½∂_i ∂_j g_j − 2∂_t ∂_i U,

and neither contains h_ij. These are four equations for g₄ and g_i, which the printed tensor leaves free (a₄ and
w_i); they are the equations of the first post-Newtonian approximation of general relativity, and the factor
1 + 2e²U in S_ij, which general relativity obtains from the ij equations at order e², is built into the printed
form (1/α_s² in space against α_s² in time). Outside static sources the first one reads ∇²(g₄ + 2U²) = 0, so
g₄ = −2U²: Einstein's second-order potential, whatever the flow.

**What they cannot do.** The spatial equations at order e⁴ contain h_ij, of which the printed form supplies one
function of position and the products w_i w_j. Take one body of mass m at rest and the field of distant matter,
U = m/r + t r^l P_l(cos θ), to first order in t. The unknowns are the perturbations of the radial flow, a(r) P_l, of
the tangential flow, b(r) ∂_θ P_l, and of a₄, A(r) P_l. Then (script, C):

- the 0i equations give a in terms of b; the 00 equation is ∇²(g₄ + 2U²) = 0 for any a and b and fixes A;
- what remains is four spatial equations for the one function b(r), two of them independent.
- For l = 2, the tidal field, the trace-free angular equation gives b = β r^(3/2), and the rθ equation then requires
  3m r⁵ − 6β m^(3/2) r³ + 8mq = 0 for all r (q is a quadrupole moment of the body, allowed for generality). It
  cannot hold.
- Control (script, D): with all six components of h_ij free, the same l = 2 configuration has a solution (a
  two-parameter family, the two parameters being the choice of spatial coordinates). So the obstruction is the
  printed tensor's. For l = 1, a body held at rest in a uniform field, there is no solution with six components
  either, as there should not be: such a body is not in equilibrium. The script shows both.
- The one-body flow is not unique: w₀² = m/(4r) + k solves the one-body equations for every constant k ≥ 0 (k is the
  square of a radial speed of the medium far from the body). The obstruction is there for every k (script, E).

> **Result 8.** With a second body present, the printed tensor cannot satisfy the full field equation at order
> 1/c⁴: to first order in the tidal field of a distant mass, the spatial equations leave two conditions on one
> function and they contradict each other. The equations it can satisfy are those of the first post-Newtonian
> order, and there they give Einstein's potentials: g₄ = −2U², and the 0i equation of section 3.

What this does and does not license.

- It sharpens the remark under Result 2. The printed tensor is too small for the printed equation not only for
  radiation but already for two bodies at rest, at the order 1/c⁴ of the spatial part. Result 7 is special to one
  body. Since the one failing condition in this configuration is a trace-free spatial one, and the axisymmetric
  problem has one of the two transverse-traceless polarizations, the count fits the two missing components of
  section 3; that identification is a count, not something the script proves.
- **If** the model's law is read as "equation (32), order by order, wherever the four functions can satisfy it",
  then its motion of bodies at first post-Newtonian order is Einstein's (the equations of motion at that order use
  S_00 to e⁴, S_0i to e³ and S_ij to e²; textbook, from memory), and the flow is not an independent velocity of
  the medium: w_i = −g_i/(4U) is fixed by the sources, up to a gradient that a choice of the time coordinate absorbs. On that reading the periastron advance of a binary and the
  absence of a Nordtvedt effect and of preferred-frame terms at that order would be Einstein's values, and the
  first departures would be at the second post-Newtonian order and in radiation.
- That "if" is a reading, made on 15 December 2026, of an equation that as a whole has no solution for two bodies
  with this tensor. The equations that fail are of the same order in 1/c as the equation that fixes g₄. I have not
  shown that a flow exists for two moving bodies which satisfies every equation except the transverse-traceless
  ones; for the static tidal case the script shows that the equations which fix g₄ and g_i do not involve the
  part that fails. **No cell of the row is changed on the strength of this section.** The cells for the
  Nordtvedt effect, the periastron advance and the preferred-frame coefficient α₂ stay as they were (out of scope,
  or partial), and the question goes to the author as items 1 and 2 of
  [../docs/QUESTIONS_FOR_THE_AUTHOR.md](../docs/QUESTIONS_FOR_THE_AUTHOR.md): if the symmetric part has ten
  components, all of this is general relativity; if it has four, equation (32) cannot hold near two bodies.

## 9. What this means for the row

| question | the model's own answer | where it is scored |
|---|---|---|
| Is electromagnetism contained in the field equation? | No (Result 1). Maxwell's vacuum equations and the Lorentz force are asserted separately. | the electromagnetism pack, as assertions marked same_physics_as |
| How many gravitational wave modes, and which? | Under (c) with the printed tensor: none. Under (e)-(f): one scalar. | lorentz/gw-polarization: FAIL |
| Orbital decay of a binary | Under (c): none. Under (e)-(f): 1/6 of Einstein's. | dynamics/binary-pulsar-orbital-decay: FAIL |
| Frame dragging | The 0i component of (c) on the printed S_0i is Einstein's linear equation: the Lense-Thirring rate. | gravity/gyroscope-precession, marked same_physics_as |
| Speed of the waves | c in both readings | dynamics/gw170817-speed: PASS |
| What would give the observed waves? | Ten components of strain under (c): linearised general relativity (Result 3). | an import (the deleted row asymmetric-tensor-fork-plus-gr); the author now names the TT shear as the carrier and calls its equation open (#132) |
| Which static geometry around one body? | Schwarzschild's: the printed tensor with the medium flowing radially solves the full equation exactly (Result 7); the printed static matrix does not. | the gravity pack: PASS, twins of general relativity |
| Does that survive a second body? | No. At order 1/c⁴ the spatial equations cannot be satisfied in the tidal field of another mass (Result 8). The equations of first post-Newtonian order can, and give Einstein's potentials. | no cell: dynamics/llr-nordtvedt and the periastron advance stay out of scope; a question for the author |
| Is there a horizon and a shadow? | Two printed answers: yes, at r_c, with Schwarzschild's shadow (the line element); no (the fourth-order equation, Result 6). | gravity/black-hole-shadows carries the first: PASS, a twin of general relativity; the second would fail |
| What does the expansion law need as a source? | The critical density with p_r = −ρc² (Result 5); the printed Λ = 2/R_h² is two thirds of it. | not an eval; declared under `claims: unseen` |
