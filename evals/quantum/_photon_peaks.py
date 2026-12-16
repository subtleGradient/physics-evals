"""Coincidence histograms of a pulsed source: peak areas and their ratios.

Nothing here knows a theory.  The rule was written down, and sent to the reviewer, before any window of
the real files was summed (docs/session3/pk-hom.md):

  * the histogram has one bin per 50 ps and one coincidence peak per repetition period;
  * PERIOD_BINS = 250 (12.5 ns), read off the spacing of the peaks in the files themselves;
  * the window of peak k is the PERIOD_BINS bins centred on k periods: the whole period, no gap between
    windows, no background subtracted.  Tails of the neighbouring peaks and accidental coincidences stay
    in the zero-delay window and can only raise the ratio;
  * ratio = A_0 / mean(A_k over the reference peaks), the reference peaks being every whole window the
    file contains with |k| >= first_reference;
  * sigma^2 = Poisson^2 + (ratio x rms spread of the reference areas / their mean)^2 + allowance^2.
"""
import math

BIN_PS = 50
PERIOD_BINS = 250
PERIOD_PS = BIN_PS * PERIOD_BINS


def read_histogram(path):
    """(times in ps, counts) of a two-column text file with one header line."""
    times, counts = [], []
    with open(path, encoding="utf-8") as handle:
        header = handle.readline()
        assert "Time differences (ps)" in header and "Counts per bin" in header, header
        for line in handle:
            if not line.strip():
                continue
            t, c = line.split()
            times.append(int(round(float(t))))
            counts.append(int(round(float(c))))
    steps = {b - a for a, b in zip(times, times[1:])}
    assert steps == {BIN_PS}, f"bins are not {BIN_PS} ps apart: {sorted(steps)[:5]}"
    return times, counts


def peak_areas(times, counts):
    """{k: raw counts in the window of peak k} for every k whose whole window lies inside the file.
    The window of peak k holds the bins with k*T - T/2 <= t < k*T + T/2."""
    first, last = times[0], times[-1]
    half = PERIOD_PS // 2
    k_lo = math.ceil((first + half) / PERIOD_PS)
    k_hi = math.floor((last + BIN_PS - half) / PERIOD_PS)
    areas = {}
    for k in range(k_lo, k_hi + 1):
        start = (k * PERIOD_PS - half - first) // BIN_PS
        window = counts[start:start + PERIOD_BINS]
        assert len(window) == PERIOD_BINS and times[start] == k * PERIOD_PS - half
        areas[k] = int(sum(window))
    return areas


def zero_delay_ratio(areas, first_reference, allowance):
    """The ratio of the zero-delay area to the mean reference area, with the parts of its error."""
    reference = [a for k, a in sorted(areas.items()) if abs(k) >= first_reference]
    n = len(reference)
    total = sum(reference)
    mean = total / n
    ratio = areas[0] / mean
    poisson = ratio * math.sqrt(1.0 / max(areas[0], 1) + 1.0 / total)
    rms = math.sqrt(sum((a - mean) ** 2 for a in reference) / (n - 1)) / mean
    spread = ratio * rms
    return {"ratio": ratio, "sigma": math.sqrt(poisson ** 2 + spread ** 2 + allowance ** 2),
            "sigma_poisson": poisson, "sigma_reference_spread": spread, "allowance": allowance,
            "zero_delay_counts": areas[0], "reference_mean_counts": mean, "reference_peaks": n,
            "reference_rms_fraction": rms}
