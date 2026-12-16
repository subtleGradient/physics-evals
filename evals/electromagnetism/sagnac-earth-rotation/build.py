"""One case: the mean beat frequency of the GINGERINO ring laser over 70 days of 2019.

Target: the mean of the Sagnac frequency as measured (the legend of Fig. 2a), before the regression
that is calibrated against the expected Earth-rotation signal.  Error: the paper's statement that
the orientation of the ring is known to about 1 mrad, turned into a frequency with the geometric
derivative d f / d latitude = S Omega cos(latitude) (the same for every theory in which the beat
is proportional to the rotation through the ring).
The Earth's rotation rate is the constant of astropy.coordinates.earth (sidereal, rad/s).
"""
import math

from astropy.coordinates import earth


def build(ctx):
    data = ctx.pack_module().load(ctx, "gingerino_2020")
    scale = data["scale_factor"]["value"] * 10.0 ** data["scale_factor"]["exponent"]
    latitude = data["latitude_rad"]["value"]
    rotation = earth.OMEGA_EARTH.to_value("1/s")            # astropy gives the angular rate in 1/s, meaning rad/s
    milliradian = 1.0e-3
    sigma = scale * rotation * math.cos(latitude) * data["orientation_offset_mrad"]["value"] * milliradian
    means = data["mean_frequencies_hz"]
    return {"cases": [{
        "id": "gingerino-2019",
        "inputs": {"ring_scale_factor_hz_per_rad_s": scale, "latitude_rad": latitude, "earth_rotation_rate_rad_s": rotation},
        "targets": {"beat_frequency_hz": means["sagnac_raw"]["hz"]},
        "sigma": {"beat_frequency_hz": sigma},
        "meta": {"ring_side_m": data["ring"]["side_m"], "after_laser_systematics_hz": means["laser_systematics_subtracted"]["hz"],
                 "after_regression_hz": means["geodetic"]["hz"], "latitude_from_analysis_rad": data["latitude_from_analysis_rad"]["value"],
                 "horizontal_ring_expectation_hz": scale * rotation * math.sin(latitude)},
    }]}
