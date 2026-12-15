"""The standard stack: general relativity, flat LambdaCDM, the Standard Model, and textbook atomic and nuclear theory.

Capabilities live in the cap_*.py files beside this one; shared code lives in
ordinary modules they import.
"""
from pe.sdk import Theory, load_modules

T = load_modules(Theory(), __file__)

if __name__ == "__main__":
    T.serve()
