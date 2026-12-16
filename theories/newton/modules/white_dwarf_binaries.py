"""Orbital decay of a binary from its masses, in Newton's theory.  Additive module (helper pk-gravity2b, session 3).

Two point masses under an instantaneous inverse-square attraction conserve energy and angular momentum.
The orbit is a fixed circle (or ellipse) and its period does not change, whatever the masses and whatever
the bodies are made of.  This is the same statement as this row's answer to binary.orbital_decay
(modules/dynamics.py), asked with other inputs.
"""
from pe_theory import observable


@observable("binary.orbital_decay_from_masses")
def orbital_decay_from_masses(inputs, ctx):
    return {"orbital_period_derivative": 0.0}
