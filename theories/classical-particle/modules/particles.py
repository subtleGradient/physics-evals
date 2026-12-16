"""Matter as classical particles: no waves, no quantised orientation, no discrete levels.

Postulates (README):
  P1  an electron or an atom is a particle with a definite path; where two paths are open, the arrivals are
      the sum of the arrivals by each;
  P2  an atom's magnetic moment comes from charge e of mass m in orbital motion, mu = (e / 2m) x angular
      momentum, and may point in any direction; in a beam from an oven all directions are equally likely;
  P3  an atom can take any amount of energy in a collision; in an elastic collision with a light particle a
      heavy atom takes almost none.
"""
from pe_theory import Abstain, observable


@observable("atom.beam_magnetic_deflection")
def beam_deflection(inputs, ctx):
    """P2.  An angular momentum of J units of hbar gives a moment of J Bohr magnetons (e hbar / 2m per unit).
    The force in a field gradient is proportional to the component of the moment along the field, mu cos(t);
    with directions uniform over the sphere cos(t) is uniform on [-1, 1]: the deflections fill one continuous
    band, densest nowhere but at no point empty, centred on the undeflected position.  The atoms pushed away
    from the pole are those with cos(t) > 0 (say), and their mean component is mu / 2."""
    moment = abs(inputs["total_j"])
    answer = {"number_of_beams": 1.0, "repelled_beam_moment_bohr_magnetons": 0.5 * moment}
    return {name: answer[name] for name in ctx.outputs}


@observable("atom.lande_g_factor")
def lande_g_factor(inputs, ctx):
    """P2.  The moment is e / 2m times the angular momentum whatever the orbit: in units of the Bohr magneton
    per unit of hbar the ratio is 1 for every level (Lorentz's normal Zeeman effect, Larmor's theorem)."""
    return {"g_factor": 1.0}


@observable("electron.inelastic_collision_spacing")
def inelastic_collision_spacing(inputs, ctx):
    """P3.  Electrons lose energy to heavy atoms in small amounts at every collision; the current rises
    smoothly with the accelerating potential.  There are no maxima whose spacing could be given."""
    raise Abstain("classical collisions give a current that rises smoothly with the potential: no periodic maxima, so no spacing; "
                  "the measured structure is outside what this picture can describe")


@observable("matterwave.two_slit_fringes")
def two_slit_fringes(inputs, ctx):
    """P1.  With both slits open the arrivals are the sum of the arrivals through each slit alone.  Each slit
    alone gives one broad maximum, and on a distant screen the two coincide (the slits are a fraction of a
    micrometre apart, the pattern is far wider): one maximum, no fringes, contrast zero."""
    answer = {"bright_fringes_in_central_envelope": 1.0, "fringe_visibility": 0.0, "both_over_sum_at_centre": 1.0}
    return {name: answer[name] for name in ctx.outputs}


@observable("matterwave.grating_first_order_angle")
def grating_first_order_angle(inputs, ctx):
    """P1.  Particles that pass a grating of slits travel on in straight lines: the beam behind the grating is
    the geometric shadow, with no side maxima at any angle.  The first-order angle is zero (no first order)."""
    return {"first_order_angle_rad": 0.0}
