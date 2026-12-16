"""Checks of the status quo's quantum Hall module: the integers it computes, with no measured number.

    python3 -m unittest discover -s evals/electromagnetism/tests
"""
import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python"))


def load(path, name):
    import pe_theory
    pe_theory._REGISTRY.clear()          # two theories answer the same observable; each is loaded on its own
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


hall = load(ROOT / "theories" / "status-quo" / "modules" / "quantum_hall.py", "quantum_hall")
classical = load(ROOT / "theories" / "classical-carrier-hall" / "modules" / "hall.py", "classical_hall")


class ChernNumbers(unittest.TestCase):
    def test_link_variable_sum_is_an_integer(self):
        """The computed invariant is an integer to rounding error, before it is rounded."""
        for lattice, filled in (("square", 1), ("square", 2), ("brick", 2 * hall.BRICK_FLUX_DENOMINATOR + 2)):
            value = hall.chern_number(lattice, filled)
            self.assertAlmostEqual(value, round(value), delta=1e-9)

    def test_parabolic_band_steps(self):
        self.assertEqual([hall.hall_conductance("GaAs/AlGaAs heterostructure", index) for index in (1, 2, 3, 4, 6)], [1, 2, 3, 4, 6])

    def test_graphene_steps(self):
        """The zero level gives 2 and the next step is 6: the half-integer sequence, from the honeycomb lattice."""
        self.assertEqual([hall.hall_conductance("epitaxial graphene on SiC", index) for index in (2, 6)], [2, 6])

    def test_particle_hole_symmetry_of_the_honeycomb(self):
        q = hall.BRICK_FLUX_DENOMINATOR
        self.assertEqual(round(hall.chern_number("brick", 2 * q - 2)), -round(hall.chern_number("brick", 2 * q + 2)))

    def test_equal_steps_equal_resistance(self):
        a = hall.step_resistance("GaAs/AlGaAs heterostructure", 2.0)
        b = hall.step_resistance("epitaxial graphene on SiC", 2.0)
        self.assertEqual(a, b)
        self.assertEqual(a, 0.5)


class ClassicalCarriers(unittest.TestCase):
    def test_proportional_to_field_over_density(self):
        self.assertAlmostEqual(classical.hall_resistance_times_charge(14.0, 4.6e15) / classical.hall_resistance_times_charge(7.0, 9.2e15), 4.0)


if __name__ == "__main__":
    unittest.main()
