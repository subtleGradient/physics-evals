"""Milne universe (empty, coasting).  Capabilities live in cap_cosmology.py."""
from pe.sdk import Theory, load_modules

T = load_modules(Theory(), __file__)

if __name__ == "__main__":
    T.serve()
