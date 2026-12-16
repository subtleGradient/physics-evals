"""Checks of the evals and rows built from the modified-gravity and extra-dimension upload folders (session 3).

    python3 -m unittest discover -s data/modified-gravity-tests -p "test_*.py"

What is checked: the typed numbers are on their pages (when the uploads are present); each eval's target is what
its README says; the external-field module of theories/mond reproduces the published tables; and the rankings
the evals exist to produce come out (theories are started in the sandbox, as ./pe run does, without probes).
"""
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))

from harness import evalspec, paths, run  # noqa: E402
from harness import theory as theory_module  # noqa: E402

os.environ.setdefault("PE_THEORIES", str(ROOT / "theories"))
HERE = Path(__file__).resolve().parent
FOLDERS = ["02a_arxiv-modified-gravity-dark-sector", "03b_arxiv-gravity-tests-lorentz-extra-dims"]
HAVE_UPLOADS = all((paths.uploads_root() / folder).is_dir() for folder in FOLDERS)


def case(eval_id, case_id=None):
    cases = {c["id"]: c for c in evalspec.load(eval_id).cases}
    return cases[case_id] if case_id else next(iter(cases.values()))


def verdict(theory, eval_id):
    result, _ = run.run_cell(theory_module.load_manifest(theory), evalspec.load(eval_id), probes=False)
    return result["score"]["all"]["verdict"]


class TypedNumbers(unittest.TestCase):
    @unittest.skipUnless(HAVE_UPLOADS, "upload folders not present")
    def test_every_typed_number_is_on_its_page(self):
        done = subprocess.run([sys.executable, str(HERE / "check_typed_numbers.py"), str(paths.uploads_root())], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-2000:])

    @unittest.skipUnless(HAVE_UPLOADS, "upload folders not present")
    def test_external_field_module_reproduces_the_published_tables(self):
        done = subprocess.run([sys.executable, str(ROOT / "theories/mond/derivations/check_external_field.py")], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout[-2000:])


class Targets(unittest.TestCase):
    def test_short_range_limits_are_two_sigma(self):
        lee = case("gravity/inverse-square-short-range", "strength-1-lee-2020")
        self.assertEqual(lee["targets"]["range_m"], 0.0)
        self.assertAlmostEqual(lee["sigma"]["range_m"], 38.6e-6 / 2, delta=1e-12)
        kapner = case("gravity/inverse-square-short-range", "strength-8-3-kapner-2007")
        self.assertAlmostEqual(kapner["inputs"]["strength_alpha"], 8 / 3)
        self.assertAlmostEqual(kapner["sigma"]["range_m"], 44e-6 / 2, delta=1e-12)

    def test_graviton_mass_limit_is_the_one_sided_90_percent_point(self):
        only = case("dynamics/graviton-mass-bound")
        self.assertAlmostEqual(only["sigma"]["graviton_mass_ev"] * 1.2816, 2.42e-23, delta=1e-27)

    def test_wide_binary_analyses_disagree(self):
        chae = case("galaxies/wide-binaries", "chae-2023")
        banik = case("galaxies/wide-binaries", "banik-2024")
        self.assertAlmostEqual(chae["targets"]["gravity_boost"], 1.43)
        self.assertAlmostEqual(banik["targets"]["gravity_boost"], 0.992, delta=5e-4)
        self.assertAlmostEqual(banik["sigma"]["gravity_boost"], 0.021, delta=5e-4)
        apart = (chae["targets"]["gravity_boost"] - banik["targets"]["gravity_boost"]) / (chae["sigma"]["gravity_boost"] ** 2 + banik["sigma"]["gravity_boost"] ** 2) ** 0.5
        self.assertGreater(apart, 6.0)
        self.assertIs(evalspec.load("galaxies/wide-binaries").spec.get("counts"), False)

    def test_quadrupole_is_the_published_value(self):
        only = case("dynamics/solar-system-quadrupole")
        self.assertAlmostEqual(only["targets"]["quadrupole_s2"], 3e-27, delta=1e-33)
        self.assertAlmostEqual(only["sigma"]["quadrupole_s2"], 3e-27, delta=1e-33)

    def test_lhaaso_conversion(self):
        only = case("lorentz/vacuum-dispersion-lhaaso")
        per_eta = only["meta"]["eta_1"]["lag_per_unit_eta"]
        self.assertAlmostEqual(only["targets"]["lag_linear_s_per_gev"], 0.003 * per_eta, delta=1e-12)
        self.assertAlmostEqual(only["sigma"]["lag_linear_s_per_gev"], 0.115 / 1.959964 * per_eta, delta=1e-9)
        # a Planck-scale linear effect of unit strength: a few milliseconds per GeV from z = 0.151
        self.assertTrue(4e-3 < per_eta < 8e-3, per_eta)


    def test_perihelion_residuals_are_not_centred_on_zero(self):
        cases = {c["id"]: c for c in evalspec.load("dynamics/solar-system-perihelion-residuals").cases}
        old = {c["id"]: c for c in evalspec.load("dynamics/solar-system-extra-acceleration").cases}
        self.assertEqual(set(cases), set(old))
        for name, new in cases.items():
            # the same half-widths as the zero-centred eval, to the two digits the sources print
            self.assertAlmostEqual(new["sigma"]["extra_acceleration_m_s2"] / old[name]["sigma"]["extra_acceleration_m_s2"], 1.0, delta=0.05)
            self.assertNotEqual(new["targets"]["extra_acceleration_m_s2"], 0.0)
        chi2 = sum((c["targets"]["extra_acceleration_m_s2"] / c["sigma"]["extra_acceleration_m_s2"]) ** 2 for c in cases.values())
        self.assertAlmostEqual(chi2, 1.59, delta=0.02)                     # zero against the six fitted values
        # a positive supplementary advance is an outward push in the pack's convention
        self.assertLess(cases["mercury"]["targets"]["extra_acceleration_m_s2"], 0.0)


class Rankings(unittest.TestCase):
    def test_large_extra_dimensions_fail_and_the_warped_one_passes(self):
        self.assertEqual(verdict("add-large-extra-dimensions", "gravity/inverse-square-short-range"), "FAIL")
        self.assertEqual(verdict("randall-sundrum", "gravity/inverse-square-short-range"), "PASS")
        self.assertEqual(verdict("status-quo", "gravity/inverse-square-short-range"), "PASS")

    def test_the_quadrupole_separates_linear_gravity_from_gradual_mond(self):
        self.assertEqual(verdict("status-quo", "dynamics/solar-system-quadrupole"), "PASS")
        self.assertEqual(verdict("mond", "dynamics/solar-system-quadrupole"), "FAIL")
        self.assertEqual(verdict("mond-simple-mu", "dynamics/solar-system-quadrupole"), "FAIL")

    def test_gw170817_kills_the_quartic_galileon_and_spares_the_skordis_zlosnik_theory(self):
        self.assertEqual(verdict("horndeski-generic", "dynamics/gw170817-speed"), "FAIL")
        self.assertEqual(verdict("horava-lifshitz", "dynamics/gw170817-speed"), "FAIL")
        self.assertEqual(verdict("aest-skordis-zlosnik", "dynamics/gw170817-speed"), "PASS")
        self.assertEqual(verdict("bimetric-massive-gravity", "dynamics/graviton-mass-bound"), "PASS")

    def test_lhaaso_excludes_a_linear_planck_scale_dispersion(self):
        self.assertEqual(verdict("status-quo", "lorentz/vacuum-dispersion-lhaaso"), "PASS")
        self.assertEqual(verdict("lqg-linear-dispersion", "lorentz/vacuum-dispersion-lhaaso"), "FAIL")

    def test_perihelion_residuals_rank_as_the_zero_centred_version_does(self):
        self.assertEqual(verdict("status-quo", "dynamics/solar-system-perihelion-residuals"), "PASS")
        self.assertEqual(verdict("mond-simple-mu", "dynamics/solar-system-perihelion-residuals"), "FAIL")

    def test_the_superfluid_and_conformal_rows_on_the_local_tests(self):
        self.assertEqual(verdict("superfluid-dark-matter", "dynamics/solar-system-quadrupole"), "PASS")
        self.assertEqual(verdict("conformal-gravity", "dynamics/solar-system-quadrupole"), "PASS")
        result, _ = run.run_cell(theory_module.load_manifest("superfluid-dark-matter"), evalspec.load("galaxies/wide-binaries"), probes=False)
        self.assertEqual(result["score"]["all"]["verdict"], "FAIL")

    def test_mog_falls_off_beyond_its_range(self):
        self.assertEqual(verdict("mog-stvg", "galaxies/lensing-circular-velocity"), "FAIL")


if __name__ == "__main__":
    unittest.main()
