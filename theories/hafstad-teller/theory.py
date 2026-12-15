"""Hafstad and Teller's alpha-particle model (1938): binding energy from counting alpha-alpha bonds."""
from pe.sdk import Theory, load_modules

T = load_modules(Theory(), __file__)

if __name__ == "__main__":
    T.serve()
