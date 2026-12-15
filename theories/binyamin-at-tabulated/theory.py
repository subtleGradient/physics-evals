"""Binyamin's Nuclear Geometry: the per-nuclide numbers his manuscript prints, as a table.  Not a formula."""
from pe.sdk import Theory, load_modules

T = load_modules(Theory(), __file__)

if __name__ == "__main__":
    T.serve()
