"""Maxwell-Lorentz electrodynamics with special relativity on the classic experiments of
electricity, magnetism and light (evals/electromagnetism).  Owner: pk-classic-em.

Shared physics: the Lorentz transformation (addition of velocities, momentum of a fast particle),
the Lorentz force, and the magnetic moment of an electron with its spin.
"""
import math

from pe_theory import Abstain, observable


def add_velocities(u, w, c):
    """Speed in the laboratory of something moving at u in a frame that moves at w (same line)."""
    return (u + w) / (1.0 + u * w / c ** 2)


def momentum_over_mc(ctx, rigidity_t_m):
    """p/(m c) of an electron from its magnetic rigidity B rho: the Lorentz force e v B bends the path
    to the radius rho with p = e B rho, whatever the law that connects p with v."""
    return ctx.constants["e"] * rigidity_t_m / (ctx.constants["m_e"] * ctx.constants["c"])


@observable("electron.speed_from_magnetic_rigidity")
def speed_from_magnetic_rigidity(inputs, ctx):
    """Relativistic momentum p = m v / sqrt(1 - v^2/c^2), so with w = p/(m c): v/c = w / sqrt(1 + w^2).
    The electric deflection measures v because the force e E acts for a time (path)/v on momentum p."""
    rigidities = inputs["magnetic_rigidity_t_m"]
    rigidities = rigidities if isinstance(rigidities, list) else [rigidities]
    ws = [momentum_over_mc(ctx, rigidity) for rigidity in rigidities]
    return {"speed_over_c": [w / math.sqrt(1.0 + w * w) for w in ws]}


@observable("light.drag_coefficient")
def drag_coefficient(inputs, ctx):
    """Light has speed c/n in the rest frame of the water; the water moves at w.  In the laboratory
    the light moves at (c/n + w)/(1 + w/(n c)), so the fraction of w that is added is
        x = [(c/n + w)/(1 + w/(n c)) - c/n] / w = (1 - 1/n^2)/(1 + w/(n c)).
    The index is that of the water for the light's frequency in the water's frame; the Doppler
    shift of that frequency adds Lorentz's dispersion term -(lambda/n) dn/d lambda, which needs the
    dispersion of water and is left out because the question does not supply it."""
    c = ctx.constants["c"]
    n = math.sqrt(inputs["refractive_index_squared"])
    speeds = inputs["medium_speed_m_s"]
    speeds = speeds if isinstance(speeds, list) else [speeds]
    return {"drag_coefficient": [(add_velocities(c / n, w, c) - c / n) / w for w in speeds]}


# ---------------------------------------------------------------- magnetism of matter

ELECTRON_SPIN_G = 2.0                  # Dirac's value; the anomaly (1e-3) is far below these data
ELECTRON_ORBITAL_G = 1.0
LANTHANUM, LUTETIUM = 57, 71           # trivalent lanthanide ions carry Z - 57 electrons in the 4f shell
SCANDIUM, ZINC = 21, 30                # the iron group: 3d electrons, orbital moment quenched by the crystal
F_SHELL_L = 3


def hund_ground_state(electrons, shell_l):
    """(S, L, J) of a shell of angular momentum shell_l holding the given number of electrons:
    largest S, then largest L, then J = |L - S| below half filling and L + S from half filling on."""
    half = 2 * shell_l + 1
    unpaired = electrons if electrons <= half else 2 * half - electrons
    spin = unpaired / 2.0
    filled = electrons if electrons <= half else electrons - half
    orbital = float(sum(shell_l - i for i in range(filled)))
    total = abs(orbital - spin) if electrons < half else orbital + spin
    return spin, orbital, total


def lande_g(spin, orbital, total):
    """Ratio of magnetic moment to angular momentum, in units of e/(2m), for a state of given S, L, J:
    the projections of the spin moment (g = 2) and the orbital moment (g = 1) on J."""
    spin_share = (total * (total + 1) + spin * (spin + 1) - orbital * (orbital + 1)) / (2 * total * (total + 1))
    return ELECTRON_ORBITAL_G + (ELECTRON_SPIN_G - ELECTRON_ORBITAL_G) * spin_share


@observable("magnet.gyromagnetic_g_factor")
def gyromagnetic_g_factor(inputs, ctx):
    """Rare-earth metals: the moment sits on trivalent ions with a localized 4f shell, whose ground
    state follows Hund's rules; g' is its Lande factor.  Iron group: the crystal field quenches the
    orbital moment, the magnetism is spin, g' = 2.  Nothing else is attempted."""
    z = int(round(inputs["magnetic_element_atomic_number"]))
    if LANTHANUM < z < LUTETIUM:
        spin, orbital, total = hund_ground_state(z - LANTHANUM, F_SHELL_L)
        if total == 0:
            raise Abstain("the Hund's-rule ground state has J = 0: no moment and no angular momentum to compare")
        return {"gyromagnetic_g_factor": lande_g(spin, orbital, total)}
    if SCANDIUM <= z <= ZINC:
        return {"gyromagnetic_g_factor": ELECTRON_SPIN_G}
    raise Abstain("only the rare earths (Hund's rules) and the iron group (quenched orbital moment) are worked out")


# ---------------------------------------------------------------- light in a rotating frame

@observable("light.sagnac_beat_frequency")
def sagnac_beat_frequency(inputs, ctx):
    """A closed light path of area A and perimeter L turns at Omega_n about its normal.  In the
    inertial frame the mirrors move by v = Omega_n r during the transit, so the two senses differ
    in round-trip time by 4 A Omega_n / c^2 (first order; the same in the rotating frame from the
    Lorentz transformation, where it is the failure of clock synchronization round the loop).  In
    a laser cavity each sense resonates at its own frequency, the fractional difference being the
    fractional difference of optical length, and the beat is 4 A Omega_n / (L lambda).
    On the Earth a horizontal ring at latitude phi has Omega_n = Omega sin(phi)."""
    rate_through_ring = inputs["earth_rotation_rate_rad_s"] * math.sin(inputs["latitude_rad"])
    return {"beat_frequency_hz": inputs["ring_scale_factor_hz_per_rad_s"] * rate_through_ring}


# ---------------------------------------------------------------- charge

PROTON_CHARGE_OVER_E, ELECTRON_CHARGE_OVER_E, NEUTRON_CHARGE_OVER_E = 1.0, -1.0, 0.0


@observable("charge.net_charge_of_matter")
def net_charge_of_matter(inputs, ctx):
    """Charge is additive and quantized: the proton carries +e, the electron -e, the neutron none
    (quark charges 2/3 and -1/3 in units of the electron's, an assignment the Standard Model makes
    and does not derive)."""
    charge = (PROTON_CHARGE_OVER_E * inputs["protons"] + NEUTRON_CHARGE_OVER_E * inputs["neutrons"]
              + ELECTRON_CHARGE_OVER_E * inputs["electrons"])
    return {"net_charge_over_e": charge}


# ---------------------------------------------------------------- magneto-optics

@observable("magnetooptic.verdet_constant")
def verdet_constant(inputs, ctx):
    """Declined.  The classical formula (Becquerel's, the row lorentz-electron-theory) gives the
    rotation of a glass from its dispersion only up to a factor, the magneto-optic anomaly, which
    depends on how the levels of the glass's electrons split in a field.  Working physics takes that
    factor from measurement of each material."""
    raise Abstain("the Verdet constant of a glass is taken from measurement: the classical dispersion formula "
                  "misses a material factor (the magneto-optic anomaly) that is not computed here")
