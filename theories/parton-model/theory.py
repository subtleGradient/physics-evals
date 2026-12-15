"""Quark-parton model of e+e- annihilation into hadrons, before QCD and the electroweak theory.

Capabilities live in the cap_*.py files beside this one.
"""
from pe.sdk import Theory, load_modules

T = load_modules(Theory(), __file__)

if __name__ == "__main__":
    T.serve()
