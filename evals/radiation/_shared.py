"""Shared reduction for the radiation pack: from a raw pulse-height spectrum to the
position of a peak or of a Compton edge.

Everything here was fixed before any theory was run (see the pack README).  No number
in this file is a measured energy: line energies are read from the vendored IAEA
tables, spectra from the vendored becquerel sample files.
"""
import csv
import math
import warnings

import numpy as np
from scipy.optimize import OptimizeWarning, curve_fit
from scipy.special import erfc

warnings.simplefilter("ignore", OptimizeWarning)   # a fit whose covariance cannot be estimated is rejected by its caller

SPECTRA = {
    "mendocino-kelp": "becquerel-samples/Mendocino_07-10-13_Acq-10-10-13.Spe",
    "cave-background": "becquerel-samples/cave_background_2017.spe",
    "half-moon-bay": "becquerel-samples/half_moon_bay_2014.spe",
    "alcatraz": "becquerel-samples/Alcatraz14.spe",
}

# Lines used for the energy scale: (IAEA file stem, integer label).  The energy is the
# entry of that file nearest to the label; the label only selects the row.
CALIBRATION_LINES = [
    ("212pb", 239), ("214pb", 352), ("208tl", 583), ("214bi", 609), ("228ac", 911),
    ("214bi", 1120), ("40k", 1461), ("214bi", 1765), ("214bi", 2204), ("208tl", 2614),
]
# Nuclides whose listed gamma lines count as "assigned" when the spectrum is searched for
# unassigned peaks (natural chains present in the IAEA upload, potassium, and the two
# man-made lines seen in the kelp sample).
ASSIGNABLE = ["40k", "208tl", "212pb", "214bi", "214pb", "228ac", "226ra", "235u", "238u", "232th", "137cs", "60co"]


def read_spe(path):
    """Counts per channel and the (a, b, c) energy calibration stored in the file."""
    lines = path.read_text(errors="replace").splitlines()
    start = lines.index("$DATA:")
    first, last = (int(v) for v in lines[start + 1].split())
    count = last - first + 1
    counts = np.array([float(v) for v in lines[start + 2:start + 2 + count]])
    stored = [0.0, 1.0, 0.0]
    if "$MCA_CAL:" in lines:
        at = lines.index("$MCA_CAL:")
        stored = [float(v) for v in lines[at + 2].split()[:3]]
    return counts, stored


def gamma_lines(ctx, stem):
    """[(energy_kev, uncertainty_kev or None, intensity_percent or None)] of one IAEA gamma file."""
    out = []
    with open(ctx.data(f"iaea-gamma-decay/decay_radiation_gamma/{stem}_gamma.csv"), newline="") as handle:
        for row in csv.DictReader(handle):
            if not row["energy"] or not row["unc_en"]:
                continue      # rows without an uncertainty are nominal entries (annihilation radiation), not measured lines
            out.append((float(row["energy"]),
                        float(row["unc_en"]) if row["unc_en"] else None,
                        float(row["intensity"]) if row["intensity"] else None))
    return out


def line_energy(ctx, stem, label):
    return min(gamma_lines(ctx, stem), key=lambda line: abs(line[0] - label))


def channel_of(stored, energy):
    a, b, c = stored
    if abs(c) < 1e-14:
        return (energy - a) / b
    return (-b + math.sqrt(b * b - 4.0 * c * (a - energy))) / (2.0 * c)


def fit_gaussians(counts, centres, half_width):
    """Gaussians on a straight line, Poisson weights.  centres: starting channels.
    Returns [(centre, centre_error, width, area, height_over_error)] or None."""
    lo = int(round(min(centres) - half_width))
    hi = int(round(max(centres) + half_width)) + 1
    x = np.arange(lo, hi, dtype=float)
    data = counts[lo:hi]
    middle = 0.5 * (lo + hi)
    number = len(centres)

    def model(x, a, b, *p):
        y = a + b * (x - middle)
        for k in range(number):
            y = y + p[3 * k] * np.exp(-0.5 * ((x - p[3 * k + 1]) / p[3 * k + 2]) ** 2)
        return y

    floor = float(np.median(data))
    start = [floor, 0.0]
    for centre in centres:
        start += [max(float(counts[int(round(centre))]) - floor, 1.0), float(centre), max(half_width / 6.0, 1.2)]
    try:
        best, cov = curve_fit(model, x, data, start, sigma=np.sqrt(data + 1.0), absolute_sigma=True, maxfev=20000)
    except (RuntimeError, ValueError):
        return None
    errors = np.sqrt(np.diag(cov))
    out = []
    for k in range(number):
        height, centre, width = best[2 + 3 * k:5 + 3 * k]
        out.append((float(centre), float(errors[3 + 3 * k]), abs(float(width)),
                    float(height * abs(width) * math.sqrt(2.0 * math.pi)), float(height / errors[2 + 3 * k])))
    return out


def peak_window(stored, energy):
    """Half-width of a peak fit in channels: 6 keV at low energy, growing with the resolution."""
    return max(6.0, 6.0 / stored[1] * (1.0 + energy / 1500.0))


def energy_scale(ctx, counts, stored):
    """Quadratic channel -> keV fitted to the calibration lines found in this spectrum.
    Returns (coefficients, rms residual in keV, [(label, evaluated, residual)])."""
    points = []
    for stem, label in CALIBRATION_LINES:
        energy = line_energy(ctx, stem, label)[0]
        guess = channel_of(stored, energy)
        if guess > len(counts) - 30:
            continue
        fit = fit_gaussians(counts, [guess], peak_window(stored, energy))
        if fit is None:
            continue
        centre, error, width, area, significance = fit[0]
        if significance > 8.0 and abs(centre - guess) * stored[1] < 4.0:
            points.append((centre, energy, f"{stem}-{label}"))
    if len(points) < 5:
        return None
    channels = np.array([p[0] for p in points])
    energies = np.array([p[1] for p in points])
    coefficients = np.polyfit(channels, energies, 2)
    residuals = energies - np.polyval(coefficients, channels)
    rms = float(np.sqrt(np.sum(residuals ** 2) / (len(points) - 3)))
    return coefficients, rms, [(p[2], p[1], float(r)) for p, r in zip(points, residuals)]


def load(ctx, name):
    """(counts, energy of each channel in keV, stored calibration, scale rms, scale table)."""
    counts, stored = read_spe(ctx.data(SPECTRA[name]))
    scale = energy_scale(ctx, counts, stored)
    if scale is None:
        return None
    coefficients, rms, table = scale
    energies = np.polyval(coefficients, np.arange(len(counts), dtype=float))
    return {"counts": counts, "energy": energies, "stored": stored, "scale_rms_kev": rms, "scale": table,
            "kev_per_channel": float(energies[len(energies) // 2 + 1] - energies[len(energies) // 2])}


def find_peaks(spectrum, lo_kev, hi_kev, threshold=4.0):
    """Blind peak search between two energies: local maxima of the spectrum smoothed over
    1.5 keV that stand more than 'threshold' standard deviations above the local median.
    Returns starting channels."""
    counts, energy = spectrum["counts"], spectrum["energy"]
    width = max(1, int(round(1.5 / spectrum["kev_per_channel"])))
    kernel = np.ones(width) / width
    smooth = np.convolve(counts, kernel, mode="same")
    span = max(5, int(round(20.0 / spectrum["kev_per_channel"])))
    found = []
    indices = np.where((energy > lo_kev) & (energy < hi_kev))[0]
    for i in indices:
        if smooth[i] < smooth[i - 1] or smooth[i] <= smooth[i + 1]:
            continue
        local = np.median(counts[max(0, i - span):i + span])
        if (smooth[i] - local) / math.sqrt(max(local, 1.0) / width) > threshold:
            if found and (i - found[-1]) * spectrum["kev_per_channel"] < 2.0:
                if smooth[i] > smooth[found[-1]]:
                    found[-1] = int(i)
                continue
            found.append(int(i))
    return found


def measure_peaks(spectrum, lo_kev, hi_kev):
    """Fit every peak found in the window; neighbours closer than 6 keV are fitted together.
    Returns [(energy_kev, statistical_error_kev, width_kev, area, significance)]."""
    starts = find_peaks(spectrum, lo_kev, hi_kev)
    per_channel = spectrum["kev_per_channel"]
    groups = []
    for channel in starts:
        if groups and (channel - groups[-1][-1]) * per_channel < 6.0:
            groups[-1].append(channel)
        else:
            groups.append([channel])
    out = []
    for group in groups:
        fit = fit_gaussians(spectrum["counts"], group, max(4.0, 4.5 / per_channel))
        if fit is None:
            continue
        for centre, error, width, area, significance in fit:
            if not (0 <= centre < len(spectrum["counts"]) - 1) or not math.isfinite(error):
                continue
            energy = float(np.interp(centre, np.arange(len(spectrum["energy"])), spectrum["energy"]))
            out.append((energy, error * per_channel, width * per_channel, area, significance))
    return out


def refit_single(spectrum, energy_kev, half_kev):
    """One Gaussian on a straight line, fitted in +-half_kev around an energy.
    Returns (energy_kev, statistical_error_kev, width_kev, area, significance) or None."""
    channel = float(np.interp(energy_kev, spectrum["energy"], np.arange(len(spectrum["energy"]))))
    per_channel = spectrum["kev_per_channel"]
    fit = fit_gaussians(spectrum["counts"], [channel], half_kev / per_channel)
    if fit is None:
        return None
    centre, error, width, area, significance = fit[0]
    energy = float(np.interp(centre, np.arange(len(spectrum["energy"])), spectrum["energy"]))
    return energy, error * per_channel, width * per_channel, area, significance


def assigned_lines(ctx, min_intensity=0.1):
    """Gamma lines of the nuclides in ASSIGNABLE with at least 'min_intensity' photons per 100 decays:
    [(energy_kev, file stem, intensity)]."""
    lines = []
    for stem in ASSIGNABLE:
        for energy, _, intensity in gamma_lines(ctx, stem):
            if intensity is not None and intensity >= min_intensity:
                lines.append((energy, stem, intensity))
    return lines


def contamination(ctx, spectrum, peak_energy, peak_area, reach_kev=3.5, resolved_kev=1.0, reference_min_intensity=3.0):
    """Listed lines within 'reach_kev' of a measured peak that the peak search did not resolve.
    For each, the expected area is that of a reference line of the same nuclide found in this
    spectrum, times the ratio of the tabulated intensities (no efficiency correction).  The
    reference is the found line of that nuclide nearest in energy among those with at least
    'reference_min_intensity' photons per 100 decays and no such line of another nuclide within 1.5 keV.
    Returns (bound on the centroid shift in keV, total expected fraction of the peak,
    [(line energy, nuclide, expected fraction of the peak)])."""
    found = all_peaks(spectrum)
    lines = assigned_lines(ctx)
    strong = [line for line in lines if line[2] >= reference_min_intensity]
    shift, total, notes = 0.0, 0.0, []
    for energy, stem, intensity in lines:
        if abs(energy - peak_energy) > reach_kev:
            continue
        if any(abs(energy - other[0]) < resolved_kev and abs(other[0] - peak_energy) > resolved_kev for other in found):
            continue      # found as a peak of its own and fitted together with the target
        reference = None
        for other_energy, other_stem, other_intensity in strong:
            if other_stem != stem or other_energy == energy:
                continue
            if any(line[1] != stem and abs(line[0] - other_energy) < 1.5 for line in strong):
                continue
            match = [p for p in found if abs(p[0] - other_energy) < 0.5 and p[4] > 5.0]
            if match and (reference is None or abs(other_energy - energy) < abs(reference[0] - energy)):
                reference = (other_energy, other_intensity, match[0][3])
        if reference is None:
            continue      # the nuclide is not seen in this spectrum
        fraction = reference[2] * intensity / reference[1] / max(peak_area, 1.0)
        shift += fraction * abs(energy - peak_energy)
        total += fraction
        notes.append((energy, stem, round(fraction, 3)))
    return shift, total, notes


def all_peaks(spectrum):
    """Every peak of the spectrum above 60 keV, found and fitted once."""
    if "peaks" not in spectrum:
        energy = spectrum["energy"]
        spectrum["peaks"] = measure_peaks(spectrum, max(60.0, float(energy[10])), float(energy[-10]))
    return spectrum["peaks"]


def stack(spectra, lo_kev, hi_kev, bin_kev=1.0):
    """Sum of several spectra on a common grid of 'bin_kev', each on its own energy scale.
    Counts are shared out between bins in proportion to the overlap (no smoothing)."""
    edges = np.arange(lo_kev, hi_kev + bin_kev, bin_kev)
    total = np.zeros(len(edges) - 1)
    for spectrum in spectra:
        energy, counts = spectrum["energy"], spectrum["counts"]
        step = np.gradient(energy)
        lower = energy - 0.5 * step
        cumulative = np.concatenate([[0.0], np.cumsum(counts)])
        bounds = np.concatenate([lower, [energy[-1] + 0.5 * step[-1]]])
        total += np.diff(np.interp(edges, bounds, cumulative))
    return {"counts": total, "energy": 0.5 * (edges[:-1] + edges[1:]), "kev_per_channel": bin_kev,
            "scale_rms_kev": max(s["scale_rms_kev"] for s in spectra)}


def fit_edge(spectrum, centre_kev, half_kev=45.0, min_width_kev=1.0):
    """A smeared downward step between two straight lines, fitted to the raw counts:

        f(E) = (aL + bL x) * U(x) + (aR + bR x) * (1 - U(x)),   x = E - E_edge,
        U(x) = erfc(x / (sqrt 2 s)) / 2.

    Channels within 3.5 fitted widths of a peak found by the blind search are left out.
    Poisson errors.  The width s is bounded below by 'min_width_kev' (a step cannot be
    sharper than the detector resolution) and above by 20 keV.

    Returns edge, width, drop (aL - aR, counts per channel) with errors, and what was masked."""
    counts, energy = spectrum["counts"], spectrum["energy"]
    lo, hi = centre_kev - half_kev, centre_kev + half_kev
    mask = (energy > lo) & (energy < hi)
    inside = []
    for peak_energy, _, peak_width, _, significance in all_peaks(spectrum):
        if lo - 5.0 < peak_energy < hi + 5.0:
            mask &= np.abs(energy - peak_energy) > 3.5 * min(max(peak_width, 0.5), 2.0)
            inside.append(round(peak_energy, 2))
    x, data = energy[mask], counts[mask]
    if len(x) < 30:
        return None
    sigma = np.sqrt(np.maximum(data, 1.0))

    def model(e, a_left, b_left, a_right, b_right, edge, width):
        upper = 0.5 * erfc((e - edge) / (math.sqrt(2.0) * width))
        return (a_left + b_left * (e - edge)) * upper + (a_right + b_right * (e - edge)) * (1.0 - upper)

    third = max(len(data) // 3, 1)
    left, right = float(np.median(data[:third])), float(np.median(data[-third:]))
    start = [max(left, 1e-3), 0.0, max(right, 1e-3), 0.0, centre_kev, 4.0]
    try:
        best, cov = curve_fit(model, x, data, start, sigma=sigma, absolute_sigma=True, maxfev=40000,
                              bounds=([0.0, -np.inf, 0.0, -np.inf, lo, min_width_kev],
                                      [np.inf, np.inf, np.inf, np.inf, hi, 20.0]))
    except (RuntimeError, ValueError):
        return None
    errors = np.sqrt(np.abs(np.diag(cov)))
    drop = best[0] - best[2]
    drop_error = math.sqrt(abs(cov[0, 0] + cov[2, 2] - 2.0 * cov[0, 2]))
    residual = (data - model(x, *best)) / sigma
    return {"edge": float(best[4]), "edge_error": float(errors[4]), "width": float(best[5]),
            "width_error": float(errors[5]), "drop": float(drop), "drop_error": float(drop_error),
            "chi2_per_dof": float(np.sum(residual ** 2) / max(len(x) - len(best), 1)),
            "peaks_masked": inside}


def scan_steps(spectrum, lo_kev, hi_kev, half_kev=45.0, step_kev=5.0):
    """Blind scan: the edge fit started at every 'step_kev' between two energies.
    Returns [(fitted edge, drop / its error, width)], most significant first."""
    out = []
    for centre in np.arange(lo_kev, hi_kev, step_kev):
        fit = fit_edge(spectrum, float(centre), half_kev)
        if fit and fit["drop_error"] > 0 and math.isfinite(fit["drop_error"]):
            out.append((fit["edge"], fit["drop"] / fit["drop_error"], fit["width"]))
    return sorted(out, key=lambda row: -row[1])
