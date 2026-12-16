"""Checks of the typed table behind cross/big-g-matter-wave, against numbers the source itself prints.

    python3 -m unittest discover -s evals/cross/tests
"""
import importlib.util
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


build = load(ROOT / "evals" / "cross" / "big-g-matter-wave" / "build.py", "big_g_build")
DATA = yaml.safe_load((ROOT / "data" / "big-g" / "g_measurements.yaml").read_text(encoding="utf-8"))


class TypedTable(unittest.TestCase):
    def test_row_counts(self):
        table = DATA["table_ii"]
        self.assertEqual(len(table["rows"]), 21)
        self.assertEqual(len(build.independent_rows(table)), 17)

    def test_printed_straight_line_fit_is_reproduced(self):
        """Table III of the source: a constant fitted to the 17 independent values gives 6.67413, chi2 335, 16 dof."""
        rows = build.independent_rows(DATA["table_ii"])
        mean, _, chi2 = build.weighted_mean([row[1] for row in rows], [row[2] for row in rows])
        printed = DATA["table_ii"]["table_iii_straight_line"]
        self.assertEqual(len(rows) - 1, printed["ndf"])
        self.assertAlmostEqual(mean, printed["g_mean"], delta=0.00001)
        self.assertAlmostEqual(chi2, printed["chi2"], delta=2.0)

    def test_two_sources_agree_on_the_atom_value(self):
        lens = [row for row in DATA["table_ii"]["rows"] if row[0] == "LENS-14"][0]
        self.assertEqual(lens[1], DATA["atom_interferometer"]["g"])
        self.assertEqual(lens[2], DATA["atom_interferometer"]["sigma_total"])

    def test_stat_and_syst_add_to_total(self):
        atoms = DATA["atom_interferometer"]
        self.assertAlmostEqual((atoms["sigma_stat"] ** 2 + atoms["sigma_syst"] ** 2) ** 0.5, atoms["sigma_total"], delta=0.00002)

    def test_floor_is_of_the_size_of_the_scatter(self):
        mean, mean_error, tau, count = build.reference(DATA)
        self.assertEqual(count, 16)
        self.assertTrue(6.673 < mean < 6.675)
        self.assertTrue(0.0003 < tau < 0.003)
        self.assertTrue(mean_error < tau)


if __name__ == "__main__":
    unittest.main()
