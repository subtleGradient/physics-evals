"""Measured binding energies of the excited levels 1s.nl of Li+, Be2+, B3+ (term values)."""

SPECTRA = (("Li II", 3), ("Be III", 4), ("B IV", 5))
LI_TRIPLET_CUTOFF = (3, 1)      # ASD: in Li II the J labels of triplets above 1s3p 3P (other than 3S) have no meaning


def usable(spectrum, n, l, multiplicity):
    """Levels that ASD's own notes say are well defined (see eval.yaml, theory_laden)."""
    if spectrum != "Li II":
        return True
    if l >= 3:
        return False
    if multiplicity == 3 and l > 0 and (n, l) > LI_TRIPLET_CUTOFF:
        return False
    return True


def build(ctx):
    shared = ctx.pack_module()
    cases = []
    for spectrum, z in SPECTRA:
        nuc = shared.nucleus(ctx, z)
        for n, l, multiplicity, j, term_value, uncertainty, merged, reference in shared.heliumlike_term_values(ctx, spectrum):
            if not usable(spectrum, n, l, multiplicity):
                continue
            cases.append({
                "id": f"{spectrum.replace(' ', '-')}-1s{n}{shared.L_LETTERS[l]}-{multiplicity}{shared.L_LETTERS[l].upper()}{j}",
                "inputs": shared.ionization_inputs(nuc, z, 2, n, l, multiplicity, j),
                "targets": {"ionization_energy_ev": term_value * shared.EV_PER_CM1},
                "sigma": {"ionization_energy_ev": uncertainty * shared.EV_PER_CM1},
                "meta": {"term_value_cm1": term_value, "unc_cm1": uncertainty, "rows_merged": merged, "reference": reference},
            })
    alpha_particle = shared.nucleus(ctx, 2)
    probes = [    # helium itself (ASD's excited helium levels are calculations, so they are asked but not scored) and C4+
        {"inputs": shared.ionization_inputs(alpha_particle, 2, 2, 2, 0, 3, 1)},
        {"inputs": shared.ionization_inputs(alpha_particle, 2, 2, 2, 0, 1, 0)},
        {"inputs": shared.ionization_inputs(alpha_particle, 2, 2, 2, 1, 3, 2)},
        {"inputs": shared.ionization_inputs(shared.nucleus(ctx, 6), 6, 2, 5, 4, 3, 5)},
    ]
    return {"cases": cases, "probe_inputs": probes}
