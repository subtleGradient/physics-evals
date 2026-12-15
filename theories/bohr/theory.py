"""The Bohr atom of 1913 with the reduced-mass correction; capabilities in cap_atomic.py."""
from pe.sdk import Theory, load_modules

T = load_modules(Theory(), __file__)

if __name__ == "__main__":
    T.serve()
