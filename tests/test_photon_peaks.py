"""The peak-area reduction of evals/quantum/_photon_peaks.py on histograms made here (no measured file)."""
import importlib.util
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("photon_peaks", ROOT / "evals" / "quantum" / "_photon_peaks.py")
peaks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(peaks)


def synthetic(zero_height, side_height, first_side_height=None, periods=14):
    """One bin of counts at every k*T, k = -periods..periods, none elsewhere; the file ends one bin early as the real ones do."""
    times = list(range(-periods * peaks.PERIOD_PS, periods * peaks.PERIOD_PS, peaks.BIN_PS))
    counts = [0] * len(times)
    for k in range(-periods, periods):
        height = zero_height if k == 0 else (first_side_height if abs(k) == 1 and first_side_height is not None else side_height)
        counts[(k + periods) * peaks.PERIOD_BINS] = height
    return times, counts


def test_windows_are_whole_periods_and_cover_only_complete_peaks():
    times, counts = synthetic(7, 1000)
    areas = peaks.peak_areas(times, counts)
    assert sorted(areas) == list(range(-13, 14))          # the half windows at the two ends are dropped
    assert areas[0] == 7 and all(areas[k] == 1000 for k in areas if k != 0)


def test_a_count_half_a_period_away_belongs_to_one_window_only():
    times, counts = synthetic(0, 0)
    counts[times.index(peaks.PERIOD_PS // 2)] = 5           # t = +T/2 is the first bin of peak 1
    counts[times.index(peaks.PERIOD_PS // 2 - peaks.BIN_PS)] = 3
    areas = peaks.peak_areas(times, counts)
    assert areas[0] == 3 and areas[1] == 5 and sum(areas.values()) == 8


def test_ratio_and_poisson_error():
    times, counts = synthetic(50, 1000)
    out = peaks.zero_delay_ratio(peaks.peak_areas(times, counts), first_reference=1, allowance=0.0)
    assert out["reference_peaks"] == 26
    assert math.isclose(out["ratio"], 0.05)
    assert math.isclose(out["sigma"], 0.05 * math.sqrt(1 / 50 + 1 / 26000))
    assert out["sigma_reference_spread"] == 0.0


def test_first_reference_leaves_out_the_neighbouring_peaks():
    times, counts = synthetic(100, 1000, first_side_height=750)
    areas = peaks.peak_areas(times, counts)
    far = peaks.zero_delay_ratio(areas, first_reference=2, allowance=0.05)
    assert far["reference_peaks"] == 24 and math.isclose(far["ratio"], 0.1)
    assert far["sigma"] >= 0.05
    near = peaks.zero_delay_ratio(areas, first_reference=1, allowance=0.0)
    assert near["ratio"] > 0.1 and near["sigma_reference_spread"] > 0.0


def test_reader_refuses_a_file_with_other_bins(tmp_path):
    path = tmp_path / "h.txt"
    path.write_text('"Time differences (ps)"\t"Counts per bin"\n0\t1\n100\t2\n', encoding="utf-8")
    try:
        peaks.read_histogram(path)
    except AssertionError:
        return
    raise AssertionError("a 100 ps file was accepted")
