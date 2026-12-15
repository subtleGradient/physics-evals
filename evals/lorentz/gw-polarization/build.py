"""One case: the three polarization hypotheses without tensor modes, against pure tensor."""
import math

OUTPUTS = {"S": "no_tensor_scalar_only", "V": "no_tensor_vector_only", "VS": "no_tensor_vector_and_scalar"}


def build(ctx):
    shared = ctx.pack_module()
    log10_bayes, log10_error = shared.polarization_evidence(ctx)
    targets, sigma, meta = {}, {}, {"log10_bayes_factor_vs_tensor": log10_bayes, "log10_bayes_factor_error": log10_error}
    for key, output in OUTPUTS.items():
        # A theory in class X answers 1 for X: chi2 = (1/sigma)^2 = -2 ln B(X against tensor).
        targets[output] = 0.0
        sigma[output] = 1.0 / math.sqrt(2.0 * math.log(10.0) * -log10_bayes[key])
    case = {"id": "gwtc5-compact-binaries", "inputs": {"source_class": "compact binary coalescence"},
            "targets": targets, "sigma": sigma, "meta": meta}
    probes = [{"inputs": {"source_class": name}} for name in ("binary neutron star inspiral", "spinning neutron star (continuous wave)")]
    return {"cases": [case], "probe_inputs": probes}
