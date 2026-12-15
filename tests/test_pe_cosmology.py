"""sdk/python/pe_cosmology.py against closed forms and an independent integrator."""
import math
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sdk" / "python"))
import pe_cosmology as pc  # noqa: E402

Z = np.array([0.0, 1e-4, 0.0123, 0.3, 0.51, 1.0, 2.33, 7.5, 1089.0, 0.2, 0.02])     # unsorted on purpose


def flat_lcdm(omega_m):
    return pc.Background(lambda z: np.sqrt(omega_m * (1 + z) ** 3 + 1 - omega_m))


class ClosedForms(unittest.TestCase):
    def test_einstein_de_sitter(self):
        model = pc.Background(lambda z: (1 + z) ** 1.5)
        np.testing.assert_allclose(model.comoving_distance(Z), 2 * (1 - 1 / np.sqrt(1 + Z)), rtol=1e-12, atol=1e-15)
        np.testing.assert_allclose(model.lookback_time(Z), (2 / 3) * (1 - (1 + Z) ** -1.5), rtol=1e-12, atol=1e-15)

    def test_milne_is_open(self):
        model = pc.Background(lambda z: 1 + z, omega_k=1.0)
        np.testing.assert_allclose(model.comoving_distance(Z), np.log1p(Z), rtol=1e-12, atol=1e-15)
        np.testing.assert_allclose(model.transverse_distance(Z), Z * (1 + Z / 2) / (1 + Z), rtol=1e-12, atol=1e-15)
        np.testing.assert_allclose(model.luminosity_distance(Z), Z * (1 + Z / 2), rtol=1e-12, atol=1e-15)

    def test_de_sitter(self):
        model = pc.Background(lambda z: np.ones_like(z))
        np.testing.assert_allclose(model.transverse_distance(Z), Z, rtol=1e-12, atol=1e-15)
        np.testing.assert_allclose(model.volume_distance(Z), Z, rtol=1e-12, atol=1e-15)

    def test_closed_model_uses_sine(self):
        # matter-only closed model: E^2 = Om (1+z)^3 + Ok (1+z)^2, Ok = 1 - Om < 0
        omega_m = 2.0
        model = pc.Background(lambda z: np.sqrt(omega_m * (1 + z) ** 3 + (1 - omega_m) * (1 + z) ** 2), omega_k=1 - omega_m)
        z = np.array([0.5, 1.0, 3.0])
        # Mattig's relation for d_L (units c/H0), q0 = Om/2
        q0 = omega_m / 2
        mattig = (q0 * z + (q0 - 1) * (np.sqrt(1 + 2 * q0 * z) - 1)) / q0 ** 2
        np.testing.assert_allclose(model.luminosity_distance(z), mattig, rtol=1e-11)

    def test_scalar_only_callable(self):
        model = pc.Background(lambda z: math.sqrt(0.3 * (1 + z) ** 3 + 0.7))
        np.testing.assert_allclose(model.comoving_distance(Z), flat_lcdm(0.3).comoving_distance(Z), rtol=1e-13, atol=1e-15)


class AgainstIndependentCodes(unittest.TestCase):
    def test_scipy_quad(self):
        from scipy import integrate
        omega_m = 0.31
        model = flat_lcdm(omega_m)
        for z in (0.01, 0.7, 2.33, 1089.0):
            expected = integrate.quad(lambda x: 1 / math.sqrt(omega_m * (1 + x) ** 3 + 1 - omega_m), 0, z, epsabs=0, epsrel=1e-13, limit=400)[0]
            self.assertAlmostEqual(float(model.comoving_distance(z)[0]) / expected, 1.0, places=11)

    def test_astropy(self):
        try:
            from astropy.cosmology import FlatLambdaCDM, LambdaCDM
        except ImportError:
            self.skipTest("astropy not installed")
        z = np.array([0.05, 0.4, 1.2, 2.3])
        reference = FlatLambdaCDM(H0=70.0, Om0=0.3, Tcmb0=0.0)
        unit = 299792.458 / 70.0
        model = flat_lcdm(0.3)
        np.testing.assert_allclose(model.luminosity_distance(z) * unit, reference.luminosity_distance(z).value, rtol=1e-7)
        np.testing.assert_allclose(model.distance_modulus(z, unit_mpc=unit), reference.distmod(z).value, atol=1e-6)
        curved = LambdaCDM(H0=70.0, Om0=0.3, Ode0=0.6, Tcmb0=0.0)
        model = pc.Background(lambda x: np.sqrt(0.3 * (1 + x) ** 3 + 0.1 * (1 + x) ** 2 + 0.6), omega_k=0.1)
        np.testing.assert_allclose(model.transverse_distance(z) * unit, curved.comoving_transverse_distance(z).value, rtol=1e-7)


class SoundHorizon(unittest.TestCase):
    def test_matter_only_closed_form(self):
        # E = (1+z)^(3/2), no baryons: r_s = (1/sqrt(3)) * 2 / sqrt(1+z)
        model = pc.Background(lambda z: (1 + z) ** 1.5)
        z = np.array([10.0, 1000.0, 1089.9])
        np.testing.assert_allclose(model.sound_horizon(z, 0.0), 2 / np.sqrt(3 * (1 + z)), rtol=1e-12)

    def test_radiation_only_closed_form(self):
        # E = sqrt(Or) (1+z)^2, no baryons: r_s = 1 / [sqrt(3 Or) (1+z)]
        omega_r = 1e-4
        model = pc.Background(lambda z: math.sqrt(omega_r) * (1 + z) ** 2)
        z = np.array([500.0, 2000.0])
        np.testing.assert_allclose(model.sound_horizon(z, 0.0), 1 / (math.sqrt(3 * omega_r) * (1 + z)), rtol=1e-12)

    def test_against_quad_with_baryons(self):
        from scipy import integrate
        omega_m, omega_r, ratio = 0.31, 9.1e-5, 680.0
        E = lambda z: np.sqrt(omega_m * (1 + z) ** 3 + omega_r * (1 + z) ** 4 + 1 - omega_m - omega_r)  # noqa: E731
        model = pc.Background(E)
        for z in (1059.9, 1089.9):
            upper = 1 / (1 + z)
            expected = integrate.quad(lambda a: 1 / (a * a * E(1 / a - 1) * math.sqrt(3 * (1 + ratio * a))), 0, upper, epsabs=0, epsrel=1e-12)[0]
            self.assertAlmostEqual(float(model.sound_horizon(z, ratio)[0]) / expected, 1.0, places=10)
        self.assertAlmostEqual(float(model.acoustic_angle(1089.9, ratio)[0]),
                               float(model.sound_horizon(1089.9, ratio)[0] / model.transverse_distance(1089.9)[0]), places=15)


class AgainstPlanckTable(unittest.TestCase):
    """The sound horizon at Planck's own best parameters against Planck's own table (a Boltzmann code).

    Planck's base model has one neutrino of 0.06 eV, which is radiation before last scattering and
    matter today; the test removes its present-day mass density from the early matter density.
    """

    def test_sound_horizons(self):
        import yaml
        from scipy.special import zeta
        path = Path(__file__).resolve().parent.parent / "data" / "planck-2018" / "cmb_summary.yaml"
        if not path.exists():
            self.skipTest("data/planck-2018 not present")
        planck = yaml.safe_load(path.read_text())["planck_2018_vi"]
        known = ThermalHistory.CONSTANTS
        h = planck["H0_km_s_mpc"]["value"] / 100
        omega_gamma = pc.blackbody_density_parameter(planck["T_cmb_K"]["value"], known)
        species = 3.046
        omega_r = omega_gamma * (1 + pc.neutrino_to_photon_density(species)) / h ** 2
        # one massive species: number density (3/11) n_gamma (slightly more for N_eff > 3), times its mass
        thermal = known["k_B"] * planck["T_cmb_K"]["value"] / (known["hbar"] * known["c"])
        photons = 2 * zeta(3) / math.pi ** 2 * thermal ** 3
        neutrinos = (3 / 11) * (species / 3) ** 0.75 * photons
        mass_kg = 0.06 * 1.602176634e-19 / known["c"] ** 2
        critical = 3 * (1e5 / (1e6 * known["pc"])) ** 2 / (8 * math.pi * known["G"])
        omega_nu = mass_kg * neutrinos / critical / h ** 2
        self.assertAlmostEqual(omega_nu * h ** 2, 0.06 / 93.14, delta=2e-6)
        omega_m = planck["Omega_m"]["value"]
        early = pc.Background(lambda z: np.sqrt((omega_m - omega_nu) * (1 + z) ** 3 + omega_r * (1 + z) ** 4 + 1 - omega_m - omega_r))
        ratio = 3 * planck["omega_b_h2"]["value"] / (4 * omega_gamma)
        hubble_distance = known["c"] / 1e3 / planck["H0_km_s_mpc"]["value"]
        r_star = float(early.sound_horizon(planck["z_star"]["value"], ratio)[0]) * hubble_distance
        r_drag = float(early.sound_horizon(planck["z_drag"]["value"], ratio)[0]) * hubble_distance
        self.assertAlmostEqual(r_star / planck["r_star_mpc"]["value"], 1.0, delta=3e-4)
        self.assertAlmostEqual(r_drag / planck["r_drag_mpc"]["value"], 1.0, delta=3e-4)
        # with massless neutrinos only (what a short calculation does) the horizon is 0.11% smaller
        massless = pc.Background(lambda z: np.sqrt(omega_m * (1 + z) ** 3 + omega_r * (1 + z) ** 4 + 1 - omega_m - omega_r))
        short = float(massless.sound_horizon(planck["z_star"]["value"], ratio)[0]) * hubble_distance
        self.assertAlmostEqual(short / r_star, 1 - 1.1e-3, delta=2e-4)
        theta = 100 * float(massless.acoustic_angle(planck["z_star"]["value"], ratio)[0])
        self.assertAlmostEqual(theta / planck["theta_star_100"]["value"], 1 - 7e-4, delta=2e-4)


class ThermalHistory(unittest.TestCase):
    CONSTANTS = {"k_B": 1.380649e-23, "hbar": 1.054571817646156e-34, "c": 299792458.0, "G": 6.67430e-11,
                 "pc": 3.0856775814913673e16}

    def test_photon_density(self):
        # independent route: Stefan-Boltzmann constant sigma = 5.670374419e-8 W m^-2 K^-4 (CODATA), rho c^2 = 4 sigma T^4 / c
        temperature = 2.7255
        energy = 4 * 5.670374419e-8 * temperature ** 4 / 299792458.0
        hundred = 1e5 / 3.0856775814913673e22
        expected = energy / 299792458.0 ** 2 / (3 * hundred ** 2 / (8 * math.pi * 6.67430e-11))
        self.assertAlmostEqual(pc.blackbody_density_parameter(temperature, self.CONSTANTS) / expected, 1.0, places=8)
        self.assertAlmostEqual(expected, 2.473e-5, delta=2e-8)

    def test_neutrino_factor(self):
        self.assertAlmostEqual(pc.neutrino_to_photon_density(1.0), (7 / 8) * (4 / 11) ** (4 / 3), places=15)
        self.assertAlmostEqual(pc.neutrino_to_photon_density(3.0), 0.6813, places=4)


class Observables(unittest.TestCase):
    def test_heliocentric_factor(self):
        model = flat_lcdm(0.3)
        z_cmb, z_hel = np.array([0.1, 0.5]), np.array([0.101, 0.499])
        np.testing.assert_allclose(model.luminosity_distance(z_cmb, z_hel),
                                   (1 + z_hel) * model.transverse_distance(z_cmb), rtol=1e-14)

    def test_bao_mixed_vector(self):
        model = flat_lcdm(0.3)
        z = np.array([0.3, 0.5, 0.5, 2.33])
        names = ["DV_over_rd", "DM_over_rd", "DH_over_rd", "DH_over_rd"]
        got = model.bao(z, names, ruler=0.03)
        dm, dh = model.transverse_distance(z), 1 / np.sqrt(0.3 * (1 + z) ** 3 + 0.7)
        expected = np.array([np.cbrt(z[0] * dm[0] ** 2 * dh[0]), dm[1], dh[2], dh[3]]) / 0.03
        np.testing.assert_allclose(got, expected, rtol=1e-13)
        with self.assertRaises(ValueError):
            model.bao(z, ["DM_over_rd"] * 3 + ["F_AP"])
        with self.assertRaises(ValueError):
            model.bao(z, names[:2])

    def test_hubble_rate_needs_h0(self):
        model = flat_lcdm(0.3)
        with self.assertRaises(NotImplementedError):
            model.hubble_rate([0.5])
        np.testing.assert_allclose(model.hubble_rate([0.0, 1.0], 70.0), [70.0, 70.0 * math.sqrt(0.3 * 8 + 0.7)])

    def test_distance_laws_without_expansion(self):
        # a theory that states distances directly (here: Euclidean Hubble law d = z)
        model = pc.Distances(dm=lambda z: z, dh=lambda z: np.ones_like(z), dv=lambda z: 2 * z)
        np.testing.assert_allclose(model.bao([0.5, 0.5, 0.5], list(pc.BAO_QUANTITIES)), [0.5, 1.0, 1.0])
        np.testing.assert_allclose(model.distance_modulus([0.1], [0.2]), 5 * np.log10(1.2 * 0.1))
        with self.assertRaises(NotImplementedError):
            model.hubble_rate([0.1], 70.0)

    def test_absolute_modulus_needs_a_unit(self):
        with self.assertRaises(NotImplementedError):
            flat_lcdm(0.3).absolute_distance_modulus([0.1])
        model = pc.Background(lambda z: np.sqrt(0.3 * (1 + z) ** 3 + 0.7), h0_km_s_mpc=70.0, c_km_s=299792.458)
        self.assertAlmostEqual(model.unit_mpc, 299792.458 / 70.0)
        relative = model.distance_modulus([0.1, 1.0])
        np.testing.assert_allclose(model.absolute_distance_modulus([0.1, 1.0]),
                                   relative + 5 * math.log10(299792.458 / 70.0) + 25, rtol=1e-14)

    def test_rejects_bad_redshifts(self):
        with self.assertRaises(ValueError):
            flat_lcdm(0.3).comoving_distance([-0.5])


if __name__ == "__main__":
    unittest.main()
