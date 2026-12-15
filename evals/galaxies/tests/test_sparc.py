"""Checks of the SPARC parsing, selection and error model.

    python3 -m unittest discover -s evals/galaxies/tests
"""
import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402


class Ctx:
    def data(self, relative):
        return ROOT / "data" / relative


def shared():
    return evalspec.BuildContext(ROOT / "evals" / "galaxies" / "sparc-rotation-curves").pack_module()


class Parsing(unittest.TestCase):
    def test_sample_table_has_175_rows_of_19_fields(self):
        lines = (ROOT / "data/sparc/SPARC_Lelli2016c.mrt").read_text().splitlines()
        start = max(i for i, line in enumerate(lines) if line.startswith("-----")) + 1
        rows = [line.split() for line in lines[start:] if line.strip()]
        self.assertEqual(len(rows), 175)
        self.assertEqual({len(row) for row in rows}, {19})

    def test_known_rows(self):
        sample = shared().read_sample(Ctx().data("sparc/SPARC_Lelli2016c.mrt"))
        ddo154 = sample["DDO154"]
        self.assertEqual((ddo154["hubble_type"], ddo154["distance_mpc"], ddo154["e_distance_mpc"], ddo154["distance_method"]), (10, 4.04, 0.20, 2))
        self.assertEqual((ddo154["inclination_deg"], ddo154["e_inclination_deg"], ddo154["luminosity_1e9lsun"]), (64.0, 3.0, 0.053))
        self.assertEqual((ddo154["disk_scale_length_kpc"], ddo154["hi_mass_1e9msun"], ddo154["v_flat_kms"], ddo154["quality"]), (0.37, 0.275, 47.0, 2))
        big = sample["ESO563-G021"]      # widest numbers in the table
        self.assertEqual((big["distance_mpc"], big["luminosity_1e9lsun"], big["hi_mass_1e9msun"], big["v_flat_kms"]), (60.8, 311.177, 24.298, 314.6))

    def test_counts_match_the_paper(self):
        module = shared()
        sample = module.read_sample(Ctx().data("sparc/SPARC_Lelli2016c.mrt"))
        qualities = [row["quality"] for row in sample.values()]
        self.assertEqual([qualities.count(q) for q in (1, 2, 3)], [99, 64, 12])          # Sect. 3.2.2
        self.assertEqual(sum(row["distance_method"] == 1 for row in sample.values()), 97)   # Sect. 2.2
        science = [row for row in sample.values() if row["quality"] <= 2 and row["inclination_deg"] >= 30]
        self.assertEqual(len(science), 153)                                                # Sect. 3.2.2

    def test_rotmod_distances_agree_with_table(self):
        import zipfile
        module = shared()
        sample = module.read_sample(Ctx().data("sparc/SPARC_Lelli2016c.mrt"))
        with zipfile.ZipFile(Ctx().data("sparc/Rotmod_LTG.zip")) as archive:
            for member in archive.namelist():
                name = member.split("/")[-1][:-len("_rotmod.dat")]
                distance = float(archive.read(member).decode().splitlines()[0].split("=")[1].split()[0])
                self.assertAlmostEqual(distance, sample[name]["distance_mpc"], delta=0.011, msg=name)

    def test_selection(self):
        chosen = shared().galaxies(Ctx())
        self.assertEqual(len(chosen), 149)
        self.assertEqual(sum(table.shape[0] for _, _, table in chosen), 2700)
        for _, row, table in chosen:
            self.assertTrue(np.all(table[:, 2] <= 0.10 * table[:, 1] + 1e-12))


class PublishedRelation(unittest.TestCase):
    def test_our_selection_reproduces_the_published_binned_relation(self):
        """Lelli et al. 2017, data behind Fig. 2: same means to 0.01 dex, same counts to within 7 points per bin."""
        case = evalspec.load("galaxies/sparc-rar-binned").cases[0]
        published = np.log10(case["targets"]["g_obs_m_s2"])
        np.testing.assert_allclose(case["meta"]["recounted_mean_log_g_obs"], published, atol=0.012)
        difference = np.abs(np.array(case["meta"]["recounted_points"]) - np.array(case["meta"]["published_points"]))
        self.assertLessEqual(int(difference.max()), 7)
        self.assertLessEqual(abs(sum(case["meta"]["recounted_points"]) - sum(case["meta"]["published_points"])), 10)


class ErrorModel(unittest.TestCase):
    def test_covariance_is_positive_definite_and_has_the_modes(self):
        module = shared()
        values = module.adopted(Ctx())
        for name, row, table in module.galaxies(Ctx()):
            cov = module.covariance(row, table, values)
            self.assertTrue(np.all(np.linalg.eigvalsh(cov) > 0), name)
            modes = module.error_modes(row, table, values)
            rebuilt = np.diag(table[:, 2] ** 2) + sum(np.outer(f * table[:, 1], f * table[:, 1]) for f in modes.values())
            np.testing.assert_allclose(cov, rebuilt)

    def test_newtonian_response_of_the_mass_to_light_mode(self):
        """Scaling upsilon_disk by (1 + e) changes the Newtonian speed by the 'disk' mode per unit d ln(upsilon)."""
        module = shared()
        values = module.adopted(Ctx())
        name, row, table = next(item for item in module.galaxies(Ctx()) if item[0] == "NGC2403")
        base = module.baryonic_speed_squared(table, values)
        bumped = module.baryonic_speed_squared(table, dict(values, upsilon_disk=values["upsilon_disk"] * 1.001))
        response = 0.5 * (bumped - base) / base / 0.001
        mode = module.error_modes(row, table, values)["disk"] / (np.log(10.0) * values["upsilon_scatter_dex"])
        np.testing.assert_allclose(response, mode, rtol=2e-3)

    def test_conditional_covariance_is_smaller(self):
        evaluation = evalspec.load("galaxies/sparc-outer-from-inner")
        full = {case["id"]: case for case in evalspec.load("galaxies/sparc-rotation-curves").cases}
        for case in evaluation.cases[:20]:
            conditional = np.array(case["cov"]["v_circ_kms"])
            self.assertTrue(np.all(np.linalg.eigvalsh(conditional) > 0), case["id"])
            n_outer = conditional.shape[0]
            marginal = np.array(full[case["id"]]["cov"]["v_circ_kms"])[-n_outer:, -n_outer:]
            self.assertTrue(np.all(np.diag(conditional) <= np.diag(marginal) * (1 + 1e-9)), case["id"])
            self.assertEqual(len(case["calibration"]["targets"]["v_circ_kms"]) - n_outer in (0, 1), True)


if __name__ == "__main__":
    unittest.main()
