"""The Dirac-Coulomb levels of 1928 with the reduced mass; capabilities in cap_atomic.py."""
from pe.sdk import Theory, load_modules

T = load_modules(Theory(), __file__)

if __name__ == "__main__":
    T.serve()
