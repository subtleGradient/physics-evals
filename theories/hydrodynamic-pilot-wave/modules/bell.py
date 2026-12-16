"""Two separated systems in pilot-wave hydrodynamics.

H1-H3 (README): each particle has a position, moves deterministically under the local slope of a wave that it
and its surroundings have generated, and the wave spreads through the medium at a finite speed.  When two
stations choose their settings so late that no wave can pass from one to the other before the outcomes are
fixed, each outcome is a function of the local setting and of what the particles and the medium carried from
the source.  That is a local hidden-variable theory, and its answer is the one the row local-hidden-variables
computes (Bell's model, which reaches the bound); the function is borrowed, not rewritten.

The walking-droplet Bell test of Papatryfonos et al. (arXiv:2208.08940) found S = 2.49 +- 0.04 with static
settings and stations coupled through the bath; the authors attribute it to that wave-mediated coupling.  The
experiments scored by quantum/bell-chsh close that channel, and this answer is for them.
"""
from pe_theory import borrow

borrow("local-hidden-variables", "modules/local_models.py", only=["bell.chsh"])
