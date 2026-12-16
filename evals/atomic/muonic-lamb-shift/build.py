"""The 2S-2P Lamb shift of muonic hydrogen, deuterium and helium-3, given a nuclear radius measured with electrons.

One case per independent electron-based radius: three for the proton (two scattering experiments and hydrogen
spectroscopy), two for the deuteron (scattering and deuterium spectroscopy), one for the helion (scattering).
The target is the measured Lamb shift.  Its error is the experimental one combined with what the uncertainty
of the radius in the question does to the answer, carried with the leading finite-size coefficient
dE/dr = 2 C0 r, C0 = -(Z alpha)^4 m_r^3/12 (see _muonic.py): for every case that term dominates.
"""
import math

# (case id, nucleus, measured Lamb shift, electron-based radius, what it is)
CASES = [
    ("muH-scattering-mainz2010", "proton", "lamb_shift_muH", "rp_mainz_2010", "electron-proton scattering, Mainz A1 2010"),
    ("muH-scattering-prad2019", "proton", "lamb_shift_muH", "rp_prad_2019", "electron-proton scattering, PRad 2019"),
    ("muH-spectroscopy-2022", "proton", "lamb_shift_muH", "rp_electronic_2022", "hydrogen and deuterium spectroscopy, CODATA 2022 adjustment without muonic data"),
    ("muD-scattering", "deuteron", "lamb_shift_muD", "rd_ed_scattering", "electron-deuteron scattering"),
    ("muD-spectroscopy-2022", "deuteron", "lamb_shift_muD", "rd_electronic_2022_no_isotope_shift", "deuterium spectroscopy alone, CODATA 2022 (no muonic data, no isotope shift)"),
    ("muHe3-scattering", "helion", "lamb_shift_muHe3", "rh_e_scattering_sick", "electron-helium-3 scattering, world data (Sick 2014)"),
]


def build(ctx):
    shared = ctx.pack_module("_muonic")
    typed, constants = shared.typed(ctx), shared.codata(ctx)
    muon = constants["muon mass energy equivalent in MeV"][0]
    cases = []
    for case_id, nucleus_name, shift_key, radius_key, what in CASES:
        nucleus = shared.NUCLEI[nucleus_name]
        mass = constants[nucleus["codata"]][0]
        measured, radius = typed[shift_key], typed[radius_key]
        radius_sigma = shared.total_sigma(radius)
        coefficient = shared.leading_finite_size_coefficient_mev_fm2(constants, muon, mass, nucleus["charge"])
        from_radius = abs(2.0 * coefficient * float(radius["value"]) * radius_sigma)
        experimental = math.hypot(float(measured["sigma"]), float(measured.get("sigma_theo", 0.0)))
        cases.append({
            "id": case_id,
            "inputs": {"nuclear_charge": nucleus["charge"], "nuclear_mass_mev": mass, "lepton_mass_mev": muon,
                       "nuclear_charge_radius_fm": float(radius["value"])},
            "targets": {"lamb_shift_mev": float(measured["value"])},
            "sigma": {"lamb_shift_mev": math.hypot(experimental, from_radius)},
            "meta": {"radius_from": what, "radius_sigma_fm": radius_sigma, "experimental_error_mev": experimental,
                     "error_from_radius_mev": from_radius, "leading_coefficient_mev_fm2": coefficient,
                     "radius_source": radius["where"], "measured_source": measured["where"]},
        })
    # Unscored questions: the same atom with a heavier and a lighter lepton, and a nucleus without typed theory.
    alpha_particle = shared.NUCLEI["alpha"]
    probe_inputs = [
        {"inputs": {"nuclear_charge": 2, "nuclear_mass_mev": constants[alpha_particle["codata"]][0], "lepton_mass_mev": muon,
                    "nuclear_charge_radius_fm": 1.7}, "n": {"lamb_shift_mev": 1}},
        {"inputs": {"nuclear_charge": 1, "nuclear_mass_mev": constants[shared.NUCLEI["proton"]["codata"]][0], "lepton_mass_mev": 0.5 * muon,
                    "nuclear_charge_radius_fm": 0.85}, "n": {"lamb_shift_mev": 1}},
    ]
    return {"cases": cases, "probe_inputs": probe_inputs}
