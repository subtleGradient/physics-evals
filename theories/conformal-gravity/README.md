# conformal-gravity

Conformal (Weyl) gravity as Philip Mannheim and Demosthenes Kazanas state it: the action is the
square of the Weyl tensor, the only one that is invariant under local rescalings of the metric,
and the field equations (the Bach equations) are fourth order. Its appeal is that it has no
dark matter and no cosmological-constant problem; its cost is a linear potential whose effects
have to be seen, or hidden, everywhere.

## What it says and where

**Outside a source** the exact static solution (Mannheim & Kazanas 1989) gives, per unit test
mass and per solar mass of source,

    V*(r) = −β* c²/r + γ* c² r/2,      β* = GM_sun/c²,

and the rest of the universe adds two terms centred on the galaxy one sits in: a linear one from
the homogeneous background seen in the galaxy's rest frame, γ0 c² r/2, and a quadratic one from
the inhomogeneities outside, −κ c² r²/2 (Mannheim & O'Brien 2011). The three numbers, fitted by
the authors to 111 and then 138 rotation curves and declared here as fitted (not refitted):

| | in the papers | here (SI) |
|---|---|---|
| γ* (per solar mass) | 5.42 × 10⁻⁴¹ cm⁻¹ | 5.42 × 10⁻³⁹ m⁻¹ |
| γ0 | 3.06 × 10⁻³⁰ cm⁻¹ | 3.06 × 10⁻²⁸ m⁻¹ |
| κ | 9.54 × 10⁻⁵⁴ cm⁻² | 9.54 × 10⁻⁵⁰ m⁻² |

(Mannheim & O'Brien, Phys. Rev. Lett. 106, 121101 (2011) and Phys. Rev. D 85, 124020 (2012).)
Many of those galaxies are in SPARC, so the galaxy cells here are not out of sample for the
authors' fit; the parameters' `fitted_on` names the three galaxy evals so that the harness flags
those cells `in-sample`, although the fit was the authors' on their own sample, not on these
evals' splits.

**Galaxies** (the theory's own cells). For an exponential disk of N* solar masses and scale
length R0 the circular speed is (Mannheim 2006, Eqs. 230–233; Mannheim & O'Brien 2012, Eq. 8)

    v² = v²_Newton + (N* γ* c² R²/2R0) I₁(R/2R0) K₁(R/2R0) + γ0 c² R/2 − κ c² R².

v²_Newton is the eval's own Newtonian speed of the visible matter at SPARC's adopted
mass-to-light ratios (β* is exactly Newton's); N* is stars plus gas, with the gas given the
stellar scale length (the authors do the same for most galaxies; beyond a few R0 the term is
N* γ* c² R/2 whatever the distribution). The global terms dominate in dwarfs: at 5 kpc γ0 alone
gives 46 km/s, which is why DDO 154 comes out right with no number per galaxy. In large spirals
the −κ R² term turns the curve down beyond about 30 kpc; the authors introduced it for that.
With calibration data one number per galaxy is fitted, a common scale of the stellar
mass-to-light ratios with a 0.1 dex prior, exactly as `theories/mond` does (the authors fit
M/L freely, often to several times the 3.6 µm value; with SPARC's fixed values the big spirals
fall short, NGC 3198 by 15%). The radial acceleration relation is abstained: the extra pull
depends on N* and R separately, not on g_bar.

Results on the board (no probes, 2026-12-15): rotation curves TENSION, median χ²/n = 2.01,
straddling the PASS edge (the status quo sits at 2.11, MOND at 1.87); the outer curve from the
inner FAIL (χ²/dof 16); the Tully-Fisher relation TENSION (χ²/dof 3.2).

**Lensing** is abstained, deliberately. Whether the linear potential bends light toward or away
from the mass, and by how much, is disputed: Edery & Paranjape (1998) found the γ term
repulsive for light, Sultana & Kazanas (2010) argued that the conformally related coordinate
choice reverses this. No answer is stated here rather than a contested one.

**The solar system** is general relativity's, borrowed from the status quo. The Sun's own
linear term pulls inward by γ* c²/2 = 2.4 × 10⁻²² m/s² at every distance: 6 × 10⁻²¹ of the
Newtonian acceleration at Mercury, 4 × 10⁻¹⁸ at Saturn; its bending of light, of order γ* R at
impact parameter R, is 4 × 10⁻²⁵ of Einstein's 4GM/(c²R) at the solar limb. The global terms are large (γ0 c²/2 = 1.4 × 10⁻¹¹ m/s², κ c² D = 2 × 10⁻¹²
m/s² at the Sun's distance D = 8 kpc from the Galactic centre) but they are centred on the
Galaxy, not the Sun: they accelerate the Sun and its planets alike and only their tide is felt,
γ0 c² r/(2D) ≈ 10⁻¹⁹ m/s² across Saturn's orbit, five orders below the ephemeris bounds
(the ratio of a planet's distance from the Sun to the Sun's from the Galactic centre is
6 × 10⁻⁹). The extra-acceleration eval is answered with the Sun's term, 2.4 × 10⁻²² m/s² per
solar mass, which passes; the other gravity cells are identical to the status quo's.

**Gravity that moves**: a covariant metric theory with one universal matter coupling, so the
speed of gravitational waves, their potential delay, the absence of a Nordtvedt effect, a
constant G and no preferred frame are the status quo's answers, borrowed. Gravitational
radiation from binaries is a fourth-order calculation that the sources used do not state; the
orbital-decay and post-Keplerian cells are abstained (in scope, so they count against the
theory's coverage). The polarization content of its waves is out of scope for the same reason.

**Cosmology** (Mannheim 2003, 2006 Sect. 10). The cosmological solution has a negative effective
coupling, so matter does not decelerate the expansion, the universe is open, and

    H(z)² = H0² [Ω̄_Λ + (1 − Ω̄_Λ)(1 + z)²],    q0 = −Ω̄_Λ = −0.37,

the author's fit to the 1998–2003 supernova Hubble diagram (declared fitted, not refitted). The
distance-modulus and BAO-shape cells follow from that; H0 = 70 km/s/Mpc is a round value chosen
here (declared postulated) for the chronometer and distance-ladder cells, since the author's
fits used relative distances only. The theory has no standard early universe, so the CMB
acoustic scale, the absolute BAO ruler and the primordial spectrum are abstained; the CMB
temperature law T0(1 + z) holds in any adiabatic expansion and is borrowed.

Results on the board (no probes, 2026-12-15): the supernova shape cells FAIL (Pantheon+ nodes
χ²/dof 3.6, DES nodes 3.5–4.1; Union3 TENSION): a universe with no matter term and q0 = −0.37
fitted the 1998–2003 diagram and does not fit the modern one. The BAO shape cells FAIL by a wide
margin (χ²/dof 19–76). The chronometers and the distance ladder pass with H0 = 70. The
every-supernova cells, which do not count, pass because their per-object errors are wide.

**Out of scope**: atoms, nuclei, particles, and the Lorentz-pack tests of light and electrons
(the theory is about gravity; it takes the Standard Model as its matter). The one Lorentz cell
claimed is the universality of free fall (one metric for all matter).

## Known criticisms, recorded

- Flanagan (Phys. Rev. D 74, 023002, 2006) argued that the Newtonian limit of conformal gravity
  depends on how matter is coupled, and that with the usual conformally coupled scalar the
  potential of ordinary matter is not the Mannheim–Kazanas one; Mannheim replied (Phys. Rev. D
  75, 124006, 2007). The cells here take the authors' potential as stated.
- The fourth-order theory has a ghost in its linearized spectrum; Bender & Mannheim (2008)
  argue it is absent in the correct quantization. Nothing on this board tests it.
- The lensing dispute above.

## Reading used

No copy of these papers is on this machine; the formulas and numbers are from memory of the
published versions. Checked: the large-R limit of the Bessel form is N* γ* c² R/2; the Freeman
form of v²_Newton is SPARC's own; the three constants are those quoted in the 2011 Letter and the
2012 paper (γ* and γ0 appear already in the 2006 review, γ0 as 3.06 × 10⁻³⁰ cm⁻¹; κ was
introduced in 2011).

- P. D. Mannheim and D. Kazanas, Astrophys. J. 342, 635 (1989).
- P. D. Mannheim, Prog. Part. Nucl. Phys. 56, 340 (2006), Sects. 6, 9, 10.
- P. D. Mannheim and J. G. O'Brien, Phys. Rev. Lett. 106, 121101 (2011); Phys. Rev. D 85,
  124020 (2012).
- P. D. Mannheim, Int. J. Mod. Phys. D 12, 893 (2003).
- A. Edery and M. B. Paranjape, Phys. Rev. D 58, 024011 (1998); J. Sultana and D. Kazanas,
  Phys. Rev. D 81, 127502 (2010).
- E. E. Flanagan, Phys. Rev. D 74, 023002 (2006).

## How it is built

`modules/galaxies.py` is the theory's own (the formula above, 4 declared parameters including
the mass-to-light prior width). `modules/cosmology.py` states the expansion law through the
SDK's `Background`. `modules/gravity.py`, `modules/dynamics.py` and `modules/lorentz.py` borrow
the status quo's modules for the cells listed above and implement the extra acceleration.
