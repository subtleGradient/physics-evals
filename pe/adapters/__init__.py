"""Adapters: theory-agnostic derivations the harness performs on a theory's behalf.

An adapter answers a high-level capability by asking the theory lower-level
questions.  Example: a theory that supplies only its expansion rate H(z)/H0
gets distances, distance moduli and BAO observables from the adapters in
cosmology.py, under the assumption named in each adapter's 'assumes' string.

A theory that disagrees with an assumption (light does not follow null
geodesics of its metric, say) implements the high-level capability itself;
direct answers always win.  Which route produced each number is recorded in the
results, so an assumption is never applied silently.

    @adapter(provides="cosmology.distance_modulus",
             requires=["cosmology.expansion_rate"],
             assumes="FLRW metric; photon number conservation")
    def distance_modulus(ask, const, z):
        E = ask("cosmology.expansion_rate", z=grid)["E"]
        ...
        return {"mu": ...}

'ask(capability, **inputs)' and the returned dict are in SI.
"""
from __future__ import annotations

import importlib
import pkgutil

REGISTRY = {}   # provides -> list of Adapter (tried in registration order)


class Adapter:
    def __init__(self, provides, requires, assumes, function):
        self.provides, self.requires, self.assumes, self.function = provides, list(requires), assumes, function
        self.name = f"{function.__module__.split('.')[-1]}.{function.__name__}"


def adapter(provides, requires, assumes=""):
    def register(function):
        REGISTRY.setdefault(provides, []).append(Adapter(provides, requires, assumes, function))
        return function
    return register


_loaded = False


def load_all():
    global _loaded
    if _loaded:
        return REGISTRY
    for module in pkgutil.iter_modules(__path__):
        importlib.import_module(f"{__name__}.{module.name}")
    _loaded = True
    return REGISTRY
