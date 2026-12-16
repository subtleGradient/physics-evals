"""Space quantization of an electron orbit with one quantum of angular momentum.

The orbit's angular momentum is k h/2pi with k = 1 for the outer electron of silver in its normal
state.  In a field its projection on the field direction is m h/2pi with m = -k ... k, all values
allowed: three orientations.  An orbiting electron has magnetic moment e/2m times its angular
momentum, so the moment along the field is m Bohr magnetons.  A beam splits into 2k + 1 = 3 beams:
two deflected with one magneton each way, one undeflected."""
from pe_theory import Abstain, observable

QUANTA = {"silver": 1, "hydrogen": 1}


@observable("atomic_beam.magnetic_splitting")
def magnetic_splitting(inputs, ctx):
    atom = inputs["atom"]
    if atom not in QUANTA:
        raise Abstain(f"out of scope: the orbit of the outer electron of {atom} is not specified in this model")
    k = QUANTA[atom]
    answers = {}
    if "beam_components" in ctx.outputs:
        answers["beam_components"] = 2.0 * k + 1.0
    if "moment_along_field_bohr_magnetons" in ctx.outputs:
        answers["moment_along_field_bohr_magnetons"] = [float(k)] * ctx.outputs["moment_along_field_bohr_magnetons"].get("n", 1)
    return answers
