"""17 cases: Planck SZ bins (correlated), SPT SZ bins, and one case per absorption-line system."""


def build(ctx):
    shared = ctx.pack_module()
    # Unscored questions at redshifts nobody has measured: a theory answers them, a table does not.  They also
    # keep a theory whose answer does not depend on redshift from being mistaken for a table by the jitter probe.
    probes = [{"inputs": {"z": [redshift]}, "n": {"T_K": 1}} for redshift in (0.01, 4.5, 20.0)]
    return {"cases": shared.cmb_temperature_cases(ctx), "probe_inputs": probes}
