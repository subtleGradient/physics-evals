"""The Hall effect of classical charge carriers.

Postulates (J. J. Thomson, Conduction of Electricity through Gases, 2nd ed. 1906, Art. 127, printed pp. 244-245,
on the transverse electromotive force in a conductor carrying a current across a magnetic force H, 'analogous
to the Hall effect in metals'):

  C1  the current is carried by particles of charge e moving with an average velocity V along the current;
  C2  in the magnetic force each is pushed sideways by the mechanical force H e V;
  C3  the carriers pile up at the side until 'an electrostatic field ... will balance the effect of the
      mechanical forces arising from the magnetic field'.

For one kind of carrier, n per unit area of a sheet (our application; Thomson treats two kinds in a gas):
the balance is e Z = H e V, the current per unit width is n e V, so the transverse field over the current is

    R_Hall = H / (n e).

It depends on the field and on the number of carriers, and has no steps.  For two sheets the charge cancels
in the ratio:  R_a / R_b = (H_a / n_a) / (H_b / n_b).
"""
from pe_theory import observable


def hall_resistance_times_charge(field, carriers_per_area):
    return field / carriers_per_area


@observable("hall.plateau_resistance_difference")
def plateau_resistance_difference(inputs, ctx):
    a = hall_resistance_times_charge(inputs["magnetic_field_a_t"], inputs["carrier_density_a_per_m2"])
    b = hall_resistance_times_charge(inputs["magnetic_field_b_t"], inputs["carrier_density_b_per_m2"])
    return {"relative_resistance_difference": a / b - 1.0}
