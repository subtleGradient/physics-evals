"""Two cases, two techniques: is the constant of gravitation changing now?"""


def build(ctx):
    shared = ctx.pack_module()
    own = shared.own(ctx, "sep_gdot_frames")["will2014"]
    hubble = float(own["hubble_constant_km_s_mpc"][0])
    llr, llr_sigma = shared.load(ctx, "llr")["biskupek2021"]["gdot_over_g_per_yr"]
    mars, mars_sigma = (1.0e-13 * value for value in own["gdot_table_5_1e-13_per_yr"]["mars_ephemeris"])
    loss = own["solar_mass_loss_per_yr"]
    rows = [
        ("lunar-laser-ranging-2021", "earth-moon orbit", llr, llr_sigma, {}),
        ("mars-ephemeris", "planetary orbits", mars, mars_sigma,
         {"solar_mass_loss_per_yr": loss["radiation_and_neutrinos"] + loss["solar_wind"]}),
    ]
    cases = []
    for case_id, system, value, sigma, meta in rows:
        cases.append({
            "id": case_id,
            "inputs": {"system": system, "hubble_constant_km_s_mpc": hubble},
            "targets": {"gdot_over_g_per_yr": value},
            "sigma": {"gdot_over_g_per_yr": sigma},
            "meta": dict(meta, hubble_rate_per_yr=own["hubble_rate_per_yr"], sigma_over_hubble_rate=sigma / own["hubble_rate_per_yr"]),
        })
    return {"cases": cases}
