"""Lorentz: the status quo's calculation, borrowed unchanged (see observables.d/lorentz.yaml)."""
from pe_theory import borrow

borrow("status-quo", "modules/lorentz.py", only=['freefall.eotvos_parameter', 'gw.polarization_content', 'lorentz.doppler_two_laser_resonance', 'lorentz.electron_kinetic_anisotropy', 'lorentz.light_speed_anisotropy', 'lorentz.photon_time_of_flight'])
