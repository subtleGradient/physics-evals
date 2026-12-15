"""Tensor-vector-scalar gravity (Bekenstein 2004), from what Will (arXiv:1403.7377, Sect. 3.3.5) states.

Three gravitational fields: an "Einstein" metric gt, a unit timelike vector u and a scalar phi.  The
action for gravity is the Einstein-Hilbert action of gt.  Matter, light included, couples to the
physical metric

    g = exp(-2 phi) gt - 2 u u sinh(2 phi)                                   (Will, Eq. 48)

and to nothing else.  The scalar's action contains a free function F whose derivative mu is 1 at
high accelerations and nearly 0 below a0, which is how the theory contains MOND.

Two consequences are used by the modules of this theory.

  * Weak static field, u along time.  With gt = diag(-(1 + 2 V), (1 - 2 V)) for the Newtonian
    potential V of the visible matter (in units of c^2), Eq. 48 gives

        g_00 = -exp(2 phi) (1 + 2 V) ,      g_ij = exp(-2 phi) (1 - 2 V) delta_ij :

    bodies fall in V + phi, and light is bent and delayed by the same V + phi in both g_00 and
    g_ij (post-Newtonian gamma = 1).  The scalar is the whole "dark matter" of a galaxy, for light
    exactly as for stars.
  * Gravitational waves are waves of gt and travel on ITS null cone; light travels on the null
    cone of g.  Along a ray, dx/dt = exp(2 phi)(1 + 2 V) for light and (1 + 2 V) for the wave: the
    wave is not delayed by the scalar part of a galaxy's potential and light is.

    Locally c_light / v_gw - 1 = exp(2 phi) - 1, negative inside a potential well (dynamics.py integrates it
    along the path of GW170817).

This file holds the argument only; it defines nothing that runs.
"""
