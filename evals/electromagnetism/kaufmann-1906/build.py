"""One case: the nine points of Kaufmann's 1906 curve for the beta rays of radium, as Planck re-reduced them.

Input, from the magnetic deflection alone: the magnetic rigidity H rho of each ray (momentum per unit
charge).  With Planck's constant field H and the circle through source, diaphragm and the point on
the plate (his eqs. 9, 10),  tan phi_1 = x1 z / ((x2 - x1) x2 + z^2),  rho = x1 / (2 sin phi_1).

Target, from the electric deflection: the speed of each ray over c.  Planck's eq. (18) gives the
electric deflection as a function of the path (fixed by z) divided by the speed, y = K(z) / q.  He
prints, for each z, the y that two theories predict together with the speed each assigns.  So
K(z)/c = beta y for either theory (the two agree to the rounding of the table, 0.1 to 0.3 %; the
mean is used), and the observed speed is that over the observed y.  No theory of the electron's
mass enters, and no value of e/m.
"""
import math

GAUSS_CM_TO_TESLA_M = 1.0e-6
RELATIVE_ERROR = "planck_on_the_fastest_rays"


def build(ctx):
    data = ctx.pack_module().load(ctx, "kaufmann_planck_1906")
    x1 = data["apparatus"]["diaphragm_x_cm"]["value"]
    x2 = data["apparatus"]["plate_x_cm"]["value"]
    field = data["apparatus"]["magnetic_field_gauss"]["value"]
    table = data["table"]
    columns = {name: table[name]["values"] for name in ("magnetic_deflection_cm", "u", "beta_sphere", "y_sphere_cm",
                                                       "beta_relative", "y_relative_cm", "y_observed_cm")}
    rigidity, speed, spread = [], [], []
    for z, b_s, y_s, b_r, y_r, y_obs in zip(columns["magnetic_deflection_cm"], columns["beta_sphere"], columns["y_sphere_cm"],
                                            columns["beta_relative"], columns["y_relative_cm"], columns["y_observed_cm"]):
        phi_1 = math.atan(x1 * z / ((x2 - x1) * x2 + z * z))
        rigidity.append(field * x1 / (2.0 * math.sin(phi_1)) * GAUSS_CM_TO_TESLA_M)
        speed.append(0.5 * (b_s * y_s + b_r * y_r) / y_obs)
        spread.append((b_s * y_s - b_r * y_r) / (b_s * y_s))
    relative = data[RELATIVE_ERROR]["value"] - 1.0
    return {"cases": [{
        "id": "kaufmann-1906-radium",
        "inputs": {"magnetic_rigidity_t_m": rigidity},
        "targets": {"speed_over_c": speed},
        "sigma": {"speed_over_c": [relative * value for value in speed]},
        "meta": {"magnetic_deflection_cm": columns["magnetic_deflection_cm"], "electric_deflection_observed_cm": columns["y_observed_cm"],
                 "planck_u_with_kaufmanns_e_over_m": columns["u"],
                 "planck_speed_sphere_theory": columns["beta_sphere"], "planck_speed_relative_theory": columns["beta_relative"],
                 "two_theory_columns_disagree_by": spread, "relative_error_assigned": relative},
    }]}
