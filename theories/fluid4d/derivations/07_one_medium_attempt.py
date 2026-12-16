"""One medium, one set of equations: the attempt, scored on the cosmology pack and the galaxy pack together.

    python3 theories/fluid4d/derivations/07_one_medium_attempt.py > theories/fluid4d/derivations/07_output.txt

THE QUESTION.  Version 0.4 used the dark component twice in opposite ways: in cosmology (P5) it is five
sixths of the matter and gravitates; in galaxies (P6) it only multiplies the pull of the visible matter
and has no gravity of its own.  Is there one set of equations, with the cosmology's two numbers and
nothing per galaxy, that does both?

WHAT THE EQUATION OF STATE ALLOWS (checked in 08_static_response_of_a_fluid.py).
  1. A dark component that acts through gravity alone (P4 as written, one metric) and is a fluid with
     pressure P(X) (P5) has, at rest around a galaxy, a density that is a function of the local potential
     only.  Its rotation curve is set by the equation of state, not by the visible mass: no Tully-Fisher
     relation.  So P6 does not follow from P5.
  2. If the phase of the medium couples linearly to visible matter (which breaks the shift symmetry that
     P5 assumes) and the condensed phase has P ~ X^(3/2) (an exponent chosen to give flat rotation
     curves), the phonons add the force sqrt(a0 g_N) to g_N: the ADDITIVE law, with no interpolating
     function left to choose (Berezhiani and Khoury 2015, arXiv:1507.01019).
  3. That force does not act on light.  It does only if matter sees the metric
     g - (2 alpha Lambda phi / M_Pl)(gamma g + (1 + gamma) u u) with gamma = 1 exactly, a factor "not
     protected by any symmetry" (their Eq. 109-113 and the text below Eq. 111).
  4. Whatever the response, the dark component of P5 still exists and gravitates: (Omega_m - Omega_b)/Omega_b
     times the visible mass on average.  Its profile around a galaxy is not derived here.  Two bounds are
     scored: none of it inside the radius probed (halo_share 0), all of it inside (halo_share 1).

THE VARIANTS (laws in 07_variants/medium.py; a0 = c^2 sqrt(Lambda/3) / 2 pi from the cosmology's numbers
in all of them, as in 0.4; nothing is fitted here):

  0.4-union                 the Bose-form response, light follows, no halo     (what version 0.4 scored)
  0.4-with-its-halo         the same, plus the cosmic share of dark mass inside every radius
  phonon-light-blind        additive law for matter; light sees visible mass only          (published model, lower bound)
  phonon-light-blind-halo   additive law for matter; light sees visible + cosmic share     (published model, upper bound)
  phonon-tuned              additive law; light follows (gamma = 1); no halo inside
  phonon-tuned-halo         additive law; light follows; cosmic share inside every radius
  no-response               Newton from the visible mass alone (P5 with the dark mass outside every radius probed)
  no-response-halo          Newton from visible mass plus the cosmic share inside every radius (P5 alone, upper bound)

The cosmology cells are the same in every variant (P5 with Omega_m and H0) and are scored once.  Last, the
other half on its own: P6 kept and the dark matter of P5 dropped, i.e. the cosmology pack with
Omega_m = Omega_b.

The variants are run through the harness's own scoring (harness.run.run_cell, no probes) from temporary
copies of this theory.  The committed output was produced with the copies under theories/_tmp_f4d_*
(not listed by the harness, ignored by git, deleted at the end); at the reviewer's request the script
now builds them in a theories root of its own under the system's temporary directory, with a copy of
status-quo for the borrowed modules, so nothing appears in the repository while it runs.  One variant was
re-run this way and gave the same numbers.  The baryon density is read from the inputs of
cosmology/planck2018-acoustic-scale.

    python3 theories/fluid4d/derivations/07_one_medium_attempt.py phonon-tuned     # one variant only
"""
import pathlib
import shutil
import sys
import tempfile

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from harness import evalspec, paths, theory as theory_module  # noqa: E402
from harness.run import run_cell  # noqa: E402

SCRATCH = pathlib.Path(tempfile.mkdtemp(prefix="f4d_theories_"))
shutil.copytree(paths.THEORIES / "status-quo", SCRATCH / "status-quo", ignore=shutil.ignore_patterns("__pycache__", "derivations"))
paths.THEORIES = SCRATCH

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE.parent
KINEMATIC = ["galaxies/sparc-rotation-curves", "galaxies/sparc-rar-binned", "galaxies/sparc-btfr", "galaxies/sparc-outer-from-inner"]
LENSING = ["galaxies/kids-lensing-rar", "galaxies/lensing-rar-deprojected", "galaxies/lensing-btfr",
           "galaxies/lensing-circular-velocity", "galaxies/slacs-light-vs-matter"]
SOLAR = ["dynamics/solar-system-extra-acceleration"]
VARIANTS = {
    "0.4-union": dict(law="bose", light="follows", halo_share=0.0),
    "0.4-with-its-halo": dict(law="bose", light="follows", halo_share=1.0),
    "phonon-light-blind": dict(law="additive", light="blind", halo_share=0.0),
    "phonon-light-blind-halo": dict(law="additive", light="blind", halo_share=1.0),
    "phonon-tuned": dict(law="additive", light="follows", halo_share=0.0),
    "phonon-tuned-halo": dict(law="additive", light="follows", halo_share=1.0),
    "no-response": dict(law="none", light="follows", halo_share=0.0),
    "no-response-halo": dict(law="none", light="follows", halo_share=1.0),
}


def cosmology_parameters():
    return yaml.safe_load((SOURCE / "observables.d" / "cosmology.yaml").read_text())


def baryon_density():
    evaluation = evalspec.load("cosmology/planck2018-acoustic-scale")
    return float(evaluation.cases[0]["inputs"]["omega_b_h2"])


def build(name, settings, tracer, omega_m=None):
    """A temporary copy of the theory with the variant's galaxy and solar-system cells."""
    target = SCRATCH / f"f4d_{name}"
    if target.exists():
        shutil.rmtree(target)
    target.mkdir()
    shutil.copy(SOURCE / "main.py", target / "main.py")
    (target / "modules").mkdir()
    (target / "observables.d").mkdir()
    for module in ("cosmology.py", "gravity.py", "lorentz.py"):
        shutil.copy(SOURCE / "modules" / module, target / "modules" / module)
    for module in ("medium.py", "galaxies.py", "dynamics.py"):
        shutil.copy(HERE / "07_variants" / module, target / "modules" / module)
    manifest = yaml.safe_load((SOURCE / "theory.yaml").read_text())
    manifest["name"] = target.name
    (target / "theory.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False))
    cosmology = cosmology_parameters()
    if omega_m is not None:
        for parameter in cosmology["parameters"]:
            if parameter["name"] == "Omega_m":
                parameter["value"] = omega_m
    (target / "observables.d" / "cosmology.yaml").write_text(yaml.safe_dump(cosmology, sort_keys=False))
    for fragment in ("gravity.yaml", "lorentz.yaml", "dynamics.yaml"):
        shutil.copy(SOURCE / "observables.d" / fragment, target / "observables.d" / fragment)
    extra = [dict(name=key, value=value, status="postulated") for key, value in settings.items()]
    extra += [dict(name="tracer", value=tracer, status="postulated"),
              dict(name="omega_b_h2", value=baryon_density(), status="measured"),
              dict(name="upsilon_scatter_dex", value=0.1, status="measured")]
    observables = {key: dict(status="postulated", module="modules/galaxies.py") for key in
                   ("galaxy.rotation_curve", "galaxy.radial_acceleration", "galaxy.tully_fisher",
                    "lensing.galaxy_acceleration", "lensing.mass_ratio")}
    (target / "observables.d" / "galaxies.yaml").write_text(yaml.safe_dump(
        dict(constants=["c", "pc"], parameters=extra, observables=observables), sort_keys=False))
    return target


def score(name, eval_id):
    manifest = theory_module.load_manifest(name)
    result, _ = run_cell(manifest, evalspec.load(eval_id), probes=False)
    summary = result["score"]["all"]
    if summary["verdict"] in ("ABSTAIN", "ERROR"):
        reason = next((row.get("reason", "") for row in result["score"]["per_case"] if row["status"] != "ok"), "")
        return f"{summary['verdict']:8s} {reason[:70]}"
    return f"{summary['verdict']:8s} closeness {100 * summary['closeness']:6.1f}%  chi2/dof {summary['chi2_per_dof']:10.4g}"


def main():
    omega_b_h2 = baryon_density()
    cosmology = {p["name"]: p["value"] for p in cosmology_parameters()["parameters"]}
    omega_b = omega_b_h2 / (cosmology["H0_km_s_mpc"] / 100.0) ** 2
    print(f"Omega_m = {cosmology['Omega_m']}, H0 = {cosmology['H0_km_s_mpc']}, omega_b h^2 = {omega_b_h2} (eval input): "
          f"Omega_b = {omega_b:.4f}, dark to visible = {(cosmology['Omega_m'] - omega_b) / omega_b:.2f}")
    built = [SCRATCH]
    only = sys.argv[1:]
    try:
        if only:
            raise StopIteration
        print("\nCOSMOLOGY PACK, the same in every variant (P5 with the two fitted numbers)")
        reference = build("cosmo", VARIANTS["0.4-union"], "matter")
        cosmology_evals = [eval_id for eval_id in evalspec.discover() if eval_id.startswith("cosmology/")]
        for eval_id in cosmology_evals:
            print(f"  {eval_id:44s} {score(reference.name, eval_id)}")
        print("\nCOSMOLOGY PACK with the dark matter of P5 dropped (Omega_m = Omega_b; the half that keeps P6 alone)")
        baryons_only = build("baryons", VARIANTS["0.4-union"], "matter", omega_m=round(omega_b, 4))
        for eval_id in cosmology_evals:
            print(f"  {eval_id:44s} {score(baryons_only.name, eval_id)}")
    except StopIteration:
        pass
    try:
        for name, settings in VARIANTS.items():
            if only and name not in only:
                continue
            print(f"\nVARIANT {name}: {settings}")
            for tracer, evals in (("matter", KINEMATIC + SOLAR), ("light", LENSING)):
                directory = build(name, settings, tracer)
                for eval_id in evals:
                    print(f"  {tracer:6s} {eval_id:44s} {score(directory.name, eval_id)}", flush=True)
    finally:
        for directory in built:
            shutil.rmtree(directory, ignore_errors=True)


if __name__ == "__main__":
    main()
