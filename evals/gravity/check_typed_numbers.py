#!/usr/bin/env python3
"""Machine check of the numbers typed into data/gravity-tests/*.yaml against the PDFs.

    python3 evals/gravity/check_typed_numbers.py        (needs pdftotext and the uploads root)

For every typed value the script rebuilds, from the YAML, the string as the
paper prints it and looks for it on the stated page of the text extracted from
the PDF (whitespace collapsed).  It is not a substitute for a second reader
(the same context wrote the YAML and the patterns), but it catches a mistyped
digit: a wrong value produces a string that is not in the paper.
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness import paths  # noqa: E402

DATA = ROOT / "data" / "gravity-tests"
PDFS = {
    "will": "35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf",
    "fienga": "38_reference-pdfs-4-invalidation-suite/2303.01821_Fienga-Minazzoli-gravity-tests-planetary-ephemerides.pdf",
    "gpb": "35_reference-pdfs-3/1105.3456_Gravity-Probe-B-final-results.pdf",
    "delva": "35_reference-pdfs-3/1812.03711_Delva-Galileo-gravitational-redshift.pdf",
    "herrmann": "35_reference-pdfs-3/1812.09161_Herrmann-Galileo-gravitational-redshift.pdf",
    "gw": "35_reference-pdfs-3/1710.05834_GW170817-GRB170817A-speed-of-gravity.pdf",
    "m87": "38_reference-pdfs-4-invalidation-suite/1906.11243_EHT-M87-paper-VI-shadow-mass.pdf",
    "sgra": "35_reference-pdfs-3/2311.09484_EHT-SgrA-paper-VI-black-hole-metric.pdf",
    "wh": "38_reference-pdfs-4-invalidation-suite/1606.02744_Weisberg-Huang-PSR-B1913+16.pdf",
    "dp": "38_reference-pdfs-4-invalidation-suite/2112.06795_Kramer-double-pulsar-strong-field.pdf",
    "williams": "38_reference-pdfs-4-invalidation-suite/gr-qc_0411113_Williams-Turyshev-Boggs-lunar-laser-ranging.pdf",
    "biskupek": "35_reference-pdfs-3/2012.12032_Biskupek-lunar-laser-ranging-relativistic-parameters.pdf",
}
MINUS = "\u2212"


def pages_of(key):
    """Text of each page, whitespace collapsed.  A key ending in '+layout' keeps table columns in reading order."""
    name, _, layout = key.partition("+")
    command = ["pdftotext"] + (["-layout"] if layout else []) + [str(paths.uploads_root() / PDFS[name]), "-"]
    text = subprocess.run(command, capture_output=True, text=True, check=True).stdout
    text = re.sub("[\uf000-\uf8ff]", "", text)            # private-use glyphs that stand for thin spaces in some PDFs
    return [re.sub(r"\s+", " ", page).replace(MINUS, "-") for page in text.split("\f")]


def sci(value, digits=None):
    """A number as the papers print mantissas: 2.1, -8, 0.19 (no trailing zeros unless digits is given)."""
    return f"{value:.{digits}f}" if digits is not None else f"{value:g}"


def load(name):
    return yaml.safe_load((DATA / f"{name}.yaml").read_text())


def checks():
    """(pdf key, page or None, printed string, what)"""
    w = load("will2014")
    d = w["light_deflection"]["measurements"]
    rows = [
        ("will", 40, f"{w['light_deflection']['grazing_coefficient_arcsec']:.4f}".replace("1.", "1.′′ "), "Eq. 60 coefficient"),
        ("will", 41, f"({sci(d['vlbi_3c273_3c279_1995']['gamma_minus_1'] * 1e4)} ± {sci(d['vlbi_3c273_3c279_1995']['sigma'] * 1e4)}) × 10-4", "VLBI 1995"),
        ("will", 41, f"({sci(d['vlba_2009']['gamma_minus_1'] * 1e4)} ± {sci(d['vlba_2009']['sigma'] * 1e4)}) × 10-4", "VLBA 2009"),
        ("will", 41, f"{d['vlbi_global_2004']['half_one_plus_gamma']} ± {d['vlbi_global_2004']['sigma']:.5f}", "VLBI 2004"),
        ("will", 41, f"({sci(d['vlbi_global_2009']['gamma_minus_1'] * 1e4)} ± {sci(d['vlbi_global_2009']['sigma'] * 1e4)}) × 10-4", "VLBI 2009"),
    ]
    c = w["shapiro_delay"]["cassini_2003"]
    rows += [
        ("will", 43, f"({sci(c['gamma_minus_1'] * 1e5)} ± {sci(c['sigma'] * 1e5)}) × 10-5", "Cassini gamma"),
        ("will", 43, f"at {c['spacecraft_distance_au']} astronomical units", "Cassini distance"),
        ("will", 43, f"only {c['closest_approach_solar_radii']} R", "Cassini closest approach"),
    ]
    p = w["perihelion"]
    rows += [
        ("will", 45, "42.′′ 98" if p["mercury"]["coefficient_arcsec_per_century"] == 42.98 else "MISMATCH", "Eq. 65 coefficient"),
        ("will", 45, f"+ {sci(p['mercury']['j2_coefficient_per_1e-7'] * 1e4)} × 10-4 J2", "Eq. 65 J2 coefficient"),
        ("will", 45, f"J2 = ({sci(p['solar_j2']['value'] * 1e7)} ± {sci(p['solar_j2']['sigma'] * 1e7)}) × 10-7", "solar J2"),
        ("will", 45, f"({sci(p['beta_from_ephemerides']['beta_minus_1'] * 1e5)} ± {sci(p['beta_from_ephemerides']['sigma'] * 1e5)}) × 10-5", "beta"),
        ("will", 14, f"|α| < {sci(w['redshift']['gravity_probe_a']['alpha_limit'] * 1e4)} × 10-4", "GP-A limit"),
        ("will", 14, "about 10,000 km" if w["redshift"]["gravity_probe_a"]["altitude_km"] == 10000 else "MISMATCH", "GP-A altitude"),
        ("will", 50, f"altitude of {w['gyroscopes']['gravity_probe_b']['altitude_km']} km", "GP-B altitude"),
        ("will", 50, f"declination of {w['gyroscopes']['gravity_probe_b']['guide_star_declination_deg']}", "GP-B guide star"),
    ]
    f = load("fienga2023")["supplementary_perihelion_advance_sigma_mas_per_yr"]
    first, second = f["pitjeva_pitjev_2013"], f["fienga_2011b"]
    for planet in ("mercury", "venus", "earth", "mars", "jupiter", "saturn"):
        rows.append(("fienga+layout", 117, f"{planet.capitalize()} {sci(first[planet])} {sci(second[planet])}", f"Table 10 {planet}"))
    rows.append(("fienga+layout", 117, f"Mercury {sci(f['fienga_2018']['mercury'])} {sci(f['park_2017']['mercury'])}", "Table 10 second block"))
    g = load("gpb2011")
    j, r = g["joint_result"], g["gr_prediction"]
    rows += [
        ("gpb", 1, f"{j['geodetic_mas_per_yr']:,.1f} ± {j['geodetic_sigma']}".replace(",", ", "), "GP-B geodetic"),
        ("gpb", 1, f"{j['frame_dragging_mas_per_yr']} ± {j['frame_dragging_sigma']}", "GP-B frame dragging"),
        ("gpb", 1, f"{r['geodetic_mas_per_yr']:,.1f} mas/yr and {r['frame_dragging_mas_per_yr']} mas/yr".replace(",", ", "), "GP-B GR predictions"),
        ("gpb", 1, f"{g['orbit']['altitude_km']} km polar orbit", "GP-B orbit"),
        ("gpb", 4, f"{g['corrections_applied']['solar_geodetic_mas_per_yr']['ns']} ± {g['corrections_applied']['solar_geodetic_mas_per_yr']['ns_sigma']} mas/yr", "solar geodetic"),
        ("gpb", 5, f"ecliptic latitude {g['light_deflection_check']['guide_star_ecliptic_latitude_deg']}", "GP-B guide star latitude"),
        ("gpb", 5, f"GR is {g['light_deflection_check']['gr_maximum_deflection_mas']} mas; the observed {g['light_deflection_check']['observed_mas']}±{g['light_deflection_check']['observed_sigma_mas']} mas", "GP-B light deflection"),
    ]
    q = load("galileo2018")
    rows += [
        ("delva", 1, f"({q['delva2018']['alpha'] * 1e5:.2f} ± {q['delva2018']['sigma'] * 1e5:.2f}) × 10-5", "Delva alpha"),
        ("delva", 2, f"e = {q['delva2018']['eccentricity']}", "Delva eccentricity"),
        ("delva", 2, f"some {q['delva2018']['height_variation_km']} km", "Delva height"),
        ("delva", 1, f"|α| ≤ {sci(q['delva2018']['gravity_probe_a_limit'] * 1e4)} × 10-4", "Delva GP-A"),
        ("herrmann", 5, f"({sci(q['herrmann2018']['alpha_redshift_only'] * 1e5)} ± {sci(q['herrmann2018']['sigma_redshift_only'] * 1e5)}) × 10-5", "Herrmann alpha_rs"),
        ("herrmann", 1, f"within {sci(q['herrmann2018']['gravity_probe_a']['agreement'] * 1e5)} × 10-5", "Herrmann GP-A"),
    ]
    gw = load("gw170817")
    rows += [
        ("gw", 1, f"(+{gw['arrival_delay_s']}", "GW170817 delay"),
        ("gw", 6, f"D = {gw['distance_used_mpc']} Mpc", "GW170817 distance"),
        ("gw", 1, f"{sci(gw['speed_difference_fraction']['lower'] * 1e15)} ´ 10-15 and +{sci(gw['speed_difference_fraction']['upper'] * 1e16)} ´ 10-16", "GW170817 bounds"),
    ]
    e = load("eht")
    m, s = e["m87"], e["sgr_a"]
    rows += [
        ("m87", 1, f"{m['ring_diameter_uas']:g}±{m['ring_diameter_sigma_uas']:g} μas", "M87 ring"),
        ("m87", 1, f"Dc2={m['theta_g_eht_uas']}±{m['theta_g_eht_sigma_uas']} μas", "M87 theta_g"),
        ("m87", 21, f"+{m['theta_g_prior_uas']['gas_dynamics'][1]} {m['theta_g_prior_uas']['gas_dynamics'][0]}", "M87 gas (value/plus as extracted)"),
        ("m87", 21, f"+{m['theta_g_prior_uas']['stellar_dynamics'][1]:.2f} {m['theta_g_prior_uas']['stellar_dynamics'][0]}-{m['theta_g_prior_uas']['stellar_dynamics'][2]}", "M87 stars"),
        ("sgra", 4, f"({s['theta_g_prior_uas']['vlti'][0]} ± {s['theta_g_prior_uas']['vlti'][1]} ± {s['theta_g_prior_uas']['vlti'][2]:.3f}) µas", "Sgr A* theta_g VLTI"),
        ("sgra", 4, f"({s['theta_g_prior_uas']['keck'][0]} ± {s['theta_g_prior_uas']['keck'][1]} ± {s['theta_g_prior_uas']['keck'][2]}) µas", "Sgr A* theta_g Keck"),
    ]
    for method, row in s["shadow_diameter_uas"].items():
        for calibration, (value, plus, minus) in row.items():
            rows.append(("sgra", 11, f"{value}+{plus} -{minus}", f"Sgr A* Table 1 {method} {calibration}"))
    rows += [
        ("sgra", 22, f"δ = {s['delta']['keck'][0]}+{s['delta']['keck'][1]} -{s['delta']['keck'][2]:.2f} (Keck)", "Sgr A* delta Keck"),
        ("sgra", 22, f"δ = {s['delta']['vlti'][0]}+{s['delta']['vlti'][1]}", "Sgr A* delta VLTI"),
    ]
    b = load("binary_pulsars")
    h, k = b["b1913+16"], b["j0737-3039a"]
    rows += [
        ("wh", 4, "2.341776(2)", "B1913 x"), ("wh", 4, "0.6171340(4)", "B1913 e"), ("wh", 4, "0.322997448918(3)", "B1913 Pb"),
        ("wh", 4, "4.226585(4)", "B1913 omega-dot"), ("wh", 4, "0.004307(4)", "B1913 gamma"), ("wh", 4, "-2.423(1) ×10-12", "B1913 Pb-dot"),
        ("wh", 5, "-(0.025 ± 0.004) × 10-12", "B1913 galactic"), ("wh", 5, "-(2.398 ± 0.004) × 10-12", "B1913 intrinsic"),
        ("wh", 1, "0.9983 ± 0.0016", "B1913 ratio"),
        ("dp", 20, "0.1022515592973(10)", "J0737 Pb"), ("dp", 20, "1.415028603(92)", "J0737 x"), ("dp", 20, "0.087777023(61)", "J0737 e"),
        ("dp", 20, "16.899323(13)", "J0737 omega-dot"), ("dp", 20, "-1.247920(78)×10-12", "J0737 Pb-dot"), ("dp", 20, "0.384045(94)", "J0737 gamma"),
        ("dp", 20, "9.65(15)", "J0737 zs"), ("dp", 20, "6.162(21)", "J0737 r"), ("dp", 20, "0.999936(+9/-10)", "J0737 sin i"),
        ("dp", 22, "1.0714(11)", "J0737 mass ratio"), ("dp", 23, "-1.68(+11/-10) × 10-16", "J0737 external"),
        ("dp", 23, "-1.247752(79) × 10-12", "J0737 intrinsic"), ("dp", 23, "-1.247810(+6/-7) × 10-12", "J0737 GR"),
        ("dp", 39, "0.999963(63)", "J0737 ratio"), ("dp", 39, "1.000015(26)", "J0737 omega-dot ratio"),
    ]
    # the parenthesis notation above is checked against the YAML numbers here
    def paren(pair, digits):
        value, sigma = pair[0], pair[1]
        return f"{abs(value):.{digits}f}({round(sigma * 10 ** digits)})"
    expected = {
        "2.341776(2)": paren(h["projected_semi_major_axis_s"], 6), "0.6171340(4)": paren(h["eccentricity"], 7),
        "0.322997448918(3)": paren(h["orbital_period_d"], 12), "4.226585(4)": paren(h["periastron_advance_deg_per_yr"], 6),
        "0.004307(4)": paren(h["einstein_delay_s"], 6),
        "0.1022515592973(10)": paren(k["orbital_period_d"], 13), "1.415028603(92)": paren(k["projected_semi_major_axis_s"], 9),
        "0.087777023(61)": paren(k["eccentricity"], 9), "16.899323(13)": paren(k["periastron_advance_deg_per_yr"], 6),
        "0.384045(94)": paren(k["einstein_delay_ms"], 6), "9.65(15)": paren(k["log_shapiro_shape_zs"], 2),
        "6.162(21)": paren(k["shapiro_range_us"], 3), "1.0714(11)": paren(k["mass_ratio"], 4),
    }
    mismatched = [printed for printed, rebuilt in expected.items() if printed != rebuilt]
    scaled = [
        (h["pb_dot_observed"], -2.423e-12, 0.001e-12), (h["pb_dot_galactic"], -0.025e-12, 0.004e-12), (h["pb_dot_intrinsic"], -2.398e-12, 0.004e-12),
        (k["pb_dot_observed"], -1.247920e-12, 0.000078e-12), (k["pb_dot_intrinsic"], -1.247752e-12, 0.000079e-12),
        (k["pb_dot_external"], -1.68e-16, 0.11e-16), (k["gr_pb_dot_2p5pn"], -1.247810e-12, 0.000006e-12),
        (k["observed_over_gr"]["pb_dot"], 0.999963, 0.000063), (k["observed_over_gr"]["periastron_advance"], 1.000015, 0.000026),
        (h["observed_over_gr"], 0.9983, 0.0016), (k["shapiro_shape_s"], 0.999936, 0.000009),
    ]
    mismatched += [str(pair) for pair, value, sigma in scaled if not (abs(pair[0] - value) <= 1e-9 * abs(value) and abs(pair[1] - sigma) <= 1e-6 * sigma)]
    l = load("llr")
    rows += [
        ("williams", 1, f"Kgp = {l['williams2004']['geodetic_precession_kgp']}± {l['williams2004']['geodetic_precession_kgp_sigma']}", "LLR geodetic"),
        ("williams", 1, f"({sci(l['williams2004']['strong_equivalence_principle'][0] * 1e13, 1)} ± {sci(l['williams2004']['strong_equivalence_principle'][1] * 1e13, 1)}) × 10-13", "LLR SEP"),
        ("williams", 1, f"({sci(l['williams2004']['nordtvedt_eta'][0] * 1e4)} ± {sci(l['williams2004']['nordtvedt_eta'][1] * 1e4)}) × 10-4", "LLR eta"),
        ("williams", 1, f"({sci(l['williams2004']['gdot_over_g_per_yr'][0] * 1e13)}±{sci(l['williams2004']['gdot_over_g_per_yr'][1] * 1e13)})×10-13", "LLR G-dot 2004"),
        ("biskupek", 1, f"({sci(l['biskupek2021']['gdot_over_g_per_yr'][0] * 1e15, 1)} ± {sci(l['biskupek2021']['gdot_over_g_per_yr'][1] * 1e15, 1)}) × 10-15", "LLR G-dot 2021"),
        ("biskupek", 1, f"({sci(l['biskupek2021']['equivalence_principle'][0] * 1e14, 1)} ± {sci(l['biskupek2021']['equivalence_principle'][1] * 1e14, 1)}) × 10-14", "LLR EP 2021"),
    ]
    return rows, mismatched


def main():
    rows, mismatched = checks()
    cache, missing = {}, []
    for key, page, printed, what in rows:
        if key not in cache:
            cache[key] = pages_of(key)
        pages = cache[key]
        where = [pages[page - 1]] if page else pages
        needle = re.sub(r"\s+", " ", printed).replace(MINUS, "-")
        if not any(needle in text for text in where):
            missing.append(f"{what}: '{printed}' not found in {PDFS[key.partition('+')[0]].split('/')[-1]} p.{page}")
    for line in missing:
        print("MISSING ", line)
    for item in mismatched:
        print("MISMATCH", item)
    print(f"{len(rows) - len(missing)} of {len(rows)} typed entries found in the PDFs; {len(mismatched)} YAML/print mismatches")
    return 1 if missing or mismatched else 0


if __name__ == "__main__":
    sys.exit(main())
