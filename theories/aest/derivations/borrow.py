#!/usr/bin/env python3
"""Writes modules/borrowed.py and observables.d/borrowed.yaml of theories/aest.

    python3 theories/aest/derivations/borrow.py

Where Skordis and Zlosnik (arXiv:2007.00082) say their theory reduces to general relativity, to a
Lambda-CDM-like background, or to the MOND law, the answers are those theories', borrowed unchanged:
general relativity's and flat Lambda-CDM's from theories/status-quo (entries copied from
theories/lambda-cdm/observables.d/borrowed.yaml), MOND's from theories/mond (entries copied from
theories/mond/theory.yaml).  Each entry gets the page of the statement that licenses the borrowing.
"""
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
THEORIES = HERE.parent

GR = ("requirement (i), p.1: the theory 'must return to GR (hence Newtonian gravity) when grad Phi >> a0 in quasistatic "
      "situations'; p.2: by tracking or screening of the scalar, through the parameter lambda_s.  A requirement the action is "
      "built to meet, not a computed post-Newtonian limit: the source notes that corrections 'are constrained at Mercury's "
      "orbit to less than ~1e-4' and does not compute them")
MATTER = ("p.3: matter fields 'couple only to g_mu_nu'; p.1: relativistic MOND theories 'should obey ... the Einstein "
          "equivalence principle'.  Our reading: local physics of matter and light is as in general relativity")
FLRW = ("p.3: 'The theory just presented was constructed to lead to a FLRW universe resembling Lambda-CDM': the scalar's "
        "energy density scales as 1/a^3 with a pressure that must stay small ('w < ~0.02 at a ~ 1e-4', p.3), and 'the usual FLRW equations are "
        "satisfied'; the cosmological constant 'remains a freely specifiable parameter, just as in Lambda-CDM' (p.2).  The "
        "dust-like density 'is not (classically) predicted' (p.3): Omega_m is fitted, as in Lambda-CDM")
MOND = ("p.3, Eq. (6) and the text after it: in the quasistatic weak field the action reduces to the MOND template (2) for "
        "r < r_C ~ (r_M mu^-2)^(1/3), with mu^-1 > ~1 Mpc; the function J (the interpolating function) is left free, and the "
        "one used is that of theories/mond.  Beyond r_C the solution is 'oscillatory'; taken here in the limit mu -> 0")
RADIATION = ("p.3: 'the usual perturbed Boltzmann equations for baryon, photons and neutrinos' are kept, 'since they couple only to "
             "g_mu_nu'; the scalar field is built to behave as dust, not as radiation (its pressure is 'w < ~0.02 at a ~ 1e-4').  So the "
             "radiation besides light is the Standard Model's three neutrino species, as in Lambda-CDM")
CLOCKS = ("p.3: 'the usual FLRW equations are satisfied' and matter fields 'couple only to g_mu_nu': light then travels on the null "
          "geodesics of a Robertson-Walker metric, and an interval between two signals stretches with the wavelength, (1 + z), whatever "
          "the expansion history (the same ground on which cosmo.cmb_temperature is borrowed).  Our reading: the source does not "
          "treat supernova light curves")
LENS = "p.3: 'Since Psi = Phi, (6) leads to the right lensing whenever the solution for Phi mimics DM'"

STATUS_QUO = {
    "modules/gravity.py": {"orbit.perihelion_advance": GR, "light.deflection": GR, "light.shapiro_delay": GR, "clock.gravitational_redshift": GR},
    "modules/lorentz.py": {"freefall.eotvos_parameter": MATTER, "lorentz.light_speed_anisotropy": MATTER, "lorentz.electron_kinetic_anisotropy": MATTER,
                           "lorentz.doppler_two_laser_resonance": MATTER, "lorentz.photon_time_of_flight": MATTER},
    "modules/cosmology.py": {"cosmo.distance_modulus": FLRW, "cosmo.distance_modulus_absolute": FLRW, "cosmo.bao": FLRW, "cosmo.bao_absolute": FLRW,
                             "cosmo.hubble_rate": FLRW, "cosmo.cmb_temperature": FLRW, "cosmo.cmb_acoustic_scale": FLRW},
    "modules/relativistic_species.py": {"cosmo.relativistic_species": RADIATION},
    # added by fixer-2 (session 3, at the lead's word): the stretch of intervals with redshift is the metric's
    "modules/time_dilation.py": {"cosmo.time_dilation": CLOCKS},
}
POSTULATED = {"orbit.perihelion_advance", "light.deflection", "light.shapiro_delay", "clock.gravitational_redshift"}
IMPLIED = {"cosmo.time_dilation"}      # worked out here from what the source states, not stated by it: drawn as implied
MOND_OBSERVABLES = {"galaxy.rotation_curve": MOND, "galaxy.radial_acceleration": MOND, "galaxy.tully_fisher": MOND,
                    "lensing.galaxy_acceleration": LENS, "lensing.mass_ratio": LENS}


def main():
    lcdm = yaml.safe_load((THEORIES / "lambda-cdm" / "observables.d" / "borrowed.yaml").read_text())
    mond = yaml.safe_load((THEORIES / "mond" / "theory.yaml").read_text())
    observables = {}
    for names in STATUS_QUO.values():
        for name, why in names.items():
            entry = dict(lcdm["observables"].get(name) or {"status": "postulated", "borrows": "status-quo",
                                                           "note": "borrowed unchanged from theories/status-quo (modules/relativistic_species.py): the declared N_eff"})
            entry["module"] = "modules/borrowed.py"
            if name in POSTULATED:
                entry["status"] = "postulated"
            if name in IMPLIED:
                entry["stated"] = False
            entry["from"] = [why] + list(entry.get("from", []))
            observables[name] = entry
    for name, why in MOND_OBSERVABLES.items():
        entry = dict(mond["observables"][name])
        entry.update(module="modules/borrowed.py", borrows="mond", status="derived" if name.startswith("lensing") else "postulated")
        entry["from"] = [why] + [str(item) for item in entry.get("from", [])]
        observables[name] = entry
    parameters = [dict(p) for p in lcdm["parameters"] if p["name"] in ("Omega_m", "H0_km_s_mpc", "N_eff")]
    for p in parameters:
        if p["name"] == "Omega_m":
            p["note"] = ("here the density parameter of baryons plus the scalar field's dust-like energy (in place of cold dark matter), "
                         "which the theory does not predict.  " + p["note"])
    for p in mond["parameters"]:
        p = dict(p)
        p["note"] = "copied from theories/mond, whose module and interpolating function are borrowed; not refitted here.  " + " ".join(str(p.get("note", "")).split())
        parameters.append(p)
    fragment = {"constants": lcdm["constants"],
                "borrows": {"status-quo": sorted(STATUS_QUO), "mond": ["modules/galaxies.py"]},
                "parameters": parameters, "observables": observables}
    (HERE / "observables.d" / "borrowed.yaml").write_text(
        "# Generated by derivations/borrow.py; do not edit.\n" + yaml.safe_dump(fragment, sort_keys=False, width=120, allow_unicode=True))
    lines = ['"""Generated by derivations/borrow.py; do not edit."""', "from pe_theory import borrow", ""]
    lines += [f'borrow("status-quo", "{file}", only={sorted(names)!r})' for file, names in sorted(STATUS_QUO.items())]
    lines += ['borrow("mond", "modules/galaxies.py")']
    (HERE / "modules" / "borrowed.py").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
