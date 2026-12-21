"""Bend libraries vendored into the SDK (sdk/bend/lib): what is there, and the check that keeps physics out of it.

A Bend row may import the vendored libraries without paying for them, as a Python row imports numpy and scipy: they
are part of the language runtime the harness supplies.  The price of that status is the rule that numpy and scipy are
held to (harness/theory.py, CONSTANT_LIBRARIES): a library given for free carries general mathematics and
infrastructure only, never a measured physical constant or a table of physical results.  Otherwise a row could
consume a constant without declaring it, or read an answer it is not charged for.

    sdk/bend/lib/<name>/      one vendored package: its library files as published, its LICENSE, and PROVENANCE
    sdk/bend/lib/hub/         BendHub packages the vendored ones import (Bend's own cache layout: 0x<hash>/ and
                              names/<package>@<version>); given to every build as $HOME/.bend/lib, so that those
                              imports resolve, hash-checked, without the network
    sdk/bend/lib/VENDORED.md  one line per package: source, commit, licence, what it provides, scan result
    sdk/bend/lib/ALLOW        reviewed exceptions to the scan, one per line: <relative path>:<literal or name>  # why

The scan (scan(), run by tools/vendor_bend.py and tests/test_bend.py) flags, in every .bend file under sdk/bend/lib,
comments removed:

  constant   a numeric literal with four or more significant digits whose leading digits agree with a measured
             constant the harness hands out (harness/constants.py), or one of a few common forms of them in other
             units (electron mass in MeV, hbar c in MeV fm, ...), at any power of ten
  name       an identifier that names a physical constant (speed_of_light, planck, boltzmann, avogadro, ...)

Flags are failures unless listed in ALLOW.  It also counts dense literals (five or more significant digits) per file,
for the reviewer: series coefficients and bit patterns are expected there, a table of measurements is not.
"""
import re
from pathlib import Path

from . import constants, metadata, paths, staging

LIB = paths.SDK / "bend" / "lib"
HUB = LIB / "hub"

# Measured values in the units they are usually typed in, beyond harness/constants.py's SI values.
OTHER_FORMS = {
    "m_e in MeV": 0.51099895, "m_p in MeV": 938.27208816, "m_n in MeV": 939.56542052, "m_mu in MeV": 105.6583755,
    "hbar c in MeV fm": 197.3269804, "1/alpha": 137.035999177, "m_u in MeV": 931.49410372, "Hartree in eV": 27.211386245,
    "Rydberg in eV": 13.605693122, "G in cgs": 6.6743e-8, "solar mass in kg": 1.98841e30, "H0 Planck": 67.4,
    "m_e c^2 in keV": 510.99895, "k_B in eV/K": 8.617333262e-5, "sigma Stefan-Boltzmann": 5.670374419e-8,
}
PHYSICS_NAMES = re.compile(
    r"(?i)\b\w*(?:speed_of_light|light_speed|planck|boltzmann|avogadro|newton_g|grav_const|gravitational_constant|hbar"
    r"|electron_mass|proton_mass|neutron_mass|fine_structure|rydberg|bohr_radius|codata|hubble|solar_mass|stefan"
    r"|elementary_charge|permittivity|permeability)\w*\b")


def _mantissa(value, digits):
    """The first 'digits' significant digits of |value| as a string."""
    text = f"{abs(float(value)):.{digits - 1}e}"
    return text.split("e")[0].replace(".", "")


def _references():
    found = {}
    for name, (value, *_rest) in constants.CONSTANTS.items():
        found[name] = value
    found.update(OTHER_FORMS)
    return {name: value for name, value in found.items() if value}


def _literals(text):
    code = metadata.BEND_NAT.sub(r"\1", text)
    code = metadata.QUOTED.sub(" ", code)
    return metadata.NUMBER.findall(code)


def allowed(root=LIB):
    entries = set()
    path = Path(root) / "ALLOW"
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.split("#", 1)[0].strip()
            if line:
                entries.add(line)
    return entries


def scan(root=LIB):
    """{'flags': [(relative path, kind, token, why)], 'dense': {relative path: count}, 'files': n} for every .bend file
    under root.  Flags already listed in root/ALLOW are left out."""
    root = Path(root)
    references = _references()
    exceptions = allowed(root)
    flags, dense, files = [], {}, 0
    for path in sorted(root.rglob("*.bend")):
        files += 1
        relative = path.relative_to(root).as_posix()
        text = staging._canonical(path, path.read_bytes())
        count = 0
        for literal in _literals(text):
            digits = metadata.significant_digits(literal)
            if digits >= 5:
                count += 1
            if digits < 4:
                continue
            try:
                value = float(literal)
            except ValueError:
                continue
            if value == 0:
                continue
            for name, reference in references.items():
                if _mantissa(value, 4) == _mantissa(reference, 4):
                    if f"{relative}:{literal}" not in exceptions:
                        flags.append((relative, "constant", literal, f"leading digits of {name} = {reference!r}"))
                    break
        for token in sorted(set(PHYSICS_NAMES.findall(text))):
            if f"{relative}:{token}" not in exceptions:
                flags.append((relative, "name", token, "names a physical constant"))
        if count:
            dense[relative] = count
    return {"flags": flags, "dense": dense, "files": files}
