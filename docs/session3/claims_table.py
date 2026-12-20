"""Writes docs/CLAIMS.md from the 'claims:' blocks of the theory manifests.  Run from the repository root:

    python3 docs/session3/claims_table.py            # write docs/CLAIMS.md
    python3 docs/session3/claims_table.py --check    # write nothing; fail if a typed share is stale or the file is

tests/test_claims_table.py calls stale_shares() so that a share typed before a parameter changed fails the suite.

Nothing is typed here: every cell of the table is read from theories/<name>/theory.yaml."""
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness import ledger  # noqa: E402

# The rows whose block was written by the helper 'claims-existing' in session 3 (rows that existed before that
# evening and had no block).  Every other block was written by the row's own author.
SESSION3_EXISTING = """asymptotic-safety bohr bohr-lean brans-dicke chaplygin-gas classical-fluid conformal-gravity
dark-matter-emulator defect-count-gravity dirac eddington eds einstein-aether einstein-aether-2008 ether-lattice
ether-lorentz ether-rigid fluid3d-river fluid3d-sink koide liquid-drop loop-quantum-gravity lqg-linear-dispersion
maccullagh-ether milne mond mond-simple-mu multiple-point-principle newton newton-sound nn-spin-independent nordstrom
polarizable-vacuum quantum-mechanics quark-model-no-colour regge-simple-pole rh-ct sm-lowest-order
sm-massless-neutrinos starobinsky-inflation status-quo string-theory su5-gut superfluid-dark-matter susy-gut
susy-mssm susy-mssm-tree teves tired-light tribimaximal-mixing verlinde-emergent w0wa-cdm""".split()

# The extraction of the collaborator's theory (the frozen row and its two variants) carries no block: the table says
# that this is deliberate.  Any other row without a block is printed as 'no claims block'.
NO_BLOCK_BY_DESIGN = ["asymmetric-tensor", "asymmetric-tensor-isotropic", "asymmetric-tensor-tables"]

# Rows whose typed shares follow from declared parameters; the script recomputes them and says so in the file.
FLAT_LCDM = ["lambda-cdm",           # turn 5: string-theory, loop-quantum-gravity, lqg-linear-dispersion and
             "superfluid-dark-matter", "w0wa-cdm",  # asymptotic-safety no longer fit a background, so they type no share          # dark energy = 1 - Omega_m, dark matter = Omega_m - Omega_b
             "swampland-quintessence", "strained-spacetime"]  # the same two shares: their dark-energy term is a field or an
#                                                               elastic energy, and the matter they fit is mostly not baryons
ONE_DARK_COMPONENT = ["chaplygin-gas", "eds", "rh-ct"]       # everything but the baryons: 1 - Omega_b


def recomputed_shares(name):
    """The shares of one row from its declared parameters and the baryon density the acoustic-scale eval supplies."""
    from harness import theory
    parameters = {parameter["name"]: parameter.get("value") for parameter in theory.load_manifest(name)["parameters"]}
    planck = yaml.safe_load((ROOT / "data/planck-2018/cmb_summary.yaml").read_text(encoding="utf-8"))["planck_2018_vi"]
    omega_b = planck["omega_b_h2"]["value"] / (parameters["H0_km_s_mpc"] / 100.0) ** 2
    if name in FLAT_LCDM:
        return [1 - parameters["Omega_m"], parameters["Omega_m"] - omega_b]
    return [1 - omega_b]


def agrees(typed, fresh):
    """Typed shares (three decimals) against recomputed ones: the same count, each within half a unit of the third decimal."""
    return len(typed) == len(fresh) and all(abs(a - b) < 0.00051 for a, b in zip(typed, fresh))


KIND_ORDER = ["established", "alternative", "continuum", "historical", "engineering"]


def one_line(text):
    return " ".join(str(text).split())


def sentence(text):
    """The text on one line, ending in exactly one full stop."""
    text = one_line(text)
    text = text[:1].upper() + text[1:]
    return text if text.endswith((".", "?", "!")) else text + "."


def share_text(normal):
    share = normal["unseen_share"]
    return "not addressed" if share is None and not normal["unseen"] else "no share stated" if share is None else f"{100 * share:.1f}%"


def render():
    """(the text of docs/CLAIMS.md, rows with claims, rows without, rows whose typed shares no longer follow from their parameters)."""
    rows, missing = [], []
    for path in sorted((ROOT / "theories").glob("*/theory.yaml")):
        name = path.parent.name
        if name.startswith("_"):
            continue
        manifest = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if not manifest.get("claims"):
            missing.append(name)
            continue
        rows.append((name, manifest, manifest["claims"], ledger.normal_claims(manifest)))
    rows.sort(key=lambda row: (KIND_ORDER.index(row[1].get("kind")) if row[1].get("kind") in KIND_ORDER else len(KIND_ORDER), row[0]))

    out = []
    add = out.append
    add("# What each theory says about what has not been tested")
    add("")
    add("This file is generated by docs/session3/claims_table.py from the claims: block at the end of each")
    add("theories/<name>/theory.yaml.  Do not edit it by hand: edit the manifest and run the script again.")
    add("The blocks are declarations, not scores.  No eval reads them and no verdict depends on them.")
    add("")
    add("## How to read it")
    add("")
    add("- **Faster than light.** allowed: the theory contains an influence, a wave or a body that can outrun light,")
    add("  whether or not it can carry a message (the note in the manifest says which).  forbidden: nothing leaves the")
    add("  light cone.  unspecified: the theory has no statement, usually because it is not a theory of space and time.")
    add("- **Dimensions.** Space + time dimensions the theory needs.  Rows that say nothing about dimensions are")
    add("  written 3+1 with the note 'assumed, not claimed'.")
    add("- **Entanglement.** real: the theory contains states of two systems that are not a pair of single-system states,")
    add("  and takes the measured correlations at face value.  denied: it holds that such correlations have a local")
    add("  explanation.  unspecified: a classical theory, or a formula with no statement.")
    add("- **Unseen.** What the theory needs to exist that has not been observed directly.  The share is the fraction of")
    add("  the energy budget of the universe today that the item makes up, where the row's own declared parameters")
    add("  give one.  'no share stated' means the row posits something unseen and gives no number; 'not addressed'")
    add("  (the key energy_budget: not addressed) means the row says nothing about the content of the universe, which is")
    add("  not the same as positing nothing; 0.0% means the row answers questions about galaxies or the universe and")
    add("  invokes nothing unseen to do so.  A zero is what a theory invokes, not what it has been shown to explain:")
    add("  the board's verdicts say the second.")
    add("- **Unexplained.** What the row leaves open in its own field.  Not summed by anything.")
    add("- **Untested predictions.** 'Untested' means that no eval on this board decides it.  Where the world has")
    add("  already decided, the line says so.  An empty list comes with a note that says why.")
    add("- **Source.** A reference already in the manifest, a textbook statement, or 'our reading'.  'From memory'")
    add("  marks theoretical content recalled without the source on this machine.  No measured number in these blocks")
    add("  is recalled: every share is computed from parameters declared in this repository.")
    add("")
    add("## How the shares are computed")
    add("")
    add("For flat Lambda-CDM as the row lambda-cdm fits it: dark energy = 1 - Omega_m, cold dark matter = Omega_m - Omega_b,")
    add("with Omega_b = omega_b_h2 / h^2.  Omega_m and H0 are the row's fitted parameters")
    add("(theories/lambda-cdm/observables.d/_shared.yaml); omega_b_h2 is the baryon density that the evals")
    add("cosmology/planck2018-acoustic-scale and cosmology/desi-dr2-bao-absolute supply as an input")
    add("(data/planck-2018/cmb_summary.yaml).  Radiation, below 0.1%, is neglected.  Rows that borrow that background")
    add("(string-theory, loop-quantum-gravity, asymptotic-safety and others) carry the same two shares, flagged as")
    add("borrowed: their cosmology answers need the dark sector as much as lambda-cdm's do.  Rows with their own")
    add("background (chaplygin-gas, w0wa-cdm, eds, rh-ct) use their own fitted H0 and parameters in the same formulas,")
    add("so small differences between them reflect the fitted H0, not a different claim.")
    add("")
    counts = {}
    for name, manifest, claims, normal in rows:
        counts[normal["ftl"]] = counts.get(normal["ftl"], 0) + 1
    extra = [name for name, manifest, claims, normal in rows if (normal["space"] or 3) != 3 or (normal["time"] or 1) != 1]
    allowed = [name for name, manifest, claims, normal in rows if normal["ftl"] == "allowed"]
    denied = [name for name, manifest, claims, normal in rows if normal["entanglement"] == "denied"]
    with_share = sorted(((normal["unseen_share"], name) for name, manifest, claims, normal in rows if normal["unseen_share"]), reverse=True)
    zero = [name for name, manifest, claims, normal in rows if normal["unseen_share"] == 0.0]
    add("### Check")
    add("")
    add("Recomputed by the script each time it runs; a line marked STALE means a fitted parameter changed after the")
    add("share was typed into the manifest, and the manifest must be corrected.")
    add("")
    add("| row | shares typed in the manifest | recomputed from its parameters | |")
    add("|---|---|---|---|")
    by_name = {name: normal for name, manifest, claims, normal in rows}
    stale = []
    for name in FLAT_LCDM + ONE_DARK_COMPONENT:
        if name not in by_name:
            continue                                               # a row that is gone (status-quo, removed in turn 5)
        typed = [item["share_of_energy_budget"] for item in by_name[name]["unseen"] if isinstance(item.get("share_of_energy_budget"), (int, float))]
        fresh = recomputed_shares(name)
        good = agrees(typed, fresh)
        if not good:
            stale.append(name)
        add(f"| {name} | {', '.join(f'{value:.3f}' for value in typed)} | {', '.join(f'{value:.4f}' for value in fresh)} | {'agrees' if good else 'STALE'} |")
    add("")
    add("## Tallies")
    add("")
    add(f"- {len(rows)} rows declare claims; {len(missing)} do not" + (f" ({', '.join(missing)})." if missing else "."))
    by_design = [name for name in missing if name in NO_BLOCK_BY_DESIGN]
    if by_design:
        add(f"- No claims block, deliberately: {', '.join(by_design)}.  asymmetric-tensor is the collaborator's own row and is")
        add("  frozen in this repository; the other two are a variant and a table of results of the same extraction.  Nobody")
        add("  here writes declarations on the collaborator's behalf.  The fork rows (asymmetric-tensor-fork and")
        add("  asymmetric-tensor-fork-plus-gr) carry blocks written here, and say so.")
    for name in missing:
        if name not in NO_BLOCK_BY_DESIGN:
            add(f"- {name}: no claims block.")
    add(f"- Faster than light: " + ", ".join(f"{key} {value}" for key, value in sorted(counts.items(), key=lambda item: str(item[0]))) + ".")
    add(f"- Allowed in: {', '.join(allowed)}.")
    add(f"- Dimensions other than 3+1: {', '.join(extra) if extra else 'none'}.")
    add(f"- Entanglement denied by: {', '.join(denied) if denied else 'none'}.")
    add(f"- A stated unseen share of the energy budget, largest first: " + ", ".join(f"{name} {100 * share:.1f}%" for share, name in with_share) + ".")
    add(f"- Zero (an empty unseen list and no 'energy_budget: not addressed'): {', '.join(zero) if zero else 'none'}.")
    add("  For a row that answers questions about galaxies or the universe (newton, mond, milne, general-relativity) the zero")
    add("  is a claim: it invokes nothing unseen there.  For a row about atoms, heat or a laboratory engine it only means")
    add("  that its author did not write 'energy_budget: not addressed'; read it as 'not addressed'.")
    add("")
    add("## The table")
    add("")
    add("A dagger marks a block written in session 3 by the helper claims-existing for a row that existed before;")
    add("every other block is its row author's.")
    add("")
    add("| theory | kind | faster than light | space+time | entanglement | unseen share | unseen ingredients | untested predictions |")
    add("|---|---|---|---|---|---|---|---|")
    for name, manifest, claims, normal in rows:
        dims = "–" if normal["space"] is None else f"{normal['space']}+{normal['time'] if normal['time'] is not None else 1}"
        mark = " †" if name in SESSION3_EXISTING else ""
        add(f"| [{name}](#{name}){mark} | {manifest.get('kind', '')} | {normal['ftl'] or '–'} | {dims} | {normal['entanglement'] or '–'} | "
            f"{share_text(normal)} | {len(normal['unseen'])} | {len(normal['untested_predictions'])} |")
    add("")
    add("## Row by row")
    for name, manifest, claims, normal in rows:
        add("")
        add(f"### {name}")
        add("")
        add(f"Kind: {manifest.get('kind', '')}." + (" Built in this repository." if manifest.get("built_here") else "")
            + (" Block written by claims-existing (session 3)." if name in SESSION3_EXISTING else ""))
        add("")
        dims = "not stated" if normal["space"] is None else f"{normal['space']} of space, {normal['time'] if normal['time'] is not None else 1} of time"
        add(f"- Faster than light: **{normal['ftl'] or 'not stated'}**." + (f" {sentence(claims['ftl_note'])}" if claims.get("ftl_note") else ""))
        add(f"- Dimensions: **{dims}**." + (f" {sentence(claims['dimensions_note'])}" if claims.get("dimensions_note") else ""))
        add(f"- Entanglement: **{normal['entanglement'] or 'not stated'}**." + (f" {sentence(claims['entanglement_note'])}" if claims.get("entanglement_note") else ""))
        if normal["unseen"]:
            add(f"- Unseen ({share_text(normal)}):")
            for item in normal["unseen"]:
                share = item.get("share_of_energy_budget")
                add(f"  - {one_line(item['name'])}" + (f": **{100 * share:.1f}%**" if isinstance(share, (int, float)) else "")
                    + (f" ({one_line(item['note'])})" if item.get("note") else ""))
        else:
            add(f"- Unseen: nothing ({share_text(normal)}).")
        if claims.get("unseen_note"):
            add(f"  - Note: {sentence(claims['unseen_note'])}")
        if claims.get("unexplained"):
            add("- Unexplained: " + sentence("; ".join(one_line(item) for item in claims["unexplained"])))
        if normal["untested_predictions"]:
            add("- Untested predictions:")
            for item in normal["untested_predictions"]:
                add(f"  - {sentence(item)}")
        else:
            add("- Untested predictions: none listed." )
        if claims.get("untested_note"):
            add(f"  - Note: {sentence(claims['untested_note'])}")
        add(f"- Source: {sentence(normal['source'] or 'not stated')}")
    return "\n".join(out) + "\n", rows, missing, stale


def stale_shares():
    """Rows whose typed shares of the energy budget no longer follow from their declared parameters."""
    return render()[3]


def main():
    text, rows, missing, stale = render()
    target = ROOT / "docs" / "CLAIMS.md"
    if "--check" in sys.argv:
        problems = []
        if stale:
            problems.append("STALE shares (a parameter changed after the share was typed): " + " ".join(stale))
        if not target.exists() or target.read_text(encoding="utf-8") != text:
            problems.append("docs/CLAIMS.md is not what the manifests give: run python3 docs/session3/claims_table.py")
        if problems:
            sys.exit("; ".join(problems))
        return
    target.write_text(text, encoding="utf-8")
    print(f"docs/CLAIMS.md: {len(rows)} rows with claims, {len(missing)} without: {' '.join(missing)}")
    if stale:
        sys.exit("STALE shares (a parameter changed after the share was typed): " + " ".join(stale))


if __name__ == "__main__":
    main()
