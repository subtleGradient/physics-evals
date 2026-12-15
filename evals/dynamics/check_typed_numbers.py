#!/usr/bin/env python3
"""Machine check of the numbers typed into data/dynamics-tests/*.yaml against the PDFs.

    python3 evals/dynamics/check_typed_numbers.py        (needs pdftotext and the uploads root)

Same method as evals/gravity/check_typed_numbers.py: for every typed value the script rebuilds, from
the YAML, a string as the paper prints it and looks for it on the stated page of the text extracted
from the PDF (whitespace collapsed, minus signs normalized).  It catches a mistyped digit or a wrong
page.  It is not a second reader: the same context wrote the YAML and the patterns.
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness import paths  # noqa: E402

DATA = ROOT / "data" / "dynamics-tests"
PDFS = {
    "will": "35_reference-pdfs-3/1403.7377_Will-confrontation-GR-experiment.pdf",
    "gw": "35_reference-pdfs-3/1710.05834_GW170817-GRB170817A-speed-of-gravity.pdf",
    "wh": "38_reference-pdfs-4-invalidation-suite/1606.02744_Weisberg-Huang-PSR-B1913+16.pdf",
    "dp": "38_reference-pdfs-4-invalidation-suite/2112.06795_Kramer-double-pulsar-strong-field.pdf",
    "williams": "38_reference-pdfs-4-invalidation-suite/gr-qc_0411113_Williams-Turyshev-Boggs-lunar-laser-ranging.pdf",
    "biskupek": "35_reference-pdfs-3/2012.12032_Biskupek-lunar-laser-ranging-relativistic-parameters.pdf",
    "oost": "38_reference-pdfs-4-invalidation-suite/1802.04303_Oost-Mukohyama-Wang-Einstein-aether-GW170817.pdf",
    "jacobson": "38_reference-pdfs-4-invalidation-suite/0801.1547_Jacobson-Einstein-aether-status-report.pdf",
}
_PAGES = {}


def pages_of(key):
    if key not in _PAGES:
        text = subprocess.run(["pdftotext", str(paths.uploads_root() / PDFS[key]), "-"], capture_output=True, text=True, check=True).stdout
        text = re.sub("[\uf000-\uf8ff]", "", text)
        _PAGES[key] = [re.sub(r"\s+", " ", page).replace("\u2212", "-") for page in text.split("\f")]
    return _PAGES[key]


def load(name):
    return yaml.safe_load((DATA / f"{name}.yaml").read_text(encoding="utf-8"))


def g(value):
    return f"{value:g}"


def mantissa(value, exponent, digits=None):
    scaled = value / 10.0 ** exponent
    return f"{scaled:.{digits}f}" if digits is not None else f"{scaled:g}"


def checks():
    """(pdf key, page, printed string, what)"""
    rows = []
    w = load("will2014_dynamics")
    rows += [
        ("will", 77, f"about {w['ground_based_interferometers']['band_hz'][0]} Hz", "detector band, lower edge"),
        ("will", 77, f"and {w['ground_based_interferometers']['band_hz'][1]} Hz", "detector band, upper edge"),
        ("will", 77, f"around {w['ground_based_interferometers']['most_sensitive_hz']} Hz", "most sensitive frequency"),
        ("will", 24, "of order 10-9 m/s" if w["pioneer_anomaly"]["acceleration_order_m_s2"] == 1e-9 else "MISMATCH", "Pioneer scale"),
        ("will", 24, f"between {w['pioneer_anomaly']['distance_range_au'][0]} and {w['pioneer_anomaly']['distance_range_au'][1]} astronomical units", "Pioneer distances"),
        ("will", 25, "almost entirely due to the recoil", "Pioneer resolution"),
    ]
    c = load("gw170817_context")
    rows += [
        ("gw", 4, f"({c['host_distance_mpc'][0]} {c['host_distance_mpc'][1]}) Mpc", "host distance"),
        ("gw", 4, f"+{c['gw_distance_mpc'][1]} consistent with the distance of {c['gw_distance_mpc'][0]}{c['gw_distance_mpc'][2]} Mpc", "GW distance"),
        ("gw", 5, f"= {mantissa(c['chance_coincidence_probability'], -8, 1)} ´ 10-8", "chance coincidence"),
        ("gw", 7, f"a mass of {mantissa(c['shapiro_delay_test']['milky_way_mass_msun'], 11)} ´ 1011 M", "Milky Way mass"),
        ("gw", 7, f"outside a sphere of {c['shapiro_delay_test']['inner_radius_kpc']} kpc", "inner radius"),
        ("gw", 7, f"- {mantissa(-c['shapiro_delay_test']['gamma_gw_minus_gamma_em'][0], -7)} ´ 10-7", "gamma difference, lower"),
        ("gw", 7, f"{mantissa(c['shapiro_delay_test']['gamma_gw_minus_gamma_em'][1], -6)} ´ 10-", "gamma difference, upper"),
    ]
    b = load("binary_pulsars_extra")
    h, j = b["b1913+16"], b["j0737-3039a"]
    rows += [
        ("wh", 7, f"({mantissa(h['gr_pb_dot'][0], -12, 5)} ± {mantissa(h['gr_pb_dot'][1], -12, 5)}) × 10-12", "B1913+16 GR decay"),
        ("wh", 6, f"= {h['masses_msun_gr']['pulsar'][0]} ± {h['masses_msun_gr']['pulsar'][1]} M", "B1913+16 pulsar mass"),
        ("wh", 6, f"{h['masses_msun_gr']['companion'][0]:.3f} ± {h['masses_msun_gr']['companion'][1]} M . These values", "B1913+16 companion mass"),
        ("wh", 6, f"= {h['sin_i_gr'][0]} ± {h['sin_i_gr'][1]}", "B1913+16 sin i"),
        ("wh", 5, "R0 = 8.34 ± 0.16 kpc", "Galactic parameters"),
        ("dp", 23, f"= {mantissa(j['pb_dot_mass_loss'][0], -17)}({round(j['pb_dot_mass_loss'][1] / 1e-18)}) × 10-17", "mass-loss term"),
        ("dp", 23, f"= {mantissa(j['pb_dot_gw'][0], -12, 6)}({round(j['pb_dot_gw'][1] / 1e-18)}) × 10-12", "GW part of the decay"),
        ("dp", 23, f"= {mantissa(j['gr_pb_dot_3p5pn'], -17)} × 10-17", "3.5PN term"),
        ("dp", 23, f"= {mantissa(j['gr_pb_dot_total'][0], -12, 6)}(+{round(j['gr_pb_dot_total'][1] / 1e-18)}/-{round(j['gr_pb_dot_total'][2] / 1e-18)}) × 10-12", "GR total"),
        ("dp", 15, f"{mantissa(j['omega_dot_2pn_deg_per_yr'], -4)} × 10-4 deg yr-1", "2PN advance"),
        ("dp", 22, f"mA = {j['masses_msun_from_s_and_r']['a'][0]}({round(j['masses_msun_from_s_and_r']['a'][1] * 1e4)}) M", "mass A from s and R"),
        ("dp", 22, f"mB = {j['masses_msun_from_s_and_r']['b'][0]}({round(j['masses_msun_from_s_and_r']['b'][1] * 1e4)}) M", "mass B from s and R"),
        ("dp", 21, f"ieclipse = {int(j['inclination_deg']['eclipse_modelling'][0])}◦ .{round(j['inclination_deg']['eclipse_modelling'][0] % 1 * 10)}±0◦ .{round(j['inclination_deg']['eclipse_modelling'][1] * 10)}", "eclipse inclination"),
        ("dp", 21, f"iscint = {int(j['inclination_deg']['scintillation'][0])}◦ .{round(j['inclination_deg']['scintillation'][0] % 1 * 10)}±0◦ .{round(j['inclination_deg']['scintillation'][1] * 10)}", "scintillation inclination"),
        ("dp", 6, "At least up to 1PN order for boost-invariant gravity theories", "mass ratio footnote"),
        ("dp", 12, f"({j['distance_pc']['adopted'][0]} ± {j['distance_pc']['adopted'][1]} pc)", "adopted distance"),
        ("dp", 34, f"{j['distance_pc']['vlbi_parallax'][0]} ± {j['distance_pc']['vlbi_parallax'][1]} pc and {j['distance_pc']['timing_parallax'][0]}+{j['distance_pc']['timing_parallax'][1]} -{j['distance_pc']['timing_parallax'][2]} pc", "two parallax distances"),
        ("dp", 10, "DE436", "ephemeris"),
    ]
    s = load("sep_gdot_frames")
    t4 = s["will2014"]["ppn_limits_table_4"]
    n = s["will2014"]["nordtvedt"]
    rows += [
        ("will", 44, f"{mantissa(t4['xi']['limit'], -9)} × 10-9", "Table 4 xi (also alpha_2's exponent)"),
        ("will", 44, f"{mantissa(t4['alpha_1_psr']['limit'], -5)} × 10-5", "Table 4 alpha_1 pulsar"),
        ("will", 44, f"{mantissa(t4['alpha_2']['limit'], -9)} × 10-9", "Table 4 alpha_2"),
        ("will", 44, f"{mantissa(t4['alpha_3']['limit'], -20)} × 10-20", "Table 4 alpha_3"),
        ("will", 44, "orbital polarization", "Table 4 alpha_1 effect"),
        ("will", 48, "strong field” analogues of the PPN parameters", "strong-field remark"),
        ("will", 31, "- α2 wi wj Uij", "Box 2 moving-frame term in g00"),
        ("will", 31, "-α2 wj Uij", "Box 2 moving-frame term in g0i"),
        ("will", 46, f"{mantissa(n['self_energy_over_mass']['earth'], -10)} × 10-10 for the Earth", "Earth self-energy"),
        ("will", 46, f"{mantissa(n['self_energy_over_mass']['moon'], -10)} × 10-10 for the Moon", "Moon self-energy"),
        ("will", 46, f"{mantissa(n['self_energy_over_mass']['sun'], -6)} × 10-6 for the Sun", "Sun self-energy"),
        ("will", 46, "ηN = 1/(2 + ω) + 4λ", "scalar-tensor Nordtvedt parameter"),
        ("will", 46, f"δr = {n['range_amplitude_m_per_eta']} ηN cos", "range amplitude"),
        ("will", 47, f"({mantissa(n['eta_bound'][0], -4)} ± {mantissa(n['eta_bound'][1], -4)}) × 10-4", "eta bound"),
        ("will", 48, f"{g(s['will2014']['gdot_table_5_1e-13_per_yr']['mars_ephemeris'][0])} ± {g(s['will2014']['gdot_table_5_1e-13_per_yr']['mars_ephemeris'][1])}", "Table 5 Mars"),
        ("will", 48, f"{g(s['will2014']['gdot_table_5_1e-13_per_yr']['binary_and_millisecond_pulsars'][0])} ± {g(s['will2014']['gdot_table_5_1e-13_per_yr']['binary_and_millisecond_pulsars'][1])}", "Table 5 pulsars"),
        ("will", 48, f"{g(s['will2014']['gdot_table_5_1e-13_per_yr']['helioseismology'][0])} ± {g(s['will2014']['gdot_table_5_1e-13_per_yr']['helioseismology'][1])}", "Table 5 helioseismology"),
        ("will", 48, f"H0 = {g(s['will2014']['hubble_constant_km_s_mpc'][0])} ± {g(s['will2014']['hubble_constant_km_s_mpc'][1])} km s-1 Mpc-1 = {mantissa(s['will2014']['hubble_rate_per_yr'], -11)} × 10-11 yr-1", "Hubble constant"),
        ("will", 48, f"{mantissa(s['will2014']['solar_mass_loss_per_yr']['radiation_and_neutrinos'], -13)} × 10-13 yr-1", "solar mass loss, radiation"),
        ("will", 48, f"{mantissa(s['will2014']['solar_mass_loss_per_yr']['solar_wind'], -13)} × 10-13 yr-1", "solar mass loss, wind"),
        ("williams", 3, f"({mantissa(s['williams2004']['laboratory_composition_test'][0], -13, 1)} ± {mantissa(s['williams2004']['laboratory_composition_test'][1], -13)}) × 10-13 , where systematic", "laboratory composition test"),
        ("williams", 3, f"({g(s['williams2004']['range_signature_mm'][0])} ± {g(s['williams2004']['range_signature_mm'][1])}) mm", "range signature"),
        ("williams", 2, f"a {s['williams2004']['range_per_unit_eta_m']} meter monthly range modulation", "range per unit eta"),
        ("williams", 2, "15,553 LLR normal points", "data span"),
        ("biskupek", 7, f"({mantissa(s['biskupek2021']['table_1_previous_analysis']['equivalence_principle'][0], -14, 1)} ± {mantissa(s['biskupek2021']['table_1_previous_analysis']['equivalence_principle'][1], -14, 1)}) × 10-14", "previous EP"),
        ("biskupek", 7, f"({mantissa(s['biskupek2021']['table_1_previous_analysis']['gdot_over_g_per_yr'][0], -14)} ± {mantissa(s['biskupek2021']['table_1_previous_analysis']['gdot_over_g_per_yr'][1], -14)}) × 10-14", "previous G-dot"),
        ("biskupek", 9, f"({mantissa(s['biskupek2021']['gdot_joint_with_gddot_per_yr'][0], -14)} ± {mantissa(s['biskupek2021']['gdot_joint_with_gddot_per_yr'][1], -14)}) × 10-14", "joint G-dot"),
        ("biskupek", 9, "up to 70 %", "core-rotation correlation"),
        ("biskupek", 7, f"({g(s['biskupek2021']['microscope_quoted'][0] / 1e-15)} ± {g(s['biskupek2021']['microscope_quoted'][1] / 1e-15)}) × 10-15", "MICROSCOPE as quoted"),
        ("oost", 1, "|α1 | ≤ 10-4 , |α2 | ≤ 10-7" if s["oost2018"]["weak_field_limits"] == {"alpha_1": 1e-4, "alpha_2": 1e-7} else "MISMATCH", "Oost weak-field limits"),
        ("oost", 3, "|α̂1 | ≤ 10-5 , |α̂2 | ≤ 10-9" if s["oost2018"]["strong_field_limits_95"] == {"alpha_1": 1e-5, "alpha_2": 1e-9} else "MISMATCH", "Oost strong-field limits"),
        ("oost", 3, "at 95% confidence", "Oost confidence level"),
        ("oost", 4, "0 < c14 ≤ 2 × 10-7", "Oost region (i)"),
        ("jacobson", 4, f"α2 . {mantissa(s['jacobson2008']['weak_field_limits']['alpha_2'], -7)} × 10-7", "Jacobson weak-field alpha_2"),
        ("jacobson", 4, "α1 . 10-4" if s["jacobson2008"]["weak_field_limits"]["alpha_1"] == 1e-4 else "MISMATCH", "Jacobson weak-field alpha_1"),
        ("jacobson", 8, "reduces to unity in the case of GR", "Jacobson radiation"),
        ("jacobson", 9, "less than ∼ 0.001", "Jacobson sensitivities"),
    ]
    return rows


def main():
    failures = 0
    rows = checks()
    for key, page, needle, what in rows:
        text = pages_of(key)[page - 1]
        ok = needle in text
        failures += not ok
        if not ok:
            print(f"NOT FOUND  {key} p.{page}: {needle!r}   ({what})")
    print(f"{len(rows) - failures} of {len(rows)} typed entries found on the stated pages")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
