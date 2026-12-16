"""The shares of the energy budget typed into claims blocks must follow from the rows' declared parameters.

docs/session3/claims_table.py recomputes them (dark energy = 1 - Omega_m and so on) each time it writes
docs/CLAIMS.md; this test runs the same recomputation, so a share typed before a fitted parameter changed fails
the suite and not only the next person who reads the table."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def claims_table():
    spec = importlib.util.spec_from_file_location("claims_table", ROOT / "docs" / "session3" / "claims_table.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TypedShares(unittest.TestCase):
    def test_every_typed_share_follows_from_the_declared_parameters(self):
        self.assertEqual(claims_table().stale_shares(), [],
                         "correct share_of_energy_budget in these manifests, then run python3 docs/session3/claims_table.py")

    def test_a_wrong_or_missing_share_is_caught(self):
        module = claims_table()
        fresh = module.recomputed_shares("lambda-cdm")          # dark energy, cold dark matter
        self.assertEqual(len(fresh), 2)
        self.assertTrue(module.agrees([round(share, 3) for share in fresh], fresh))
        self.assertFalse(module.agrees([round(fresh[0], 3) + 0.002, round(fresh[1], 3)], fresh))
        self.assertFalse(module.agrees([round(fresh[0], 3)], fresh))


if __name__ == "__main__":
    unittest.main()
