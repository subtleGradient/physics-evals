"""Two cases, one per colliding cluster of 1E0657-56 (the Bullet Cluster): where the peak of the lensing mass map
lies relative to the brightest galaxy, given where the X-ray gas peak lies and how much gas and starlight there is
near each (Bradac et al. 2006, Tables 2 and 3; stellar masses from Clowe et al. 2006, Table 2).

The weak-lensing convergence shares of Clowe et al. (2006), a second, weaker reading of the same system, are in
each case's meta, not scored (the two papers share the lensing data)."""
import math

import yaml


def build(ctx):
    bradac = yaml.safe_load(ctx.data("bullet-cluster-2006/bradac2006.yaml").read_text(encoding="utf-8"))
    clowe = yaml.safe_load(ctx.data("bullet-cluster-2006/clowe2006.yaml").read_text(encoding="utf-8"))
    gas = {row["region"]: row for row in bradac["table3"]["rows"]}
    stars = {row["component"]: row for row in clowe["table2"]["rows"]}
    cases = []
    for key, name, gas_peak, galaxies, star_gal, star_gas in [
            ("main", "main-cluster", "main gas peak", "main southern cD", "main cluster BCG", "main cluster plasma"),
            ("sub", "subcluster", "sub gas peak", "sub BCG", "subcluster BCG", "subcluster plasma")]:
        offsets = bradac["table2"][key]
        mass_peak = offsets["mass_peak"]
        kg, sg = stars[star_gal]["kappa"]
        kp, sp = stars[star_gas]["kappa"]
        cases.append({
            "id": name,
            "inputs": {
                "gas_peak_offset_arcmin": [offsets["gas_peak"]["dx"], offsets["gas_peak"]["dy"]],
                "gas_mass_near_gas_peak_msun": gas[gas_peak]["m_gas"][0] * 1e13,
                "gas_mass_near_galaxies_msun": gas[galaxies]["m_gas"][0] * 1e13,
                "stellar_mass_near_gas_peak_msun": stars[star_gas]["m_star"][0] * 1e12,
                "stellar_mass_near_galaxies_msun": stars[star_gal]["m_star"][0] * 1e12,
                "kpc_per_arcmin": float(bradac["kpc_per_arcmin"]["value"]),
                "redshift": clowe["redshift"]["value"],
                "relative_velocity_kms": float(clowe["relative_velocity_kms"]["value"]),
            },
            "targets": {"lensing_peak_offset_arcmin": [mass_peak["dx"][0], mass_peak["dy"][0]]},
            "sigma": {"lensing_peak_offset_arcmin": [mass_peak["dx"][1], mass_peak["dy"][1]]},
            "meta": {"clowe2006_kappa_share_at_galaxies": [kg / (kg + kp),
                                                           math.hypot(kp / (kg + kp) ** 2 * sg, kg / (kg + kp) ** 2 * sp)],
                     "bradac2006_table3": [gas[gas_peak], gas[galaxies]]},
        })
    probes = [{"inputs": dict(cases[0]["inputs"], gas_peak_offset_arcmin=[0.5, -0.5]), "n": {"lensing_peak_offset_arcmin": 2}},
              {"inputs": dict(cases[1]["inputs"], gas_mass_near_galaxies_msun=4.2e12), "n": {"lensing_peak_offset_arcmin": 2}}]
    return {"cases": cases, "probe_inputs": probes}
