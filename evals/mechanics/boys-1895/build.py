"""One case: the mean density of the Earth from Boys's quartz-fibre torsion balance (1895).

Boys measured G and obtained the Earth's density by dividing a constant, G times density =
36.7970e-8 in C.G.S. units (the surface gravity of a rotating ellipsoidal Earth, from Poynting's
figures), by his G.  The eval gives that constant and asks for the density his experiment finds.
The target is his adopted value and the error his own statement about its fourth figure.
"""

GRAM_PER_CM3_IN_KG_PER_M3 = 1000.0        # exact: the unit in which Boys states the density


def build(ctx):
    data = ctx.pack_module().load(ctx, "boys_1895")
    constant = data["g_times_density_cgs"]
    product = constant["value"] * 10.0 ** constant["exponent"]          # s^-2, the same number in SI
    result = data["result"]
    fourth_figure = 10.0 ** -3                                          # of 5.527
    statement = result["error_statement"]
    return {"cases": [{
        "id": "boys-1895",
        "inputs": {"newton_constant_times_earth_density_per_s2": product, "water_density_kg_m3": GRAM_PER_CM3_IN_KG_PER_M3},
        "targets": {"earth_density_over_water": result["density"]["value"]},
        "sigma": {"earth_density_over_water": statement["fourth_figure_outside"] * fourth_figure},
        "meta": {"g_cgs_as_published": result["g_cgs"]["value"] * 10.0 ** result["g_cgs"]["exponent"],
                 "product_check": result["g_cgs"]["value"] * result["density"]["value"],
                 "error_if_fourth_figure_off_by_one": statement["fourth_figure_likely"] * fourth_figure},
    }]}
