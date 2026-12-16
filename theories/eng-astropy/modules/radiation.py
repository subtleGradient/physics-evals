"""astropy.modeling's BlackBody and astropy.constants answering the black-body question.

The library carries the 2018 CODATA constants; the Stefan-Boltzmann constant and Wien's displacement
constant are not measured here and not declared to the harness: that is what the flag 'library' means.
"""
from pe_theory import observable, Abstain

try:
    import astropy.units as u
    from astropy.constants import sigma_sb
    from astropy.modeling.models import BlackBody
except Exception as error:  # the virtualenv is absent
    BlackBody = None
    _WHY = f"library not installed: astropy ({type(error).__name__}); see docs/ENGINEERING.md"


@observable("blackbody.radiation")
def blackbody(inputs, ctx):
    if BlackBody is None:
        raise Abstain(_WHY)
    answer = {}
    if "net_emitted_power_w_m2" in ctx.outputs:
        hot, cold = inputs["hot_temperature_k"] * u.K, inputs["cold_temperature_k"] * u.K
        answer["net_emitted_power_w_m2"] = (sigma_sb * (hot ** 4 - cold ** 4)).to_value(u.W / u.m ** 2)
    if "peak_wavelength_m" in ctx.outputs:
        answer["peak_wavelength_m"] = BlackBody(temperature=inputs["temperature_k"] * u.K).lambda_max.to_value(u.m)
    return answer
