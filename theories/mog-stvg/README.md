# mog-stvg

**What it is.** J. W. Moffat's scalar-tensor-vector gravity (2005, arXiv:gr-qc/0506021), known as MOG: a
metric, a massive vector field that repels, and three scalar fields that let the gravitational coupling, the
vector's mass and its coupling vary. It was built to fit galaxy rotation curves and clusters without dark
matter. What it delivers for a calculation is one weak-field law (its Eq. 54),

    a(r) = −(G₀M/r²) { 1 + √(M₀/M) [1 − e^(−r/r₀)(1 + r/r₀)] },

with two fitted numbers. The paper says of the strength of the Yukawa term that it "is based on
phenomenology and is not at present derivable from the STVG action formalism" (PDF p.9). This is not the
same theory as `moffat-nonsymmetric-gravity` (his earlier theory with a nonsymmetric metric), which has a
row of its own.

**What is declared.** M₀ = 9.60 × 10¹¹ M☉ and r₀ = 13.92 kpc (Eq. 59, PDF p.10), fitted by the authors to
galaxy rotation curves. The paper gives other values for dwarf galaxies (Eq. 60) and for clusters, and says
the numbers "run" with scale without giving the rule; this row uses the galaxy values everywhere and is a
test of that choice.

**What is computed.** Rotation curves and the Tully–Fisher speed from the law with the visible matter the
evals supply (status `fitted`: the law's two numbers were fitted to rotation curves, possibly of some of the
same galaxies). Far beyond r₀ the law is Newton's with a larger constant, so rotation speeds must fall as
1/√r beyond a few tens of kiloparsecs: the lensing evals, which follow the speed to hundreds of
kiloparsecs, test that.

**What is declined.** Everything below the scale of galaxies: wide binaries, the planets, the laboratory.
With the galaxy values the law would give a constant extra acceleration of G₀√(M₀M)/(2r₀²) = 3.5 × 10⁻¹⁶ m/s²
at the planets and a boost of 4 × 10⁻⁵ in a wide binary, both invisible. But the paper does not claim
those values there: it says the range and the strength must vary between the solar system and galaxies
"to guarantee consistency with solar system observations" (PDF p.14), chooses the solar-system strength to
satisfy a bound (its Eq. 71), and prints neither a value nor a rule. An answer that is chosen to agree is
not a prediction, and at the scale of wide binaries the law could give anything between Newton's constant
and G∞. The row abstains on all three and says why. The acceleration relation as a function of g_bar alone (the law is not such a
function). Gravitational waves: the source is silent, the critique in the folder (Boran et al.,
arXiv:1710.06168) says the theory is excluded by GW170817 as a "dark matter emulator", and the author's
reply is not on this machine. Clusters and the Bullet Cluster: Brownstein and Moffat (arXiv:astro-ph/0702146)
fit the lensing map with the position of the "MOG centre" as a free parameter (140 kpc from the gas peak);
no eval here holds the maps.

**How the general-relativity cells are treated.** Out of scope (treatment 3 of 3: borrow / own calculation
/ out of scope). The paper works out the perihelion advance and the deflection of light with G = G₀
"within the experimental errors" (PDF p.11-12), that is, with solar-system parameters chosen so that
general relativity's values come out; borrowing those cells would score the choice.

**Stances and invokes.** A vector field with a charge proportional to mass and three scalar fields, none
observed. Dark matter: a modified law.
