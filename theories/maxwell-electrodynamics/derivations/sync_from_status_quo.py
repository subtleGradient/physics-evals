#!/usr/bin/env python3
"""Write the generated files of the parts of the status quo.

    python3 theories/<part>/derivations/sync_from_status_quo.py              # write this part's files
    python3 theories/<part>/derivations/sync_from_status_quo.py --check      # fail if they are stale
    python3 theories/<part>/derivations/sync_from_status_quo.py --all        # every part, and docs/PARTS.md,
                                                                             # and this script copied to every part
    python3 theories/<part>/derivations/sync_from_status_quo.py --all --check

The same file sits in the derivations/ of every part named in CUT below (the parts of the status quo, and
theories/_patchwork, a fixture that staples other rows' answers together).  It reads the name of its own
directory.  A part answers with modules of theories/status-quo (and, where its own answer differs from the
status quo's, with a module of the historical row that holds that answer), borrowed and declared, and declines
the rest with a one-line reason.  Generated, never edited by hand:

    observables.d/borrowed.yaml       constants, parameters (copied with their status words) and
                                      observables of the borrowed modules, each flagged 'borrows'
    observables.d/out_of_scope.yaml   every other observable an eval asks for, declared so that the
                                      cell carries the reason instead of "not implemented"
    modules/borrowed.py               the borrow() calls
    modules/out_of_scope.py           the refusals
    docs/PARTS.md                     (with --all) which module of the status quo belongs to which part

Hand-written: theory.yaml (summary, claims, references), README.md.  Run --all again when status-quo changes a
parameter or gains a module; a module of the status quo that no part takes is listed by --all and in
docs/PARTS.md under "not yet assigned".
"""
import functools
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402
from harness import theory as theory_module  # noqa: E402

OPTICS_CLASSICAL = ["dielectric.liquid_index_from_gas", "dielectric.condensed_dispersion_from_gas", "gas.refractivity_extrapolation"]


def sq(module, *fragments, **more):
    """A take from theories/status-quo: modules/<module>.py with the constants and parameters of its fragment(s)."""
    return {"lender": "status-quo", "module": f"modules/{module}.py", "fragments": list(fragments) or [module], **more}


NO_QUANTUM = "out of scope: {who} is a classical theory of gravity and spacetime; it has no quantum theory of matter"
GR_NO_CHARGES = ("out of scope: {who} is a classical theory of gravity and spacetime; charges, currents and their field are "
                 "matter that it takes as given (rows maxwell-electrodynamics, standard-model)")
GR_NO_MATTER = ("out of scope: {who} is a classical theory of gravity and spacetime; it has no theory of the constitution "
                "of matter (row thermodynamics)")
GR_NO_DEGENERACY = ("out of scope: {who} supplies the gravity of the star but not the pressure of its degenerate electrons, "
                    "which is quantum statistics (row stellar-structure)")
G_INPUT = ("out of scope: the constant of gravitation is an input of {who}, taken from this experiment and its successors, "
           "not a prediction")
INPUTS = "out of scope: the matter content and Lambda are inputs to Einstein's equations, not predictions; see lambda-cdm"
NO_GRAVITY = "out of scope: the Standard Model contains no gravity"
SM_NOT_COMPUTED = "out of scope: no calculation of this quantity from the Standard Model exists in this repository"
SM_NUCLEI = ("out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is "
             "computed from the Standard Model (the status quo's answers are fitted models: row strong-phenomenology)")
SM_BULK = ("out of scope: the Standard Model gives the constituents and their forces; the behaviour of matter in bulk needs "
           "statistical mechanics as well (row thermodynamics)")
STRONG_ONLY = "out of scope: these are fitted models of nuclei and of hadron scattering and say nothing else"
KINEMATICS = ("out of scope: this row is the general framework of quantum theory (states, the Born rule, composite systems) "
              "with no Hamiltonian of any particular system; {what}")
THERMO = "out of scope: thermodynamics and statistical mechanics give the equilibrium and the fluctuations of many bodies whose mechanics is given; "
THERMO_NO_FIELDS = THERMO + "they contain no theory of gravity or of spacetime"
THERMO_NO_CONSTITUENTS = THERMO + "the atom, the nucleus and the particles are other rows (standard-model, strong-phenomenology)"
THERMO_NO_FORCES = THERMO + "the laws of the electromagnetic field and of the electron are other rows (maxwell-electrodynamics, standard-model)"
MAXWELL = "out of scope: classical electrodynamics (Maxwell's equations with the Lorentz force) "
MAXWELL_NO_GRAVITY = MAXWELL + "contains no gravity"
MAXWELL_NO_ATOM = MAXWELL + ("has no quantum of action and no stable atom (a bound charge radiates its energy away); "
                             "rows standard-model, strong-phenomenology")
MAXWELL_NO_SPIN = MAXWELL + ("has no electron spin and no quantized orientation; the answer of circulating classical charges "
                             "is the row classical-orbital-magnetism")
MAXWELL_NO_MATTER = MAXWELL + "takes the constitution of matter as given"
MAXWELL_BELL = MAXWELL + ("has no single quanta and no rule for a detector's clicks; as a local field theory it is bound by "
                          "Bell's inequalities, and the answers of that class are the rows semiclassical-radiation and "
                          "local-hidden-variables (both fail)")
SR = ["lorentz.light_speed_anisotropy", "lorentz.electron_kinetic_anisotropy", "lorentz.doppler_two_laser_resonance",
      "lorentz.photon_time_of_flight"]
TOTAL = "collider.total_cross_section"
NEWTONIAN_LIMIT = ["orbit.distance_from_period", "gravity.surface_fall_from_orbit"]
SOUND_IN_AIR = ["gas.sound_speed"]
ABERRATION = ["light.annual_aberration"]
FIZEAU = ["light.moving_medium_fringe_shift"]
GRAVITY_PACKS = ("gravity", "dynamics", "lorentz", "cosmology", "galaxies", "mechanics", "cross")
QUANTUM_PACKS = ("atomic", "nuclear", "particle", "quantum", "radiation")


def relativity(who, whole_dynamics):
    """The takes and reasons that general-relativity and lambda-cdm share."""
    dynamics = sq("dynamics") if whole_dynamics else sq("dynamics", exclude=["orbit.anomalous_acceleration"],
                                                        constants=["c", "day", "julian_year"])
    take = [sq("gravity"), dynamics, sq("lorentz"),
            # the weak-field, slow-motion limit (Newton's law), written by the status quo for the mechanics pack
            sq("history_mechanics", only=NEWTONIAN_LIMIT),
            # special relativity is general relativity without curvature: aberration and the addition of velocities
            sq("history_em", only=ABERRATION, constants=["c"]),
            sq("tabletop", only=FIZEAU, constants=["c"]),
            # light on the null geodesics of an expanding homogeneous metric: intervals stretch with the wavelength,
            # whatever the expansion history, so this needs none of the fitted cosmology
            sq("time_dilation"),
            # a pair of stars falling freely in the Galaxy: the uniform part of the external field cancels from the
            # relative motion (the strong equivalence principle; Newton's two-body problem in the limit)
            sq("wide_binaries"),
            # the same cancellation for the Sun and its planets: only the Galaxy's tide is left (Cassini's bound on Saturn)
            sq("external_field_quadrupole"),
            # the inverse-square law down to 52 micrometres: Poisson's equation of the linearized field equations.  The
            # module's second premise (no light boson coupled to bulk matter) is the Standard Model's; the part that
            # predicts the law of gravity is this one.  Doubt recorded in docs/session3/fixer-1.md.
            sq("short_range_gravity"),
            # the quadrupole formula for a pulsar with a white-dwarf companion, and no dipole radiation
            sq("white_dwarf_binaries"),
            # no dispersion of gravitational waves: the linearized field equations have no mass term and no length
            sq("gw_dispersion"),
            # no drift of the fine-structure constant: local position invariance, a postulate of the equivalence principle
            # (the Standard Model has the same zero by another postulate, constant couplings, and takes the module too)
            sq("constants_drift")]
    reasons = {pack: NO_QUANTUM.format(who=who) for pack in QUANTUM_PACKS}
    # A question of one of its own packs that the status quo does not answer yet, or answers in a module not yet
    # taken above, gets no generated reason (it shows as a plain abstention until someone assigns it): the
    # default reason, 'no quantum theory of matter', would be false there.
    reasons.update({pack: "" for pack in ("gravity", "dynamics", "lorentz", "cosmology", "galaxies")})
    reasons.update(electromagnetism=GR_NO_CHARGES.format(who=who), matter=GR_NO_MATTER.format(who=who),
                   mechanics=GR_NO_MATTER.format(who=who), cross=GR_NO_DEGENERACY.format(who=who))
    return take, reasons


# Two questions that need two parts of the status quo in one calculation.  No single part answers them; the status
# quo does, and that contrast is what these evals are for.
GR_NO_PLANCK = ("out of scope: {who} carries free photons along null geodesics, so a thermal spectrum keeps its form as the "
                "universe expands; the form itself, Planck's distribution, is quantum statistics of radiation, which it does "
                "not contain (row thermodynamics). The status quo answers with both")
GR_NO_MATTER_WAVES = ("out of scope: {who} is a classical theory of gravity and spacetime; it has no matter waves, and the "
                      "phase of an atom in the source's potential is quantum mechanics. The status quo answers with both")
QUANTUM_NO_SOURCE = ("out of scope: the phase of a matter wave in a given potential is in scope, but the potential of a source "
                     "mass is gravity, which this row does not contain. The status quo answers with both")
THERMO_NO_EXPANSION = ("out of scope: Planck's distribution at a given temperature is this row's (see blackbody.radiation); that "
                       "radiation released in the early universe still has that form today needs free photons in an expanding "
                       "metric, which is cosmology (row lambda-cdm). The status quo answers with both")


# Modules of the status quo that are deliberately in no part, with what they need; docs/PARTS.md lists them apart
# from modules nobody has looked at yet.
NO_SINGLE_PART = {
    "modules/cmb_spectrum.py": "Planck's distribution (thermodynamics) and free photons in an expanding metric (lambda-cdm) in one calculation",
    "modules/matter_wave_gravity.py": "the phase of a matter wave (quantum theory) in the field of a source mass (general relativity) in one calculation",
    "modules/nucleosynthesis.py": "the expansion rate of a universe filled with radiation (general relativity), the weak rates between neutrons "
                                  "and protons (standard-model) and the law of mass action (thermodynamics) in one calculation",
}
GR_NO_RATES = ("out of scope: {who} gives the expansion rate of the hot early universe; the rates that turn neutrons into protons "
               "and the fusion of nuclei are the Standard Model's and nuclear physics, which it does not contain. The status quo "
               "answers with all of them")
SM_NO_EXPANSION = ("out of scope: the weak rates between neutrons and protons are in scope, but how fast the universe expands and "
                   "cools is gravity, which this row does not contain. The status quo answers with both")


GR_TAKE, GR_REASONS = relativity("general relativity", whole_dynamics=False)
LCDM = "Lambda-CDM (general relativity with cold dark matter and a cosmological constant)"
LCDM_TAKE, LCDM_REASONS = relativity(LCDM, whole_dynamics=True)

# A take: lender, module, 'fragments' whose constants and parameters are copied, a filter on observables
# ('only' or 'exclude'), 'files' (siblings the module imports, preloaded; 'preload_as' gives a sibling the module
# name the borrowed code looks for).  'constants' and 'parameters' override the fragment's lists.  'call': False
# declares the observables and the file without a borrow() call, for a module reached through another take.
# 'also_as' enters the borrowed module in sys.modules under a second name, for a later take that looks it up there.
# Reasons: 'reasons' by pack, 'observable_reasons' by observable (these win), 'default' for any other pack; a pack
# whose reason is "" gets none.
# 'is': one line for docs/PARTS.md.
CUT = {
    "general-relativity": {
        "is": "Einstein's field equations with the visible matter, no cosmological constant fitted; contains special relativity and Newton's law as limits",
        "take": GR_TAKE,
        "reasons": dict(GR_REASONS, cosmology=INPUTS, galaxies=INPUTS),
        "observable_reasons": {"gravity.body_mean_density": G_INPUT.format(who="general relativity"),
                               "cmb.monopole_spectrum": GR_NO_PLANCK.format(who="general relativity"),
                               "matterwave.newton_constant": GR_NO_MATTER_WAVES.format(who="general relativity"),
                               "cosmo.primordial_helium": GR_NO_RATES.format(who="general relativity"),
                               "orbit.anomalous_acceleration":
                                   "out of scope: the push on the planets is Lambda c^2 r / 3, and Lambda is an input to Einstein's "
                                   "equations, not a prediction; see lambda-cdm"},
        "default": NO_QUANTUM.format(who="general relativity"),
    },
    "lambda-cdm": {
        "is": "general relativity with cold dark matter and a cosmological constant, six numbers fitted to the sky",
        "take": LCDM_TAKE + [sq("cosmology", "_shared", "cosmology", also_as="theory_module_cosmology"), sq("galaxies"), sq("dark_energy"),
                             # Tolman's test: (1 + z)^4 from the metric, with the angular-size distance of the fitted background,
                             # which the module reads from the cosmology module under the name the status quo gives it
                             sq("surface_brightness"),
                             # the same test on matched pairs of galaxies: the status quo declines (no galaxy formation), and so does the part
                             sq("uv_surface_brightness"),
                             # N_eff: a number of the Standard Model's neutrinos that the fitted cosmology carries as a parameter
                             sq("relativistic_species", constants=[])],
        "reasons": LCDM_REASONS,
        "observable_reasons": {"gravity.body_mean_density": G_INPUT.format(who="Lambda-CDM"),
                               "cmb.monopole_spectrum": GR_NO_PLANCK.format(who="Lambda-CDM"),
                               "matterwave.newton_constant": GR_NO_MATTER_WAVES.format(who="Lambda-CDM"),
                               "cosmo.primordial_helium": GR_NO_RATES.format(who="Lambda-CDM")},
        "default": NO_QUANTUM.format(who=LCDM),
    },
    "standard-model": {
        "is": "the SU(3) x SU(2) x U(1) quantum field theory in flat spacetime with its measured inputs; contains quantum "
              "electrodynamics, hence classical electrodynamics and special relativity as limits, and is a quantum theory",
        "take": [
            sq("atomic", files=["modules/atomic_bethe.py", "modules/atomic_twoelectron.py"]),
            sq("atomic_alkali"), sq("atomic_collisions"), sq("history_atomic"), sq("zeeman"), sq("xray_lines"),
            sq("particle", "particle", "muon", exclude=[TOTAL], parameters=lambda name: not name.startswith("sigma_tot_"),
               files=["modules/muon.py"], preload_as={"modules/muon.py": "theory_module_muon"}),
            sq("muon_pairs"), sq("z_pole"), sq("weak_decays", files=["modules/four_fermion.py"]), sq("neutrino"),
            sq("qcd_jets"), sq("qcd_three_jet"), sq("parton_sums"), sq("glueballs"),
            # baryon number is an accidental symmetry of the renormalizable Lagrangian: no proton decay
            sq("proton_decay"),
            sq("gamma_rays"), sq("photon_cross_sections"), sq("tabletop"), sq("history_em"),
            sq("lorentz", only=SR, constants=["c"]),
            # a quantum field theory is a quantum theory: the Bell tests, and unitary evolution with no collapse term
            sq("quantum_foundations"), sq("collapse_radiation"), sq("photon_counting"),
            # the couplings of the Lagrangian are constants: no drift of alpha (a postulate here too, not a calculation)
            sq("constants_drift"),
            # matter is neutral: the hypercharges of one generation are fixed by the cancellation of the gauge anomalies,
            # a property of the Standard Model's field content (the module's own derivation; it has no other home).  One
            # of its four conditions is the mixed anomaly with gravity: a consistency condition on the same fields in a
            # curved background, not a calculation with gravity.  Doubt recorded in docs/session3/fixer-2.md.
            sq("charge_neutrality"),
            # the quantised Hall resistance: single electrons in a magnetic field on two lattices, i.e. the quantum
            # mechanics of the electron with minimal coupling (the non-relativistic limit of quantum electrodynamics, as
            # in the atomic and Zeeman modules).  Not quantum-theory (that part has no Hamiltonian of any system), not
            # maxwell-electrodynamics (no quantum of action: the classical Hall resistance depends on the carrier density).
            # The lattice stands for a solid, which this part does not derive; the answer is the integer, which the module
            # computes to be the same for both lattices.  Doubt recorded in docs/session3/fixer-2.md.
            sq("quantum_hall"),
            # the refractivity of helium gas from the atom: the two-electron Schroedinger equation with Coulomb forces
            # (the non-relativistic limit of quantum electrodynamics, as in the atomic modules) and the Lorentz-Lorenz
            # step (classical electrodynamics, contained as a limit).  The other three answers of the module are the
            # classical electrodynamics of a medium of polarizable atoms, with the polarizability or the gas table given in
            # the question; they are here because this part contains what maxwell-electrodynamics answers (nesting), and
            # the densities are inputs, so no statistical mechanics is needed.  Assignment by the module's author
            # (pk-optics2); docs/session3/fixer-2.md.
            sq("optics"),
            # the Lamb shift of muonic hydrogen and deuterium: bound-state quantum electrodynamics with the charge radius
            # that electrons measure (lepton universality).  The status quo's answer is a LOOKUP of three published
            # coefficients (status word 'lookup', parameters 'postulated'); the part inherits those words.  Assignment by
            # the module's author (pk-proton).
            sq("muonic_lamb_shift"),
        ],
        "reasons": {
            "gravity": NO_GRAVITY,
            "dynamics": NO_GRAVITY,
            "lorentz": NO_GRAVITY,
            "mechanics": NO_GRAVITY,
            "cross": NO_GRAVITY,
            "cosmology": NO_GRAVITY + ", hence no expansion history, and no dark matter or dark energy",
            "galaxies": NO_GRAVITY + " and no dark matter",
            "nuclear": SM_NUCLEI,
            "radiation": SM_NUCLEI,
            "matter": SM_BULK,
            "atomic": SM_NOT_COMPUTED,
            "particle": SM_NOT_COMPUTED,
        },
        "observable_reasons": {
            TOTAL: "out of scope: total hadronic cross sections are not computed from the Standard Model (QCD at small momentum "
                   "transfer); the status quo's answer is a fitted Regge form: row strong-phenomenology",
            "hadron.trajectory_mass": "out of scope: the spacing of hadron masses along a Regge trajectory is not computed from the "
                                      "Standard Model (QCD at long distance); the status quo's answer is a rule of thumb: row "
                                      "strong-phenomenology",
            "matterwave.newton_constant": QUANTUM_NO_SOURCE,
            "cosmo.primordial_helium": SM_NO_EXPANSION,
            "unification.alpha_s": "out of scope: the three gauge couplings of the Standard Model are independent inputs; it predicts "
                                   "no relation among them",
            "gas.sound_speed": SM_BULK,
            "blackbody.radiation": "out of scope: the Standard Model gives the modes of the field and their quanta; the weights of "
                                   "thermal equilibrium are statistical mechanics (row thermodynamics)",
            "brownian.avogadro_times_charge": SM_BULK,
            "superfluid.vortex_dipole": "out of scope: the Standard Model gives the atoms and their forces; a condensate of many "
                                        "atoms is treated by an effective theory (row quantum-hydrodynamics)",
        },
        "default": SM_NOT_COMPUTED,
    },
    "strong-phenomenology": {
        "is": "fitted and rule-of-thumb models of nuclei and of hadrons where QCD is not computed: a mass formula, a radius "
              "formula, shell rules, a Regge form and trajectories, barrier penetration with a fitted radius",
        "take": [
            sq("nuclear"), sq("nuclear_nn"), sq("neutron_skin"), sq("alpha_decay"), sq("regge"),
            sq("particle", only=[TOTAL], parameters=lambda name: name.startswith("sigma_tot_"), constants=["m_p", "c", "eV", "hbar"]),
        ],
        "reasons": {},
        "default": STRONG_ONLY,
    },
    "quantum-theory": {
        "is": "the general framework alone: states, the Born rule, tensor products; no Hamiltonian of any particular system",
        "take": [sq("quantum_foundations"),
                 # unitary evolution is the only dynamics: matter at rest in its ground state emits nothing
                 sq("collapse_radiation"),
                 # coincidences of single photons at a beam splitter: the Born probability that two detectors each absorb a
                 # quantum, for a stated state of the field and a unitary on its modes; no Hamiltonian of any system.
                 # Beyond states, Born rule and tensor products it uses the symmetric tensor product of identical bosons
                 # and Glauber's rule for an absorbing detector (adopted, declared in the lender's fragment): counted here
                 # as framework, like the beam splitter of the delayed-choice answer.  Doubt in docs/session3/fixer-2.md.
                 sq("photon_counting")],
        "reasons": dict(
            {pack: KINEMATICS.format(what="it contains no gravity and no spacetime dynamics")
             for pack in ("gravity", "dynamics", "lorentz", "cosmology", "galaxies", "mechanics")},
            **{pack: KINEMATICS.format(what="atoms, nuclei and particles need the interactions: rows quantum-mechanics, "
                                            "standard-model, strong-phenomenology")
               for pack in ("atomic", "nuclear", "particle", "electromagnetism", "radiation")},
            matter=KINEMATICS.format(what="bulk matter needs a Hamiltonian and statistical mechanics"),
            cross=KINEMATICS.format(what="this question needs a model of matter and gravity")),
        "observable_reasons": {"matterwave.newton_constant": QUANTUM_NO_SOURCE},
        "default": KINEMATICS.format(what="this question needs one"),
    },
    "maxwell-electrodynamics": {
        "is": "classical electrodynamics: Maxwell's equations with the Lorentz force on point charges, special relativity "
              "being their symmetry; no quantum, no statistical mechanics",
        "take": [
            sq("history_em"),
            sq("tabletop", only=FIZEAU + ["cathode_rays.mass_to_charge"], constants=["c", "e", "m_e"]),
            sq("lorentz", only=SR, constants=["c"]),
            # the Lorentz local field and resonance (Sellmeier) terms: the index of a liquid from that of the gas and the
            # densities, and the continuation of a gas's dispersion table; the polarizability is taken from the table in
            # the question, no quantum input and no constant.  Not the helium answer: that needs the atom.
            sq("optics", only=OPTICS_CLASSICAL, constants=[]),
            # where classical electrodynamics has an answer of its own and it is not the status quo's: the
            # historical row that holds it (these two cells fail, which is what they are for)
            {"lender": "classical-wave-light", "module": "modules/light.py", "fragments": ["theory"], "constants": []},   # it uses none
        ],
        "reasons": dict(
            {pack: MAXWELL_NO_GRAVITY for pack in GRAVITY_PACKS},
            **{pack: MAXWELL_NO_ATOM for pack in ("atomic", "nuclear", "particle", "radiation")},
            quantum=MAXWELL_BELL, matter=MAXWELL_NO_MATTER, electromagnetism=MAXWELL_NO_MATTER),
        "observable_reasons": {
            "blackbody.radiation": "out of scope: the field equations do not say how thermal energy is shared among the modes of a "
                                   "cavity; with classical equipartition the emission is infinite (row rayleigh-jeans)",
            "magnetism.rotation_field": MAXWELL_NO_SPIN,
            "atomic_beam.magnetic_splitting": MAXWELL_NO_SPIN,
            "gas.refractivity": MAXWELL + "relates the index of a gas to the polarizability of its atoms (Lorentz-Lorenz) but "
                                "has no atom from which to compute the polarizability (row standard-model answers)",
            "hall.plateau_resistance_difference": MAXWELL + "has no quantum of action: the Hall resistance of classical carriers "
                                                  "depends on their density and has no steps (row classical-carrier-hall, fails)",
            "matter.net_charge": MAXWELL + "takes the charge of every particle as an input; nothing in it relates the proton's "
                                 "charge to the electron's (row standard-model answers)",
            "gas.sound_speed": MAXWELL_NO_MATTER,
            "photon.pulsed_coincidence_ratio": MAXWELL + "has no single quanta and no rule for a detector's clicks; a classical "
                                               "wave with detectors that fire in proportion to the intensity is the row "
                                               "semiclassical-radiation (fails)",
            "photon.delayed_choice_interferometer": MAXWELL + "has no single quanta and no rule for a detector's clicks; a classical "
                                                    "wave with detectors that fire in proportion to the intensity is the row "
                                                    "semiclassical-radiation (fails)",
        },
        "default": MAXWELL_NO_ATOM,
    },
    "thermodynamics": {
        "is": "thermodynamics and statistical mechanics: the two laws for matter in bulk, the mechanics of continua, and "
              "Boltzmann's weights over the states of the constituents (for radiation: over Planck's quantized modes)",
        "take": [sq("matter"), sq("history_thermal"), sq("history_mechanics", only=SOUND_IN_AIR), sq("history_radiation")],
        "reasons": dict(
            {pack: THERMO_NO_FIELDS for pack in GRAVITY_PACKS},
            **{pack: THERMO_NO_CONSTITUENTS for pack in QUANTUM_PACKS},
            electromagnetism=THERMO_NO_FORCES, matter=THERMO_NO_CONSTITUENTS),
        "observable_reasons": {
            "star.white_dwarf_radius": THERMO + "a star needs its own gravity as well (row stellar-structure)",
            "cmb.monopole_spectrum": THERMO_NO_EXPANSION,
            "superfluid.vortex_dipole": THERMO + "the quantized circulation of a condensate is the row quantum-hydrodynamics",
        },
        "default": THERMO_NO_CONSTITUENTS,
    },
    "quantum-hydrodynamics": {
        "is": "the Gross-Pitaevskii theory of a dilute superfluid and Bogoliubov's theory of its small oscillations",
        "take": [sq("quantumfluids")],
        "reasons": {},
        "default": "out of scope: this row is the theory of a dilute superfluid (Gross-Pitaevskii) and says nothing else",
    },
    "stellar-structure": {
        "is": "a cold star held up by degenerate electrons: quantum statistics, special relativity and Newtonian gravity in "
              "one calculation (Chandrasekhar)",
        "take": [sq("stars")],
        "reasons": {},
        "default": "out of scope: this row is the structure of a cold star of degenerate electrons and says nothing else",
    },
    # The control for theories/fluid4d: exactly the sectors that row answers (version 0.5), each from the
    # published row that holds the answer, and nothing else.  Re-cut when fluid4d gains or drops a sector.
    "_patchwork": {
        "is": "a fixture, not a part: other rows' answers stapled together with no idea behind them",
        "take": [
            sq("gravity"), sq("dynamics"), sq("lorentz"),
            sq("cosmology", "_shared", "cosmology", exclude=["cosmo.primordial_spectrum"], parameters=lambda name: name != "n_s",
               also_as="theory_module_cosmology"),
            # added 21:05 PST on fluid4d's list (its maintainer fluid-4, commits effc633 and 6ebcb5c): four cells fluid4d
            # borrows from the status quo, stapled from the same modules (the Tolman answer reads the background of the
            # cosmology take above under the name the status quo gives it) ...
            sq("gw_dispersion"), sq("white_dwarf_binaries"), sq("time_dilation"), sq("surface_brightness"),
            # ... and the short-range law, which fluid4d answers with its own module (zero at both ranges, from its P7):
            # the published row that holds the same answer is the status quo's
            sq("short_range_gravity"),
            sq("history_mechanics", only=NEWTONIAN_LIMIT),
            sq("history_em", only=ABERRATION + ["em.propagation_delay"], constants=["c"]),
            # Light in moving water from Fresnel's partial drag, not from the status quo's tabletop.py: that file carries
            # seven answers this fixture does not use and would add 8.5 kbit to the description (126.0 against 117.5).
            # Chosen by length, not by score: both pass (0.6 sigma here, 0.7 for the status quo and for fluid4d).
            {"lender": "fresnel-ether-drag", "module": "modules/moving_media.py", "fragments": ["theory"], "only": FIZEAU},
            {"lender": "mond", "module": "modules/galaxies.py", "fragments": ["theory"], "also_as": "theory_module_galaxies"},
            # MOND's external-field effect for wide binaries and for Saturn: fluid4d answers both from its galaxy law
            # (added 20:31 PST), so the staple takes mond's answers to both; they read nu() from the module above
            {"lender": "mond", "module": "modules/external_field.py", "fragments": ["theory"]},
            {"lender": "mond", "module": "modules/solar_quadrupole.py", "fragments": ["theory"]},
            {"lender": "starobinsky-inflation", "module": "modules/inflation.py", "fragments": ["theory"]},
            # light as a classical wave at a beam splitter (fluid4d writes the same three numbers itself).  This module
            # itself borrows the Bell and GHZ answers of local-hidden-variables, so the next take declares them and the
            # file but makes no second call ('call': False): the sdk refuses to register an observable twice.
            {"lender": "semiclassical-radiation", "module": "modules/classical_wave.py", "fragments": ["theory"],
             "only": ["photon.delayed_choice_interferometer"]},
            {"lender": "local-hidden-variables", "module": "modules/local_realism.py", "fragments": ["theory"],
             "exclude": ["photon.delayed_choice_interferometer"], "call": False},
            # coincidences of pulses at a beam splitter, from the same classical wave (fluid4d takes this module, answers
            # the antibunching question with it and declines the two-photon interference inside its wrapper; the staple
            # cannot wrap, so it answers both as the lender does: both evals are shown, not counted, and both answers fail)
            {"lender": "semiclassical-radiation", "module": "modules/pulsed_coincidences.py", "fragments": ["theory"]},
        ],
        "reasons": {},
        "default": "out of scope: this fixture staples only the sectors that fluid4d answers, and no lender is stapled in for this one",
    },
}
PARTS = [name for name in CUT if not name.startswith("_")]


PRELOAD = '''import importlib.util
import os
import sys
from pathlib import Path

from pe_theory import borrow


def preload(theory, relative, name=None):
    """A borrowed module that imports a sibling by name: the sandbox shows the borrowed files but not the
    listing of their directory, so the import system cannot find the sibling.  Load it by path first."""
    path = Path(os.environ["PE_THEORIES"]) / theory / relative
    spec = importlib.util.spec_from_file_location(name or path.stem, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name or path.stem] = module
    spec.loader.exec_module(module)


'''

HEADER = "# Generated by derivations/sync_from_status_quo.py; do not edit.\n"
COPIED_KEYS = ("approximation", "restates", "from", "stated", "implied", "selected_for")


@functools.lru_cache(maxsize=None)
def manifest_of(lender):
    return theory_module.load_manifest(lender)


@functools.lru_cache(maxsize=None)
def specs():
    """Every eval on disk: ((eval id, its spec), ...)."""
    return tuple((eval_id, evalspec.load_spec(eval_id)[1]) for eval_id in evalspec.discover())


def fragment(lender, name):
    """A fragment of the lender's manifest; 'theory' is the whole manifest (theory.yaml and every fragment)."""
    if name == "theory":
        manifest = manifest_of(lender)
        return {"constants": manifest["constants"], "parameters": manifest["parameters"]}
    path = ROOT / "theories" / lender / "observables.d" / f"{name}.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def wanted(take, observable):
    if "only" in take:
        return observable in take["only"]
    return observable not in take.get("exclude", [])


def taken(take, own_observables=()):
    """(the lender's manifest, the observables of this take)."""
    manifest = manifest_of(take["lender"])
    names = [observable for observable, entry in manifest["observables"].items()
             if entry.get("module") == take["module"] and wanted(take, observable) and observable not in own_observables]
    return manifest, names


def build(name):
    here = ROOT / "theories" / name
    cut = CUT[name]
    own = yaml.safe_load((here / "theory.yaml").read_text(encoding="utf-8"))
    own_observables = set(own.get("observables") or {})
    constants, parameters, observables, files, calls = list(own.get("constants") or []), [], {}, {}, []
    for take in cut["take"]:
        lender = take["lender"]
        manifest, names = taken(take, own_observables)
        files.setdefault(lender, [])
        files[lender] += [take["module"]] + take.get("files", [])
        for observable in names:
            entry = manifest["observables"][observable]
            copied = {"status": entry["status"], "module": "modules/borrowed.py", "borrows": lender}
            for key in COPIED_KEYS:
                if key in entry:
                    copied[key] = entry[key]
            note = " ".join(str(entry.get("note", "")).split())
            copied["note"] = f"borrowed unchanged from theories/{lender} ({take['module']})" + (f": {note}" if note else "")
            observables[observable] = copied
        everything = set(manifest["observables"][o].get("module") == take["module"] and o for o in manifest["observables"]) - {False}
        # 'also_as': the borrowed module is also entered in sys.modules under the name another borrowed module looks for
        alias = f'sys.modules["{take["also_as"]}"] = ' if take.get("also_as") else ""
        if not take.get("call", True):
            pass            # reached through a module borrowed above, which makes the call itself
        elif set(names) == everything:
            calls.append(f'{alias}borrow("{lender}", "{take["module"]}")')
        else:
            calls.append(f'{alias}borrow("{lender}", "{take["module"]}", only={sorted(names)!r})')
        keep = take.get("parameters") or (lambda parameter_name: True)
        for fragment_name in take["fragments"]:
            source = fragment(lender, fragment_name)
            for constant in (take["constants"] if "constants" in take else source.get("constants") or []):
                if constant not in constants:
                    constants.append(constant)
            for parameter in source.get("parameters") or []:
                if keep(parameter["name"]) and parameter["name"] not in [p["name"] for p in parameters]:
                    copied = dict(parameter)
                    note = " ".join(str(parameter.get("note", "")).split())
                    where = "its manifest" if fragment_name == "theory" else f"observables.d/{fragment_name}.yaml"
                    copied["note"] = f"copied from theories/{lender} ({where}). " + note
                    parameters.append(copied)
    borrowed = {"constants": [c for c in constants if c not in (own.get("constants") or [])],
                "borrows": {lender: sorted(set(paths)) for lender, paths in files.items()},
                "parameters": parameters, "observables": observables}

    # Everything else an eval asks for: declared, and declined with the reason of its observable or of its pack.
    reasons = {}
    for eval_id, spec in specs():
        pack = eval_id.split("/")[0]
        observable = spec["observable"]
        if observable in observables or observable in own_observables:
            continue
        reason = cut.get("observable_reasons", {}).get(observable)
        if reason is None:
            reason = cut["reasons"].get(pack, cut.get("default"))
        if not reason:          # no default, or a pack marked "" (the part's own ground: see relativity())
            continue
        if set(spec.get("forbidden_constants") or []) & set(constants):
            continue        # declaring it would read as circular; undeclared, it shows as a plain abstention
        reasons.setdefault(observable, reason)
    out_of_scope = {"observables": {observable: {"status": "derived", "module": "modules/out_of_scope.py", "note": reason}
                                    for observable, reason in sorted(reasons.items())}}

    dump = lambda data: yaml.safe_dump(data, sort_keys=False, width=118, allow_unicode=True)  # noqa: E731
    module_header = '"""Generated by derivations/sync_from_status_quo.py; do not edit."""\n'
    preloads = [(take["lender"], extra, take.get("preload_as", {}).get(extra)) for take in cut["take"] for extra in take.get("files", [])]
    borrowed_module = module_header + ("import sys\n\n" if any(take.get("also_as") for take in cut["take"]) else "") \
        + "from pe_theory import borrow\n\n"
    if preloads:
        borrowed_module = module_header + PRELOAD + "\n".join(
            f'preload("{lender}", "{extra}"' + (f', "{alias}")' if alias else ")") for lender, extra, alias in preloads) + "\n"
    borrowed_module += "\n".join(calls) + "\n"
    lines = [f"    {observable!r}:\n        {reason!r}," for observable, reason in sorted(reasons.items())]
    out_module = (module_header + "from pe_theory import Abstain, observable\n\nREASONS = {\n" + "\n".join(lines) + "\n}\n\n\n"
                  "def decline(reason):\n    def answer(inputs, ctx):\n        raise Abstain(reason)\n    return answer\n\n\n"
                  "for name, reason in REASONS.items():\n    observable(name)(decline(reason))\n")
    return {here / "observables.d" / "borrowed.yaml": HEADER + dump(borrowed),
            here / "observables.d" / "out_of_scope.yaml": HEADER + dump(out_of_scope),
            here / "modules" / "borrowed.py": borrowed_module,
            here / "modules" / "out_of_scope.py": out_module}


# ---------------------------------------------------------------------------------------------------------
# docs/PARTS.md

PARTS_INTRO = """# The parts of the status quo

Generated by `theories/general-relativity/derivations/sync_from_status_quo.py --all` from the table `CUT` in that
file; do not edit by hand. What is decided there, and the doubts, are in [session3/parts-2.md](session3/parts-2.md);
for modules assigned after that, in [session3/fixer-1.md](session3/fixer-1.md) and [session3/fixer-2.md](session3/fixer-2.md).

`theories/status-quo` is a patchwork: several theories used together, each where it applies. A *part* is one of
those theories taken alone, as a row of its own (`kind: status-quo-part`). It answers with the status quo's own
modules, borrowed unchanged and declared, and declines every other question with a one-line reason, so the
board shows which part of the patchwork earns which cell. A part is a theory a physicist would name. Parts
nest where the theories do: `lambda-cdm` contains `general-relativity`; `standard-model` contains quantum
electrodynamics and therefore what `maxwell-electrodynamics` and `quantum-theory` answer correctly; special
relativity is in all of `general-relativity`, `standard-model` and `maxwell-electrodynamics`. A cell of the
status quo that several parts answer is therefore not evidence for the smaller one over the larger.

Classical mechanics has no part: `theories/newton` (kind historical, its own code) is that row, and where the
status quo answers a question of Newton's it does so as the weak-field limit of general relativity.
"""


def brief(pack, names, everything):
    """'pack: a, b' or 'pack: all 9' or 'pack: all 24 but x, y'."""
    others = [name for name in everything if name not in names]
    if not others and len(names) > 1:
        return f"{pack}: all {len(names)}"
    if others and len(others) <= 3 and len(names) > 2 * len(others):
        return f"{pack}: all {len(everything)} but {', '.join(others)}"
    return f"{pack}: {', '.join(names)}"


def parts_md():
    status_quo = manifest_of("status-quo")
    evals_of = {}
    for eval_id, spec in specs():
        evals_of.setdefault(spec["observable"], []).append((eval_id, spec.get("counts", True)))
    all_of = {}
    for eval_id, _ in specs():
        all_of.setdefault(eval_id.split("/")[0], []).append(eval_id.split("/", 1)[1])
    by_module = {}
    for observable, entry in status_quo["observables"].items():
        by_module.setdefault(entry.get("module"), []).append(observable)
    takers, answered = {}, {}
    for part in PARTS:
        for take in CUT[part]["take"]:
            _, names = taken(take)
            answered.setdefault(part, []).extend((take["lender"], observable) for observable in names)
            if take["lender"] == "status-quo":
                whole = set(names) == set(by_module.get(take["module"], []))
                takers.setdefault(take["module"], []).append(part if whole else f"{part} ({', '.join(f'`{n}`' for n in names)})")
    helpers = {extra for part in PARTS for take in CUT[part]["take"] for extra in take.get("files", [])}
    lines = [PARTS_INTRO, "## Module of the status quo -> part", "",
             "| module | observables | evals (uncounted in brackets) | parts that borrow it |", "|---|---|---|---|"]
    unassigned = []
    for module in sorted(by_module):
        observables = by_module[module]
        ids = [eval_id.split("/", 1)[1] if counts else f"[{eval_id.split('/', 1)[1]}]"
               for observable in observables for eval_id, counts in evals_of.get(observable, [])]
        packs = sorted({eval_id.split("/")[0] for observable in observables for eval_id, _ in evals_of.get(observable, [])})
        who = takers.get(module)
        if not who and module not in NO_SINGLE_PART:
            unassigned.append(module)
        lines.append(f"| `{module.split('/')[-1]}` | {len(observables)} | {'; '.join(packs)}: {', '.join(ids) or 'none'} | "
                     f"{'; '.join(who) if who else '**no single part**' if module in NO_SINGLE_PART else '**not yet assigned**'} |")
    lines += ["", "Helper files that register no observable and travel with the module that imports them: "
              + ", ".join(f"`{h.split('/')[-1]}`" for h in sorted(helpers)) + ".", ""]
    if NO_SINGLE_PART:
        lines += ["**No single part.** These modules of the status quo need two of its parts in one calculation, so no part "
                  "answers their evals and only the patchwork as a whole does; each part declines with a reason that says which "
                  "half it lacks: " + "; ".join(f"`{m.split('/')[-1]}` ({why})" for m, why in NO_SINGLE_PART.items()) + ".", ""]
    if unassigned:
        lines += ["**Not yet assigned** (added to the status quo after the last edit of `CUT`; no part answers these): "
                  + ", ".join(f"`{m}`" for m in unassigned) + ".", ""]
    lines += ["## Each part: what it answers, what it declines and why", ""]
    for part in PARTS:
        cut = CUT[part]
        files = build(part)
        declined = yaml.safe_load(files[ROOT / "theories" / part / "observables.d" / "out_of_scope.yaml"])["observables"]
        mine = answered.get(part, [])
        own_evals = [(eval_id, counts) for _, observable in mine for eval_id, counts in evals_of.get(observable, [])]
        lines += [f"### `{part}`", "", cut["is"][0].upper() + cut["is"][1:] + ".", "",
                  f"Borrows {len(mine)} observables, asked for by {sum(c for _, c in own_evals)} counted and "
                  f"{sum(not c for _, c in own_evals)} uncounted evals (a borrowed module may itself decline: the status quo's "
                  "own reason is then shown)."]
        own = yaml.safe_load((ROOT / "theories" / part / "theory.yaml").read_text(encoding="utf-8")).get("observables") or {}
        if own:
            lines += ["", "Written in the part itself, not borrowed: " + ", ".join(
                f"`{observable}` ({', '.join(eval_id for eval_id, _ in evals_of.get(observable, []))})" for observable in own) + "."]
        foreign = [(lender, observable) for lender, observable in mine if lender != "status-quo"]
        if foreign:
            lines += ["", "Answers that are **not** the status quo's (the part's own, held by a historical row): "
                      + "; ".join(f"`{observable}` from `{lender}`" for lender, observable in foreign) + "."]
        groups = {}
        for observable, entry in declined.items():
            groups.setdefault(entry["note"], []).extend(eval_id for eval_id, _ in evals_of.get(observable, []))
        lines += ["", "| declines | reason |", "|---|---|"]
        for reason, ids in sorted(groups.items(), key=lambda item: -len(item[1])):
            packs = {}
            for eval_id in sorted(ids):
                packs.setdefault(eval_id.split("/")[0], []).append(eval_id.split("/", 1)[1])
            what = "; ".join(brief(pack, names, all_of[pack]) for pack, names in packs.items())
            lines.append(f"| {what} | {reason.replace('out of scope: ', '')} |")
        lines.append("")
    return "\n".join(lines)


def budget_unsaid(names):
    """Parts whose hand-written claims would be drawn as '0% unseen' by accident.  A part that takes neither gravity
    nor cosmology and lists nothing unseen says nothing about the content of the universe; its claims block must
    then carry 'energy_budget: not addressed' (harness/ledger.py reads the share as unknown, not as zero)."""
    unsaid = []
    for name in names:
        claims = yaml.safe_load((ROOT / "theories" / name / "theory.yaml").read_text(encoding="utf-8")).get("claims")
        about_the_universe = any(take["module"] in ("modules/gravity.py", "modules/cosmology.py") for take in CUT[name]["take"])
        if claims and not about_the_universe and not claims.get("unseen") \
                and str(claims.get("energy_budget", "")).strip().lower() != "not addressed":
            unsaid.append(name)
    return unsaid


def main():
    everything = "--all" in sys.argv
    outputs = {}
    names = [n for n in CUT if (ROOT / "theories" / n / "theory.yaml").exists()] if everything else [HERE.name]
    unsaid = budget_unsaid(names)
    if unsaid:
        sys.exit("claims: an empty 'unseen' list without 'energy_budget: not addressed' reads as 0% unseen; add the key to "
                 "theory.yaml of: " + ", ".join(unsaid))
    for name in names:
        outputs.update(build(name))
        if everything:
            outputs[ROOT / "theories" / name / "derivations" / "sync_from_status_quo.py"] = Path(__file__).read_text(encoding="utf-8")
    if everything:
        outputs[ROOT / "docs" / "PARTS.md"] = parts_md()
    stale = []
    for path, text in outputs.items():
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(ROOT)))
            continue
        path.parent.mkdir(exist_ok=True)
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")
            print("wrote", path.relative_to(ROOT))
    if stale:
        sys.exit("stale (status-quo changed since the last sync): " + ", ".join(stale))


if __name__ == "__main__":
    main()
