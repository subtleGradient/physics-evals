"""Features of measured gamma-ray spectra: escape peaks, the annihilation line, Compton edges.

Five pulse-height spectra taken with germanium detectors (sample files of the 'becquerel'
package) are reduced here, from the raw channel counts, by a procedure fixed in README.md
before any theory was run:

1. Energy scale.  Each spectrum is calibrated on FULL-ENERGY peaks only: lines of 40K, the
   thorium and radium chains (and 152Eu, 60Co for the activated sample) whose energies are the
   evaluated ones of the IAEA tables.  Centroids from a Gaussian on a straight background;
   channel -> energy is a weighted quadratic.  The calibration stored in the file by the
   vendor's program is used only to tell which peak is which line.  No escape peak, no
   annihilation line and no Compton edge enters the calibration.
2. Peaks (single escape, double escape, annihilation).  The most significant bump within
   15 keV of the place where an electron rest energy of 511 keV would put it is fitted with a
   free Gaussian on a straight background; listed gamma lines that fall in the fit window are
   fitted along with it at their calibrated positions.  A peak is kept if its area is five
   standard deviations from zero.
3. Compton edges.  Between 300 and 150 keV below the full-energy peak the steepest descent
   of the peak-cleaned, smoothed spectrum is taken as a first guess; then a smeared step on a
   straight line is fitted to the raw counts within 50 keV of it, peaks masked.  An edge is
   kept if its height is five standard deviations from zero.

Errors: README.md, "Error model".  Run  python3 build.py  for the table of everything found.
"""
import csv
import math
from pathlib import Path

import numpy as np
from scipy.ndimage import median_filter, uniform_filter1d
from scipy.optimize import curve_fit
from scipy.special import erfc

SPECTRA_DIR = "01_becquerel-gamma-spectra-hpge-nai/becquerel/tests"
IAEA_DIR = "06_iaea-gamma-decay-data/decay_radiation_gamma"

NATURAL = ("40k", "208tl", "212pb", "214pb", "214bi", "228ac", "226ra", "235u", "137cs", "60co")
# Calibration lines: (IAEA file, a label energy in keV used only to pick the row of that file).
NATURAL_LINES = (("212pb", 238.6), ("214pb", 295.2), ("214pb", 351.9), ("208tl", 583.2), ("214bi", 609.3),
                 ("228ac", 911.2), ("214bi", 1120.3), ("40k", 1460.8), ("214bi", 1764.5), ("214bi", 2204.1),
                 ("208tl", 2614.5))
ACTIVATED_LINES = (("152eu", 121.8), ("152eu", 244.7), ("152eu", 344.3), ("152eu", 778.9), ("152eu", 1112.1),
                   ("60co", 1173.2), ("60co", 1332.5), ("152eu", 1408.0), ("40k", 1460.8), ("208tl", 2614.5))

SPECTRA = {
    "kelp": {"file": "samples/Mendocino_07-10-13_Acq-10-10-13.Spe", "detector": "HPGe, ORTEC PopTop, lead cave",
             "what": "kelp in a Marinelli beaker", "lines": NATURAL_LINES, "nuclides": NATURAL,
             "parents": (("40k", 1460.8), ("208tl", 2614.5))},
    "cave-background": {"file": "samples/1110C NAA cave background May 2017.spe", "detector": "HPGe, ORTEC PopTop, lead cave",
                        "what": "background of the lead cave", "lines": NATURAL_LINES, "nuclides": NATURAL,
                        "parents": (("40k", 1460.8), ("208tl", 2614.5))},
    "half-moon-bay": {"file": "samples_converted/01122014152731-GT01122014182338-GA37.4963000N-GO122.4633000W.spe",
                      "detector": "HPGe, Canberra Falcon 5000, in the open", "what": "beach at Half Moon Bay",
                      "lines": NATURAL_LINES, "nuclides": NATURAL, "parents": (("40k", 1460.8), ("208tl", 2614.5))},
    "alcatraz": {"file": "samples_converted/Alcatraz14.spe", "detector": "HPGe, ORTEC Trans-SPEC-DX100T, in the open",
                 "what": "Alcatraz Island", "lines": NATURAL_LINES, "nuclides": NATURAL,
                 "parents": (("40k", 1460.8), ("208tl", 2614.5))},
    "pottery": {"file": "samples/1110C NAA cave pottery.Spe", "detector": "HPGe, ORTEC PopTop, lead cave",
                "what": "neutron-activated pottery fragment", "lines": ACTIVATED_LINES,
                "nuclides": NATURAL + ("152eu", "154eu", "134cs"),
                "parents": ()},     # annihilation line only: see README, "The activated sample"
}

PEAK_SEARCH_KEV = 15.0          # half-width of the search for escape and annihilation peaks
REST_ENERGY_GUESS_KEV = 511.0   # centre of that search only; never a target (see README, "What the search assumes")
PEAK_WINDOW_KEV = 8.0           # half-width of a peak fit
EDGE_SEARCH_BELOW_KEV = (300.0, 150.0)
EDGE_WINDOW_KEV = 50.0
EDGE_WINDOW_VARIANTS_KEV = (35.0, 65.0)
ONSET_WINDOW_KEV = 20.0         # the backscatter onset sits among closer structures: a narrower fit
ONSET_WINDOW_VARIANTS_KEV = (14.0, 26.0)
DOMINANCE = 10.0                # edges are searched only for a line ten times stronger than any other above 500 keV
MIN_SIGNIFICANCE = 5.0
MAX_HIDDEN_SHARE = 0.10         # an annihilation peak with more than this share of a hidden listed line is dropped
NEIGHBOUR_MIN_INTENSITY = 0.1   # per 100 decays: listed lines fitted along with a feature peak
DEBUG = False
PAIR_THRESHOLD_FACTOR = 2.0     # escape peaks are searched only for lines above twice the guess


def read_spe(path):
    """An IAEA/ORTEC .spe text file -> (channel counts, the file's own calibration coefficients)."""
    blocks, key = {}, None
    for line in Path(path).read_text(errors="replace").splitlines():
        if line.startswith("$"):
            key = line.strip()
            blocks[key] = []
        elif key:
            blocks[key].append(line)
    first, last = (int(x) for x in blocks["$DATA:"][0].split())
    counts = np.array([int(float(x)) for x in blocks["$DATA:"][1:last - first + 2]], dtype=float)
    vendor = [float(x) for x in blocks["$MCA_CAL:"][1].split()[:3]]
    return counts, vendor + [0.0] * (3 - len(vendor))


def iaea_lines(path):
    """Rows of an IAEA decay-radiation file: [(energy_keV, unc_keV or None, intensity per 100 decays)]."""
    rows = []
    with open(path, newline="") as handle:
        for row in csv.DictReader(handle):
            try:
                energy = float(row["energy"])
            except ValueError:
                continue
            unc = float(row["unc_en"]) if row["unc_en"].strip() else None
            intensity = float(row["intensity"]) if row["intensity"].strip() else 0.0
            rows.append((energy, unc, intensity))
    return rows


def gauss(x, area, mu, sigma):
    return area / (sigma * math.sqrt(2 * math.pi)) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)


def fit_peak(counts, guess_ch, half_ch, neighbours=(), neighbour_sigma=None):
    """Gaussian on a straight line around channel guess_ch.  neighbours: channels of other listed lines inside the
    window, fitted with free areas at fixed positions and the fixed width neighbour_sigma.
    Returns dict(centroid, centroid_err, area, area_err, sigma) in channels, errors scaled by sqrt(chi2/dof) if > 1."""
    lo, hi = max(0, int(round(guess_ch - half_ch))), min(len(counts), int(round(guess_ch + half_ch)) + 1)
    x, y = np.arange(lo, hi, dtype=float), counts[lo:hi]
    err = np.sqrt(np.maximum(y, 1.0))
    neighbours = [n for n in neighbours if lo + 1 < n < hi - 2]

    def model(x, area, mu, sigma, base, slope, *others):
        value = gauss(x, area, mu, sigma) + base + slope * (x - guess_ch)
        for position, other in zip(neighbours, others):
            value = value + gauss(x, other, position, neighbour_sigma)
        return value

    base = float(np.median(y))
    sigma0 = max(1.0, half_ch / 8.0)
    start = [max(float(y.max()) - base, 1.0) * sigma0 * 2.5, guess_ch, sigma0, base, 0.0] + [1.0] * len(neighbours)
    lower = [0.0, guess_ch - half_ch / 2, 0.3, 0.0, -np.inf] + [0.0] * len(neighbours)
    upper = [np.inf, guess_ch + half_ch / 2, half_ch / 2, np.inf, np.inf] + [np.inf] * len(neighbours)
    popt, pcov = curve_fit(model, x, y, p0=start, sigma=err, absolute_sigma=True, bounds=(lower, upper), maxfev=20000)
    chi2 = float(np.sum(((y - model(x, *popt)) / err) ** 2))
    dof = max(1, len(x) - len(popt))
    scale = max(1.0, math.sqrt(chi2 / dof))
    return {"centroid": popt[1], "centroid_err": math.sqrt(pcov[1, 1]) * scale, "area": popt[0],
            "area_err": math.sqrt(pcov[0, 0]) * scale, "sigma": abs(popt[2]), "chi2_per_dof": chi2 / dof}


class Calibration:
    """Quadratic channel -> energy from full-energy peaks, with its covariance."""

    def __init__(self, channels, channel_errs, energies, energy_errs):
        channels, energies = np.asarray(channels), np.asarray(energies)
        self.pivot = float(np.mean(channels))
        design = np.vander(channels - self.pivot, 3, increasing=True)
        slope = np.polyfit(channels, energies, 1)[0]
        dof = len(energies) - 3

        def solve(scatter):
            err = np.sqrt((slope * np.asarray(channel_errs)) ** 2 + np.asarray(energy_errs) ** 2 + scatter ** 2)
            weighted = design / err[:, None]
            cov = np.linalg.inv(weighted.T @ weighted)
            coeff = cov @ weighted.T @ (energies / err)
            residual = energies - design @ coeff
            return coeff, cov, residual, float(np.sum((residual / err) ** 2) / dof)

        self.chi2_per_dof = solve(0.0)[3]          # with the statistical and listed errors alone
        # Scatter of the lines about the quadratic beyond their errors (non-linearity of the electronics, drifts):
        # the one number, added in quadrature to every line, that brings chi2/dof to 1.  Zero if it is already below 1.
        lo, hi = 0.0, 5.0
        if self.chi2_per_dof > 1.0:
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                lo, hi = (mid, hi) if solve(mid)[3] > 1.0 else (lo, mid)
        self.scatter = hi if self.chi2_per_dof > 1.0 else 0.0
        self.coeff, self.cov, self.residual, _ = solve(self.scatter)

    def energy(self, channel):
        d = channel - self.pivot
        return float(self.coeff[0] + self.coeff[1] * d + self.coeff[2] * d * d)

    def slope(self, channel):
        return float(self.coeff[1] + 2 * self.coeff[2] * (channel - self.pivot))

    def energy_err(self, channel):
        """Calibration part of the error of an energy read at this channel."""
        d = channel - self.pivot
        g = np.array([1.0, d, d * d])
        return float(math.sqrt(g @ self.cov @ g + self.scatter ** 2))

    def channel(self, energy):
        a, b, c = self.coeff
        if abs(c) < 1e-14:
            return self.pivot + (energy - a) / b
        return self.pivot + (-b + math.sqrt(b * b - 4 * c * (a - energy))) / (2 * c)


def reduce_spectrum(name, spec, spectra_root, iaea_root):
    """Everything measured in one spectrum: calibration lines, the calibration, and the features found."""
    counts, vendor = read_spe(Path(spectra_root) / spec["file"])
    tables = {}

    def table(nuclide):
        if nuclide not in tables:
            tables[nuclide] = iaea_lines(Path(iaea_root) / f"{nuclide}_gamma.csv")
        return tables[nuclide]

    def listed(nuclide, label):
        energy, unc, _ = min((row for row in table(nuclide) if row[1] is not None), key=lambda row: abs(row[0] - label))
        if abs(energy - label) > 0.6:
            raise ValueError(f"no line of {nuclide} near {label} keV in the IAEA file")
        return energy, unc

    def vendor_channel(energy):
        a, b, c = vendor
        return (energy - a) / b if abs(c) < 1e-14 else (-b + math.sqrt(b * b - 4 * c * (a - energy))) / (2 * c)

    kev_per_ch = vendor[1]
    half = PEAK_WINDOW_KEV / kev_per_ch
    # 1. calibration lines: the tallest channel within (2 keV + 0.3 %) of where the file's own calibration puts the line
    used = []
    for nuclide, label in spec["lines"]:
        energy, unc = listed(nuclide, label)
        centre, reach = vendor_channel(energy), (2.0 + 0.003 * energy) / kev_per_ch
        lo, hi = int(centre - reach), int(centre + reach) + 1
        smooth = uniform_filter1d(counts, max(3, int(round(1.0 / kev_per_ch))))
        guess = lo + int(np.argmax(smooth[lo:hi]))
        fit = fit_peak(counts, guess, half)
        if fit["area"] < MIN_SIGNIFICANCE * fit["area_err"]:
            continue
        used.append({"nuclide": nuclide, "energy": energy, "unc": unc, **fit})
    cal = Calibration([u["centroid"] for u in used], [u["centroid_err"] for u in used],
                      [u["energy"] for u in used], [u["unc"] for u in used])
    # leave-one-out closure: each calibration line predicted from the others
    pulls = []
    for index, line in enumerate(used):
        rest = used[:index] + used[index + 1:]
        if len(rest) < 4:
            continue
        other = Calibration([u["centroid"] for u in rest], [u["centroid_err"] for u in rest],
                            [u["energy"] for u in rest], [u["unc"] for u in rest])
        err = math.hypot(other.energy_err(line["centroid"]), other.slope(line["centroid"]) * line["centroid_err"], line["unc"])
        pulls.append((other.energy(line["centroid"]) - line["energy"]) / err)
    # resolution: sigma^2 linear in energy, from the calibration peaks
    widths = np.array([(u["sigma"] * cal.slope(u["centroid"])) ** 2 for u in used])
    resolution = np.polyfit([u["energy"] for u in used], widths, 1)

    def sigma_kev(energy):
        return math.sqrt(max(float(np.polyval(resolution, energy)), 0.25 * float(widths.min())))

    neighbours_all = sorted({row[0] for nuclide in spec["nuclides"] for row in table(nuclide)
                             if row[2] >= NEIGHBOUR_MIN_INTENSITY and row[0] > 30.0})
    smooth_width = max(3, int(round(1.5 / kev_per_ch)))
    smooth = uniform_filter1d(counts, smooth_width)
    baseline = median_filter(smooth, size=int(30.0 / kev_per_ch))
    excess = (smooth - baseline) / np.sqrt(np.maximum(baseline, 1.0) / smooth_width)

    def find_peak(expected, kind, parent):
        """Fit the most significant bump within PEAK_SEARCH_KEV of 'expected', away from listed lines."""
        lo, hi = int(cal.channel(expected - PEAK_SEARCH_KEV)), int(cal.channel(expected + PEAK_SEARCH_KEV)) + 1
        if lo < 5 or hi > len(counts) - 5:
            return None
        near = [line for line in neighbours_all if abs(line - expected) < PEAK_SEARCH_KEV + PEAK_WINDOW_KEV
                and not (kind == "annihilation" and abs(line - expected) < 1.0)]
        allowed = np.ones(hi - lo, dtype=bool)
        for line in near:
            a, b = int(cal.channel(line - 1.5)) - lo, int(cal.channel(line + 1.5)) + 1 - lo
            allowed[max(a, 0):max(b, 0)] = False
        if not allowed.any():
            return None
        guess = lo + int(np.argmax(np.where(allowed, excess[lo:hi], -np.inf)))
        energy_guess = cal.energy(guess)
        fit = fit_peak(counts, guess, half, neighbours=[cal.channel(line) for line in near],
                       neighbour_sigma=sigma_kev(energy_guess) / cal.slope(guess))
        if DEBUG:
            print("   peak debug", kind, parent, "guess", round(energy_guess, 2), "area", round(fit["area"], 1), round(fit["area_err"], 1), "at", round(cal.energy(fit["centroid"]), 2))
        if fit["area"] < MIN_SIGNIFICANCE * fit["area_err"]:
            if fit["area"] > 3.0 * fit["area_err"]:
                dropped.append((kind, parent["nuclide"] if parent else None, f"area {fit['area']:.0f} +- {fit['area_err']:.0f} counts at {cal.energy(fit['centroid']):.2f} keV, below {MIN_SIGNIFICANCE:.0f} standard deviations"))
            return None
        energy = cal.energy(fit["centroid"])
        stat = fit["centroid_err"] * cal.slope(fit["centroid"])
        found = {"kind": kind, "parent": parent, "energy": energy, "stat": stat, "cal": cal.energy_err(fit["centroid"]),
                 "sigma_kev": fit["sigma"] * cal.slope(fit["centroid"]), "area": fit["area"], "area_err": fit["area_err"],
                 "extra": 0.0, "resolution_kev": sigma_kev(energy)}
        return found

    def find_edge(parent_energy, parent, kind="compton_edge"):
        """Two straight lines joined by a smeared step, fitted to the raw counts with peaks masked.
        compton_edge: the continuum falls with energy, searched 300 to 150 keV below the line.
        backscatter_onset: the continuum rises with energy, searched between 150 and 300 keV."""
        if kind == "compton_edge":
            direction, window_kev, variants_kev = 1.0, EDGE_WINDOW_KEV, EDGE_WINDOW_VARIANTS_KEV
            lo_e, hi_e = parent_energy - EDGE_SEARCH_BELOW_KEV[0], parent_energy - EDGE_SEARCH_BELOW_KEV[1]
        else:
            direction, window_kev, variants_kev = -1.0, ONSET_WINDOW_KEV, ONSET_WINDOW_VARIANTS_KEV
            lo_e, hi_e = EDGE_SEARCH_BELOW_KEV[1], EDGE_SEARCH_BELOW_KEV[0]
        if cal.channel(lo_e - 80) < 5:
            return None
        peak_mask = excess > 3.5
        grow = int(round(3.0 / kev_per_ch))
        peak_mask = uniform_filter1d(peak_mask.astype(float), 2 * grow + 1) > 0
        cleaned = median_filter(np.where(peak_mask, baseline, counts), size=max(5, int(round(8.0 / kev_per_ch)) | 1))
        box = max(3, int(round(10.0 / kev_per_ch)))
        flat = uniform_filter1d(cleaned, box)
        slope = np.gradient(uniform_filter1d(flat, box))
        lo, hi = int(cal.channel(lo_e)), int(cal.channel(hi_e)) + 1
        guess = lo + int(np.argmin(direction * slope[lo:hi]))

        def fit(window_kev):
            a, b = int(guess - window_kev / kev_per_ch), int(guess + window_kev / kev_per_ch) + 1
            x = np.arange(a, b, dtype=float)
            keep = ~peak_mask[a:b]
            x, y = x[keep], counts[a:b][keep]
            err = np.sqrt(np.maximum(flat[a:b][keep], 1.0))

            def model(x, high, drop, edge, smear, tilt_below, tilt_above):
                """A straight line below the edge and another above it, joined by a Gaussian-smeared switch at 'edge';
                'drop' is the fall of the continuum across the edge."""
                below = 0.5 * erfc((x - edge) / (math.sqrt(2) * smear))
                return (high + direction * drop + tilt_below * (x - edge)) * below + (high + tilt_above * (x - edge)) * (1.0 - below)

            top, bottom = float(np.median(y[:len(y) // 5])), float(np.median(y[-(len(y) // 5):]))
            reach = window_kev / kev_per_ch
            start = [bottom, max(direction * (top - bottom), 1.0), float(guess), min(8.0, window_kev / 6) / kev_per_ch, 0.0, 0.0]
            popt, pcov = curve_fit(model, x, y, p0=start, sigma=err, absolute_sigma=True, maxfev=40000,
                                   bounds=([0.0, 0.0, guess - reach / 2, 0.2 / kev_per_ch, -np.inf, -np.inf],
                                           [np.inf, np.inf, guess + reach / 2, 0.4 * reach, np.inf, np.inf]))
            chi2 = float(np.sum(((y - model(x, *popt)) / err) ** 2)) / max(1, len(x) - 6)
            scale = max(1.0, math.sqrt(chi2))
            return popt, np.sqrt(np.diag(pcov)) * scale, chi2

        try:
            popt, perr, chi2 = fit(window_kev)
            variants = [fit(window)[0][2] for window in variants_kev]
        except (RuntimeError, ValueError) as problem:
            if DEBUG:
                print("   edge debug: fit failed", parent, repr(problem)[:200])
            return None
        if DEBUG:
            print("   edge debug", parent, "guess", round(cal.energy(guess), 1), "fit", [round(float(v), 3) for v in popt], [round(float(v), 3) for v in perr], round(chi2, 2))
        if popt[1] < MIN_SIGNIFICANCE * perr[1]:
            dropped.append((kind, parent["nuclide"], f"step {popt[1]:.1f} +- {perr[1]:.1f} counts per channel, below {MIN_SIGNIFICANCE:.0f} standard deviations"))
            return None
        energy = cal.energy(popt[2])
        step = cal.slope(popt[2])
        smear = popt[3] * step
        window_spread = max(abs(cal.energy(v) - energy) for v in variants)
        descent = abs(cal.energy(guess) - energy)
        return {"kind": kind, "parent": parent, "energy": energy, "stat": perr[2] * step,
                "cal": cal.energy_err(popt[2]), "sigma_kev": smear,
                "extra": math.hypot(0.5 * smear, max(window_spread, descent)),
                "window_spread": window_spread, "descent": cal.energy(guess), "height": popt[1], "height_err": perr[1],
                "chi2_per_dof": chi2, "resolution_kev": sigma_kev(energy)}

    features, dropped = [], []
    annihilation = find_peak(REST_ENERGY_GUESS_KEV, "annihilation", None)
    if annihilation:
        # A listed line that hides inside the annihilation peak (208Tl 510.77) is not fitted; its share bounds a bias.
        # Its share of the peak is estimated from the strongest line of the same nuclide within 100 keV (the detector's
        # efficiency changes little over that range; the change is neglected), taken at its area plus one standard error.
        hidden = [(nuclide, row) for nuclide in spec["nuclides"] for row in table(nuclide)
                  if row[1] is not None and abs(row[0] - annihilation["energy"]) < 1.0 and row[2] >= NEIGHBOUR_MIN_INTENSITY]
        share_total, bias = 0.0, 0.0
        for nuclide, row in hidden:
            companions = [r for r in table(nuclide) if r[1] is not None and 1.0 < abs(r[0] - row[0]) < 100.0]
            companion = max(companions, key=lambda r: r[2])
            fit = fit_peak(counts, cal.channel(companion[0]), half)
            share = (fit["area"] + fit["area_err"]) * row[2] / companion[2] / annihilation["area"]
            share_total += share
            bias += share / max(1e-9, 1.0 - share) * abs(annihilation["energy"] - row[0])
            annihilation.setdefault("hidden", []).append((nuclide, row[0], companion[0], round(float(share), 4)))
        annihilation["extra"] = bias
        annihilation["hidden_share"] = share_total
        if share_total < MAX_HIDDEN_SHARE:
            features.append(annihilation)
        else:
            dropped.append(("annihilation", None, f"{100 * share_total:.0f} % of the peak is a listed gamma line hidden inside it"))
    for nuclide, label in spec["parents"]:
        energy, _ = listed(nuclide, label)
        parent = {"nuclide": nuclide, "listed_kev": energy}
        measured = [u for u in used if u["nuclide"] == nuclide and abs(u["energy"] - energy) < 0.01]
        if not measured:
            continue
        parent["area"] = measured[0]["area"]
        if energy > PAIR_THRESHOLD_FACTOR * REST_ENERGY_GUESS_KEV + 200:
            for kind, quanta in (("single_escape", 1), ("double_escape", 2)):
                found = find_peak(energy - quanta * REST_ENERGY_GUESS_KEV, kind, parent)
                if found:
                    features.append(found)
        # Edges are searched only where one line owns the continuum: its peak at least ten times the area of any
        # other calibration line above 500 keV in the spectrum.
        rivals = [u["area"] for u in used if u["energy"] > 500.0 and abs(u["energy"] - energy) > 0.01]
        if parent["area"] < DOMINANCE * max(rivals):
            continue
        for kind in ("compton_edge", "backscatter_onset"):
            edge = find_edge(energy, parent, kind)
            if edge:
                features.append(edge)
    for feature in features:
        feature["sigma_total"] = math.sqrt(feature["stat"] ** 2 + feature["cal"] ** 2 + feature["extra"] ** 2)
    inflation = max(1.0, float(np.sqrt(np.mean(np.square(pulls)))))
    for feature in features:
        feature["sigma_total"] *= inflation
    return {"name": name, "calibration_lines": used, "calibration": cal, "pulls": pulls, "features": features, "dropped": dropped,
            "inflation": inflation,
            "kev_per_channel": cal.slope(cal.pivot)}


def reduce_all(spectra_root, iaea_root):
    return [reduce_spectrum(name, spec, spectra_root, iaea_root) for name, spec in SPECTRA.items()]


def combine(reductions):
    """One entry per distinct question (feature, line): the measurements of it in the different spectra."""
    questions = {}
    for reduction in reductions:
        for feature in reduction["features"]:
            parent = feature["parent"]
            key = (feature["kind"], parent["nuclide"] if parent else None, parent["listed_kev"] if parent else None)
            questions.setdefault(key, []).append((reduction["name"], feature))
    return questions


def case_of(question, found):
    """The same feature seen in several spectra is one case: the weighted mean, its error scaled by
    sqrt(chi2/dof) when the spectra disagree by more than their errors."""
    kind, nuclide, listed = question
    values = np.array([feature["energy"] for _, feature in found])
    errors = np.array([feature["sigma_total"] for _, feature in found])
    weights = 1.0 / errors ** 2
    mean = float(np.sum(weights * values) / np.sum(weights))
    error = float(1.0 / math.sqrt(np.sum(weights)))
    chi2 = float(np.sum(weights * (values - mean) ** 2))
    if len(found) > 1:
        error *= max(1.0, math.sqrt(chi2 / (len(found) - 1)))
    inputs = {"feature": kind, "detector_Z": 32}
    if nuclide:
        inputs["photon_energy_kev"] = round(listed, 4)
    return {
        "id": f"{nuclide}-{listed:.0f}:{kind}" if nuclide else "annihilation",
        "inputs": inputs,
        "targets": {"feature_energy_kev": round(mean, 4)},
        "sigma": {"feature_energy_kev": round(error, 4)},
        "meta": {"spectra": [name for name, _ in found], "chi2_between_spectra": round(chi2, 2),
                 "each": [{"spectrum": name, "energy_kev": round(feature["energy"], 4), "sigma_kev": round(feature["sigma_total"], 4),
                           "stat_kev": round(feature["stat"], 4), "calibration_kev": round(feature["cal"], 4),
                           "procedure_kev": round(feature["extra"], 4), "width_sigma_kev": round(feature["sigma_kev"], 3)}
                          for name, feature in found]},
    }


def build(ctx):
    spectra_root = ctx.uploads(SPECTRA_DIR)
    iaea_root = ctx.uploads(IAEA_DIR)
    reductions = reduce_all(spectra_root, iaea_root)
    cases = [case_of(question, found) for question, found in combine(reductions).items()]
    probes = [{"inputs": {"feature": kind, "photon_energy_kev": energy, "detector_Z": 32}}
              for kind in ("compton_edge", "single_escape", "double_escape") for energy in (1836.1, 3200.0, 6129.0)]
    probes += [{"inputs": {"feature": "compton_edge", "photon_energy_kev": energy, "detector_Z": 32}} for energy in (100.0, 400.0)]
    return {"cases": cases, "probe_inputs": probes}


if __name__ == "__main__":
    uploads = Path.home() / "Uploads"
    all_pulls = []
    for reduction in reduce_all(uploads / SPECTRA_DIR, uploads / IAEA_DIR):
        cal = reduction["calibration"]
        print(f"== {reduction['name']}: {len(reduction['calibration_lines'])} calibration lines, {reduction['kev_per_channel']:.4f} keV/channel, "
              f"chi2/dof {cal.chi2_per_dof:.2f}, scatter {cal.scatter:.3f} keV, inflation {reduction['inflation']:.2f}, leave-one-out pulls " + " ".join(f"{p:+.1f}" for p in reduction["pulls"]))
        for line, residual in zip(reduction["calibration_lines"], cal.residual):
            print(f"   cal {line['nuclide']:>6} {line['energy']:9.3f}  residual {residual:+.3f} keV  stat {line['centroid_err'] * cal.slope(line['centroid']):.3f}  area {line['area']:.0f}")
        all_pulls += reduction["pulls"]
        for f in reduction["features"]:
            parent = f"{f['parent']['nuclide']} {f['parent']['listed_kev']:.2f}" if f["parent"] else "-"
            f.setdefault("window_spread", 0.0)
            print(f"   {f['kind']:>14} of {parent:>14}: {f['energy']:9.3f} +- {f['sigma_total']:.3f} (stat {f['stat']:.3f}, cal {f['cal']:.3f}, procedure {f['extra']:.3f}) width {f['sigma_kev']:.2f}"
                  + (f" hidden {f['hidden']}" if f.get("hidden") else "") + (f" height {f['height']:.1f}+-{f['height_err']:.1f} chi2 {f['chi2_per_dof']:.2f} windows {f['window_spread']:.2f} steepest descent {f['descent']:.1f}" if "height" in f else f" area {f['area']:.0f}+-{f['area_err']:.0f}"))
        for kind, nuclide, why in reduction["dropped"]:
            print(f"   dropped {kind} {nuclide or ''}: {why}")
    print("cases:")
    for question, found in combine(reduce_all(uploads / SPECTRA_DIR, uploads / IAEA_DIR)).items():
        case = case_of(question, found)
        print(f"   {case['id']:>28}: {case['targets']['feature_energy_kev']:9.3f} +- {case['sigma']['feature_energy_kev']:.3f}  from {case['meta']['spectra']}, chi2 between spectra {case['meta']['chi2_between_spectra']}")
    print(f"leave-one-out closure over all spectra: {len(all_pulls)} pulls, rms {np.sqrt(np.mean(np.square(all_pulls))):.2f}")
