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

    def test_rejects_bad_redshifts(self):
        with self.assertRaises(ValueError):
            flat_lcdm(0.3).comoving_distance([-0.5])


if __name__ == "__main__":
    unittest.main()
