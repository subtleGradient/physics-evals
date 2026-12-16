"""Pythia 8.3 answering the collider questions by generating events.

Pythia is run with its default settings (the "Monash 2013" tune that ships with it) except where the
question fixes something (beams, energy, which decays to keep).  Counting questions are answered by
counting generated events; the uncertainty returned is the binomial error of that count and nothing else.
The random seed is fixed from the energy, so the same question gets the same answer.
"""
import math

from pe_theory import observable, Abstain

try:
    import pythia8mc as pythia8
except Exception as error:  # the virtualenv is absent
    pythia8 = None
    _WHY = f"library not installed: pythia8mc ({type(error).__name__}); see docs/ENGINEERING.md"

JET_EVENTS = 5000          # hadronic events generated per energy for the three-jet fraction
MUON_EVENTS = 40000        # muon-pair events generated per energy for the asymmetry
QUIET = ["Next:numberCount = 0", "Next:numberShowInfo = 0", "Next:numberShowProcess = 0", "Next:numberShowEvent = 0",
         "Init:showProcesses = off", "Init:showMultipartonInteractions = off", "Init:showChangedSettings = off",
         "Init:showChangedParticleData = off", "Print:quiet = on", "Random:setSeed = on"]


def _generator(settings, seed):
    if pythia8 is None:
        raise Abstain(_WHY)
    generator = pythia8.Pythia("", False)
    for line in QUIET + settings + [f"Random:seed = {seed}"]:
        if not generator.readString(line):
            raise RuntimeError(f"Pythia does not accept the setting {line!r}")
    if not generator.init():
        raise RuntimeError("Pythia did not initialize")
    return generator


def _seed(energy):
    return 1 + int(round(energy * 1000.0)) % 899999999


@observable("collider.three_jet_fraction")
def three_jet_fraction(inputs, ctx):
    """e+ e- -> gamma*/Z -> quarks, parton shower, string fragmentation and decays, no initial-state radiation;
    the final particles (neutrinos left out) are clustered with Pythia's own JADE algorithm at the given
    y_cut and the events with exactly three jets are counted.  The reference measurement in the request is
    not used: the generator gives the fraction itself."""
    answer, sigma = [], []
    for energy in inputs["sqrt_s_gev"]:
        energy = float(energy)
        generator = _generator(["Beams:idA = 11", "Beams:idB = -11", f"Beams:eCM = {energy!r}", "PDF:lepton = off",
                                "WeakSingleBoson:ffbar2gmZ = on", "23:onMode = off", "23:onIfAny = 1 2 3 4 5"], _seed(energy))
        jets = pythia8.ClusterJet("Jade")
        events = three = 0
        while events < JET_EVENTS:
            if not generator.next():
                continue
            if not jets.analyze(generator.event, float(inputs["ycut"]), 0.0):
                continue
            events += 1
            three += jets.size() == 3
        fraction = three / events
        answer.append(100.0 * fraction)
        sigma.append(100.0 * math.sqrt(fraction * (1.0 - fraction) / events))
    return {"three_jet_percent": answer}, {"sigma": {"three_jet_percent": sigma}}


@observable("collider.muon_pair_asymmetry")
def muon_pair_asymmetry(inputs, ctx):
    """e+ e- -> gamma*/Z -> mu+ mu- with Pythia's initial-state photon radiation; the mass of the gamma*/Z is
    required to exceed sqrt(cut) of the collision energy (the cut on s'/s, applied at generation); the negative
    muon is counted forward if it leaves in the hemisphere of the incoming electron in the laboratory."""
    answer, sigma = [], []
    floor = math.sqrt(float(inputs["min_s_prime_over_s"]))
    for energy in inputs["sqrt_s_gev"]:
        energy = float(energy)
        generator = _generator(["Beams:idA = 11", "Beams:idB = -11", f"Beams:eCM = {energy!r}",
                                "WeakSingleBoson:ffbar2gmZ = on", "23:onMode = off", "23:onIfAny = 13",
                                f"PhaseSpace:mHatMin = {floor * energy!r}", "HadronLevel:all = off"], _seed(energy))
        forward = backward = 0
        while forward + backward < MUON_EVENTS:
            if not generator.next():
                continue
            event = generator.event
            for index in range(event.size() - 1, 0, -1):
                particle = event[index]
                if particle.id() == 13 and particle.isFinal():
                    if particle.pz() > 0.0:            # beam A, the electron, travels along +z
                        forward += 1
                    else:
                        backward += 1
                    break
        total = forward + backward
        asymmetry = (forward - backward) / total
        answer.append(asymmetry)
        sigma.append(math.sqrt((1.0 - asymmetry ** 2) / total))
    return {"afb": answer}, {"sigma": {"afb": sigma}}


_CROSS_SECTION = {}


def _annihilation_cross_section(energy, final_state):
    """Pythia's cross section (mb) for e+ e- -> gamma*/Z -> the given final state at a fixed energy, no radiation."""
    key = (energy, final_state)
    if key not in _CROSS_SECTION:
        keep = {"quarks": ["23:onIfAny = 1 2 3 4 5"], "muons through the photon alone": ["23:onIfAny = 13", "WeakZ0:gmZmode = 1"]}[final_state]
        generator = _generator(["Beams:idA = 11", "Beams:idB = -11", f"Beams:eCM = {energy!r}", "PDF:lepton = off",
                                "WeakSingleBoson:ffbar2gmZ = on", "PhaseSpace:mHatMin = 0.5", "PartonLevel:all = off",
                                "HadronLevel:all = off", "ProcessLevel:resonanceDecays = off", "23:onMode = off"] + keep, 1)
        for _ in range(20):                       # the cross section of a 2 -> 1 process at fixed energy is one number; a few calls fix it
            generator.next()
        _CROSS_SECTION[key] = float(generator.infoPython().sigmaGen())
    return _CROSS_SECTION[key]


@observable("collider.r_ratio")
def r_ratio(inputs, ctx):
    """Pythia's lowest-order cross section for quark pairs (five flavours with its mass thresholds, its
    first-order QCD factor, photon and Z exchange) over its cross section for muon pairs through the photon
    alone (the point-like QED rate with the library's running alpha).  Pythia does not initialize below
    10 GeV, so the two low-energy windows are declined."""
    energies = [float(energy) for energy in inputs["sqrt_s_gev"]]
    if min(energies) < 10.0:
        raise Abstain("out of scope: Pythia does not run electron-positron collisions below 10 GeV")
    return {"r_hadrons": [_annihilation_cross_section(energy, "quarks") / _annihilation_cross_section(energy, "muons through the photon alone")
                          for energy in energies]}


_SERVICE = {}


def _service():
    """One initialized proton-proton instance, for the library's cross-section and coupling routines."""
    if "generator" not in _SERVICE:
        _SERVICE["generator"] = _generator(["Beams:idA = 2212", "Beams:idB = 2212", "Beams:eCM = 13000.", "SoftQCD:all = on",
                                            "PartonLevel:all = off", "HadronLevel:all = off"], 1)
    return _SERVICE["generator"]


HADRONS = {"p": 2212, "pbar": -2212, "antiproton": -2212, "p-bar": -2212}


@observable("collider.total_cross_section")
def total_cross_section(inputs, ctx):
    """Pythia's own total cross section for the pair of hadrons (getSigmaTotal): a parametrization its
    authors fitted, used inside the generator to decide how often anything happens at all."""
    try:
        first, second = HADRONS[inputs["projectile"]], HADRONS[inputs["target"]]
    except KeyError as missing:
        raise Abstain(f"out of scope: no hadron called {missing}")
    generator = _service()
    return {"sigma_tot_mb": [float(generator.getSigmaTotal(first, second, float(energy))) for energy in inputs["sqrt_s_gev"]]}


@observable("qcd.alpha_s_running")
def alpha_s_running(inputs, ctx):
    """The strong coupling Pythia uses in its hard processes (CoupSM.alphaS), at its default settings."""
    generator = _service()
    return {"alpha_s": [float(generator.coupSM.alphaS(float(scale) ** 2)) for scale in inputs["scale_gev"]]}


LEPTONS = {"e": 11, "mu": 13, "tau": 15}


@observable("collider.z_asymmetry_parameter")
def z_asymmetry_parameter(inputs, ctx):
    """A_f = 2 v a / (v^2 + a^2) from the vector and axial couplings Pythia carries for the lepton (CoupSM.vf, af),
    which contain the effective mixing angle set in the library."""
    if inputs.get("lepton") not in LEPTONS:
        raise Abstain(f"out of scope: no lepton called {inputs.get('lepton')!r}")
    couplings = _service().coupSM
    vector, axial = couplings.vf(LEPTONS[inputs["lepton"]]), couplings.af(LEPTONS[inputs["lepton"]])
    return {"asymmetry_parameter": 2.0 * vector * axial / (vector ** 2 + axial ** 2)}
