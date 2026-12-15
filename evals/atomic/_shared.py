"""Data access shared by the atomic evals: NIST ASD tables, CODATA 2022, nuclear masses and radii.

Everything here is parsing and unit conversion.  The one piece of physics is
the definition of a nuclear mass from an atomic mass (nuclear_mass_u), which
uses E = m c^2 for the electron rest masses and their measured binding energy.
"""
import csv
import re

C_M_S = 299792458.0                    # exact (SI)
H_J_S = 6.62607015e-34                 # exact (SI)
E_C = 1.602176634e-19                  # exact (SI)
EV_PER_CM1 = H_J_S * C_M_S * 100.0 / E_C   # 1 cm^-1 in eV, exact in the 2019 SI

SPECTRA = {   # ASD name -> (file stem, Z, electrons, isotope the table refers to per NOTES.md, mass number)
    "H I": ("H_I", 1, 1, "1H", 1), "He I": ("He_I", 2, 2, "4He", 4), "Li II": ("Li_II", 3, 2, "7Li", 7),
    "Be III": ("Be_III", 4, 2, "9Be", 9), "B IV": ("B_IV", 5, 2, "11B", 11), "C V": ("C_V", 6, 2, "12C", 12),
}
L_LETTERS = "spdfghiklmnoqrtu"
SYMBOLS = {1: "H", 2: "He", 3: "Li", 4: "Be", 5: "B", 6: "C"}
# Isotope to which the ASD ionization energies refer: the one named in the level notes of the same
# element (NOTES.md); for hydrogen, 1H.
REFERENCE_ISOTOPE = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 12}


def _cell(text):
    """ASD writes every CSV cell as ="value"."""
    text = text.strip()
    if text.startswith('="') and text.endswith('"'):
        text = text[2:-1]
    return text.strip()


def _flag(prefix, suffix):
    pair = prefix + suffix
    if pair == "":
        return "measured"
    if pair == "[]":
        return "interpolated"
    if pair == "()":
        return "calculated"
    return "other:" + pair


def asd_levels(ctx, spectrum):
    """Rows of an ASD level table: dicts with configuration, term, j, level_cm1, unc_cm1, flag, reference."""
    stem = SPECTRA[spectrum][0]
    rows = []
    with open(ctx.data(f"nist-asd/levels/{stem}_levels_cm-1.csv"), newline="") as handle:
        reader = csv.reader(handle)
        header = [name.strip() for name in next(reader)]
        for raw in reader:
            record = dict(zip(header, (_cell(cell) for cell in raw)))
            try:
                level, uncertainty = float(record["Level (cm-1)"]), float(record["Uncertainty (cm-1)"])
            except ValueError:
                continue   # a few autoionizing rows of Be III have shifted columns; none is used
            rows.append({
                "configuration": record["Configuration"], "term": record["Term"], "j": record["J"],
                "level_cm1": level, "unc_cm1": uncertainty, "level_text": record["Level (cm-1)"],
                "flag": _flag(record["Prefix"], record["Suffix"]), "reference": record["Reference"],
            })
    return rows


def asd_ionization(ctx):
    """{(Z, electrons): {...}} from the ASD ionization-energy table."""
    table = {}
    with open(ctx.data("nist-asd/ionization/H-C_ionization_energies_eV.csv"), newline="") as handle:
        reader = csv.reader(handle)
        header = [name.strip() for name in next(reader)]
        for raw in reader:
            record = dict(zip(header, (_cell(cell) for cell in raw)))
            z, charge = int(record["At. num"]), int(record["Ion Charge"])
            table[(z, z - charge)] = {
                "spectrum": record["Sp. Name"], "ground_level": record["Ground Level"],
                "ionization_energy_ev": float(record["Ionization Energy (eV)"]),
                "unc_ev": float(record["Uncertainty (eV)"]),
                "flag": _flag(record["Prefix"], record["Suffix"]), "reference": record["References"],
            }
    return table


def asd_total_binding_ev(ctx):
    """{(Z, electrons): (total electronic binding energy in eV, uncertainty)}."""
    table = {}
    with open(ctx.data("nist-asd/ionization/H-C_total_binding_energies_eV.csv"), newline="") as handle:
        reader = csv.reader(handle)
        header = [name.strip() for name in next(reader)]
        for raw in reader:
            if len(raw) < 13 or not _cell(raw[0]).isdigit():
                continue
            record = dict(zip(header, (_cell(cell) for cell in raw)))
            z, charge = int(record["At. num"]), int(record["Ion Charge"])
            table[(z, z - charge)] = (float(record["Binding Energy (a) (eV)"]), float(record["Uncertainty (b) (eV)"]))
    return table


def hydrogenic_label(row):
    """(n, l, j) of a one-electron level row such as '2p', '2P*', '1/2'; None for the n-only rows and the limit."""
    match = re.fullmatch(r"(\d+)([a-z])", row["configuration"])
    if not match or "/" not in row["j"]:
        return None
    numerator, denominator = row["j"].split("/")
    return int(match.group(1)), L_LETTERS.index(match.group(2)), int(numerator) / int(denominator)


def codata(ctx):
    """{quantity name: (value, uncertainty, unit)} from the CODATA 2022 ASCII table; exact -> uncertainty 0."""
    table = {}
    started = False
    for line in ctx.data("codata-2022/codata_allascii.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("-----"):
            started = True
            continue
        if not started or not line.strip():
            continue
        name, value, uncertainty, unit = line[:60].strip(), line[60:85], line[85:110], line[110:].strip()
        value = value.replace(" ", "").replace("...", "")
        uncertainty = uncertainty.replace(" ", "")
        table[name] = (float(value), 0.0 if uncertainty == "(exact)" else float(uncertainty), unit)
    return table


def ame_atomic_mass_u(ctx, z, a):
    """Atomic mass (u) and uncertainty of the neutral atom from AME2020 (mass.mas20, fixed width)."""
    for line in ctx.data("ame2020/mass_1.mas20.txt").read_text().splitlines():
        if len(line) < 120 or not line[9:19].strip().replace(" ", "").isdigit():
            continue
        try:
            row_z, row_a = int(line[9:14]), int(line[14:19])
        except ValueError:
            continue
        if (row_z, row_a) == (z, a):
            fields = line[106:].replace("#", " ").split()
            micro_u = float(fields[0]) * 1e6 + float(fields[1])
            return micro_u * 1e-6, float(fields[2]) * 1e-6
    raise KeyError(f"nuclide Z={z} A={a} not in the AME2020 table")


def iaea_charge_radius_fm(ctx, z, a):
    with open(ctx.data("iaea-livechart/ground_states_all_nuclides_incl_charge_radii.csv"), newline="") as handle:
        for record in csv.DictReader(handle):
            if int(record["z"]) == z and int(record["z"]) + int(record["n"]) == a:
                return float(record["radius"]), float(record["unc_r"])
    raise KeyError(f"nuclide Z={z} A={a} not in the IAEA table")


def nucleus(ctx, z, a=None):
    """Mass (u) and rms charge radius (fm) of the bare nucleus, with where each number came from.

    proton, alpha particle: CODATA 2022 (mass in u; rms charge radius).
    7Li, 9Be, 11B, 12C: AME2020 atomic mass - Z m_e + (total electronic binding energy, NIST ASD)/c^2;
    rms charge radius from the IAEA table (Angeli & Marinova 2013).
    """
    a = a or REFERENCE_ISOTOPE[z]
    constants = codata(ctx)
    direct = {(1, 1): "proton", (2, 4): "alpha particle"}
    if (z, a) in direct:
        name = direct[(z, a)]
        mass, mass_unc, _ = constants[f"{name} mass in u"]
        radius, radius_unc, _ = constants[f"{name} rms charge radius"]
        return {"mass_u": mass, "mass_unc_u": mass_unc, "radius_fm": radius * 1e15, "radius_unc_fm": radius_unc * 1e15,
                "mass_source": "CODATA 2022", "radius_source": "CODATA 2022", "isotope": f"{a}{SYMBOLS[z]}"}
    atomic, atomic_unc = ame_atomic_mass_u(ctx, z, a)
    electron_u = constants["electron mass in u"][0]
    ev_per_u = constants["atomic mass constant energy equivalent in MeV"][0] * 1e6
    binding_ev = asd_total_binding_ev(ctx)[(z, z)][0]
    mass = atomic - z * electron_u + binding_ev / ev_per_u
    radius, radius_unc = iaea_charge_radius_fm(ctx, z, a)
    return {"mass_u": mass, "mass_unc_u": atomic_unc, "radius_fm": radius, "radius_unc_fm": radius_unc,
            "mass_source": "AME2020 atomic mass - Z m_e + NIST total electron binding energy",
            "radius_source": "IAEA LiveChart (Angeli & Marinova 2013)", "isotope": f"{a}{SYMBOLS[z]}"}


def one_electron_inputs(nuc, z, level, reference):
    """Inputs of atom.level_energy: level and reference are (n, l, j)."""
    return {
        "nuclear_charge": z, "nuclear_mass_u": nuc["mass_u"], "nuclear_charge_radius_fm": nuc["radius_fm"],
        "n": level[0], "l": level[1], "j": level[2],
        "ref_n": reference[0], "ref_l": reference[1], "ref_j": reference[2],
    }


def level_name(level):
    n, l, j = level
    return f"{n}{L_LETTERS[l]}{int(round(2 * j))}/2"


def hydrogen_measured_levels(ctx):
    """{(n, l, j): row} for the fine-structure levels of H I that ASD flags as experimental."""
    table = {}
    for row in asd_levels(ctx, "H I"):
        label = hydrogenic_label(row)
        if label and row["flag"] == "measured":
            table[label] = row
    return table


def light_nucleus(ctx, name):
    """Deuteron and helion for off-grid probe questions (CODATA masses; radii CODATA / IAEA)."""
    constants = codata(ctx)
    if name == "deuteron":
        return {"mass_u": constants["deuteron mass in u"][0], "radius_fm": constants["deuteron rms charge radius"][0] * 1e15}
    if name == "helion":
        return {"mass_u": constants["helion mass in u"][0], "radius_fm": iaea_charge_radius_fm(ctx, 2, 3)[0]}
    raise KeyError(name)


def ionization_inputs(nuc, z, electrons, n, l, multiplicity, j):
    """Inputs of atom.ionization_energy; (n, l) label the outer electron, (multiplicity, j) the level."""
    return {
        "nuclear_charge": z, "nuclear_mass_u": nuc["mass_u"], "nuclear_charge_radius_fm": nuc["radius_fm"],
        "electrons": electrons, "n": n, "l": l, "multiplicity": multiplicity, "j": j,
    }


def ground_ionization_case(ctx, z, electrons, table):
    """Case for the ground level of a one- or two-electron ion from the ASD ionization table."""
    row = table[(z, electrons)]
    nuc = nucleus(ctx, z)
    labels = (1, 0, 2, 0.5) if electrons == 1 else (1, 0, 1, 0)
    return {
        "id": row["spectrum"].replace(" ", "-"),
        "inputs": ionization_inputs(nuc, z, electrons, *labels),
        "targets": {"ionization_energy_ev": row["ionization_energy_ev"]},
        "sigma": {"ionization_energy_ev": row["unc_ev"]},
        "meta": {"flag": row["flag"], "reference": row["reference"], "isotope": nuc["isotope"],
                 "mass_source": nuc["mass_source"], "radius_source": nuc["radius_source"]},
    }


def heliumlike_term_values(ctx, spectrum):
    """Measured binding energies of excited 1s.nl levels of a two-electron ion, from its ASD level table.

    ASD tabulates level = (theoretical ionization limit) - (experimental term value); the term value, the
    measured quantity, is recovered as limit - level with the uncertainty ASD states "for the separation
    from the ionization limit".  Kept: bound levels of configuration 1s.nl whose reference is a published
    experimental source (code starting with L; codes starting with u are unpublished extrapolations).
    Rows of one configuration that share one tabulated value (an unresolved multiplet, or an unresolved
    singlet-triplet pair) make one case, labelled by the row of highest J among them.
    Returns [(n, l, multiplicity, j, term_value_cm1, uncertainty_cm1, rows merged, reference)].
    """
    rows = asd_levels(ctx, spectrum)
    limit = next(row for row in rows if row["term"] == "Limit")
    groups = {}
    for row in rows:
        match = re.fullmatch(r"1s\.(\d+)([a-z])", row["configuration"])
        if not match or row["level_cm1"] >= limit["level_cm1"] or not row["reference"].startswith("L"):
            continue
        if row["flag"] != "interpolated" or not re.fullmatch(r"[13][A-Z]\*?", row["term"]) or not row["j"].isdigit():
            continue
        n, l = int(match.group(1)), L_LETTERS.index(match.group(2))
        groups.setdefault((n, l, row["level_text"]), []).append(row)
    cases = []
    for (n, l, _), members in sorted(groups.items(), key=lambda item: item[1][0]["level_cm1"]):
        label = max(members, key=lambda row: int(row["j"]))
        cases.append((n, l, int(label["term"][0]), int(label["j"]), limit["level_cm1"] - label["level_cm1"],
                      max(row["unc_cm1"] for row in members), len(members), label["reference"]))
    return cases
