"""Einstein-aether theory through its post-Newtonian parameters and its tensor wave speed.

Capabilities live in the cap_*.py files beside this one.
"""
from pe.sdk import Theory, load_modules

T = load_modules(Theory(), __file__)

if __name__ == "__main__":
    T.serve()
