"""Local realism asked about two photons that meet at one beam splitter: out of scope, with the reason."""
from pe_theory import Abstain, observable


@observable("photon.pulse_train_interference")
def pulse_train_interference(inputs, ctx):
    raise Abstain("two photons that meet at one beam splitter do not test locality: the outcome can be settled where they "
                  "meet, and a local model can give any coincidence fraction.  Bell's theorem needs two systems measured apart")
