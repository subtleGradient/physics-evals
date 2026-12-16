"""Two cases: the interferometer experiments of 1887 and of 1905-06 (reported 1907), as their authors summed them up.

Both papers give the displacement of the fringes expected for a stationary ether and rigid arms
when the apparatus is turned through a right angle, and say by what fraction of it the observed
displacement is "probably" bounded.  In the convention of the Lorentz pack the stationary ether
has [c2(perp) - c2(par)]/c = A (v/c)^2 with A = 1/2, so

    A(observed) = (1/2) (observed displacement / expected displacement) = 0 +- (1/2)/N,

N being the "probably less than one part in N" of each paper, read as one standard deviation.
The speed is the Earth's orbital speed as the 1887 paper takes it, v/V = 1e-4.
"""
import math

HANDLE = 1.0          # matter_to_light_speed_ratio in the real world
RIGID_ETHER_A = 0.5


def build(ctx):
    shared = ctx.pack_module()
    data = shared.load(ctx, "ether_drift_interferometers")
    light_speed_kms = shared.codata(ctx)["speed of light in vacuum"][0] / 1000.0
    beta2 = data["michelson_morley_1887"]["speed_ratio_squared"]["value"]
    speed = math.sqrt(beta2) * light_speed_kms
    cases = []
    for key, identifier in (("michelson_morley_1887", "michelson-morley-1887"), ("morley_miller_1907", "morley-miller-1907")):
        entry = data[key]
        sigma_a = RIGID_ETHER_A / entry["observed_bound"]["probably_less_than_one_part_in"]
        cases.append({
            "id": identifier,
            "inputs": {"frame": "sun", "lab_speed_kms": round(speed, 6), "cavity": "vacuum", "matter_to_light_speed_ratio": HANDLE,
                       "expected_rigid_ether_fringes": entry["expected_fringes"]["value"]},
            "targets": {"dc_over_c_sun": 0.0},
            "sigma": {"dc_over_c_sun": sigma_a * beta2},
            "meta": {"A": 0.0, "sigma_A": sigma_a, "rigid_ether_z": RIGID_ETHER_A / sigma_a,
                     "sigma_fringes": entry["expected_fringes"]["value"] / entry["observed_bound"]["probably_less_than_one_part_in"],
                     "null_response": beta2, "cite": entry["cite"]},
        })
    return {"cases": cases}
