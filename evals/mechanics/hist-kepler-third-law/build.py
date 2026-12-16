"""Three systems from Book III of the Principia: the planets, Jupiter's satellites, Saturn's satellites.

A case is one system: the periods of its bodies go in, their distances from the centre are asked for
up to one common scale (the output is scored in logarithms with a free additive constant).  The
targets are the distances that Newton prints "from the observations"; the row he computed "from the
periodic times" is not used.  The error model is fixed in the README and built here from the printed
replicates only:

  planets             two astronomers (Kepler, Boulliau) for each of five planets; the relative error of
                      their mean is pooled over the five planets: root mean square of half the
                      relative difference.  The Earth (the unit of both tables) gets the same error.
  Jupiter satellites  four observers for each of four satellites; the relative standard deviation of
                      one observer is pooled over the four satellites, and the mean of four has half
                      of it.
  Saturn satellites   one observer (Cassini); one determination is given the pooled relative standard
                      deviation of one observer from the Jupiter table.
"""
import math

import yaml

SECONDS = (86400.0, 3600.0, 60.0, 1.0)
PLANETS = ("Saturn", "Jupiter", "Mars", "Earth", "Venus", "Mercury")       # the order of the printed table
# Questions with no measured answer: periods in days of bodies that do not exist.  Round numbers, not data.
OFF_GRID = [[1.0, 10.0, 100.0, 1000.0], [0.3, 2.5, 40.0], [50.0, 75.0, 500.0, 3000.0, 20000.0]]


def days(parts):
    return sum(part * unit for part, unit in zip(parts, SECONDS)) / 86400.0


def mean(values):
    return sum(values) / len(values)


def sample_sd(values):
    centre = mean(values)
    return math.sqrt(sum((value - centre) ** 2 for value in values) / (len(values) - 1))


def build(ctx):
    spec = yaml.safe_load(ctx.data("hist-principia/book3.yaml").read_text(encoding="utf-8"))
    typed = {entry["id"]: entry["value"] for entry in spec["numbers"]}

    # Planets: the mean of Kepler and Boulliau, error pooled over the five planets.
    kepler = typed["planet_distance_kepler_outer"] + typed["planet_distance_kepler_inner"]
    boulliau = typed["planet_distance_bullialdus_outer"] + typed["planet_distance_bullialdus_inner"]
    planet_target = [0.5 * (a + b) for a, b in zip(kepler, boulliau)]
    half_differences = [0.5 * abs(a - b) / target for a, b, target, name in zip(kepler, boulliau, planet_target, PLANETS) if name != "Earth"]
    planet_relative = math.sqrt(mean([value ** 2 for value in half_differences]))

    # Jupiter: the mean of the four observers, error pooled over the four satellites.
    observers = ["borelli", "townly", "cassini_telescope", "cassini_eclipses"]
    rows = [typed[f"jupiter_distance_{name}"] for name in observers]
    by_satellite = list(zip(*rows))
    jupiter_target = [mean(values) for values in by_satellite]
    single_relative = math.sqrt(mean([(sample_sd(values) / mean(values)) ** 2 for values in by_satellite]))
    jupiter_relative = single_relative / math.sqrt(len(observers))

    saturn_target = typed["saturn_distance_observed"]

    def case(name, periods, targets, relative, meta):
        return {"id": name,
                "inputs": {"periods_days": periods},
                "targets": {"distance": targets},
                "sigma": {"distance": [relative * target for target in targets]},
                "free_offset": {"distance": True},
                "meta": dict(meta, relative_sigma=relative)}

    cases = [
        case("planets-kepler-boulliau", typed["planet_periods_days"], planet_target, planet_relative,
             {"bodies": list(PLANETS), "unit": "1e-5 of the Earth's mean distance",
              "newton_from_periods": typed["planet_distance_from_periods_outer"] + typed["planet_distance_from_periods_inner"]}),
        case("jupiter-satellites", [days(typed[f"jupiter_period_{k}"]) for k in (1, 2, 3, 4)], jupiter_target, jupiter_relative,
             {"bodies": ["I", "II", "III", "IV"], "unit": "semi-diameters of Jupiter", "observers": observers,
              "single_observer_relative_sd": single_relative, "newton_from_periods": typed["jupiter_distance_from_periods"]}),
        case("saturn-satellites", [days(typed[f"saturn_period_{k}"]) for k in (1, 2, 3, 4, 5)], saturn_target, single_relative,
             {"bodies": ["1", "2", "3", "4", "5"], "unit": "semi-diameters of Saturn's ring", "observers": ["cassini"],
              "newton_from_periods": typed["saturn_distance_from_periods"]}),
    ]
    probes = [{"inputs": {"periods_days": periods}, "n": {"distance": len(periods)}} for periods in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
