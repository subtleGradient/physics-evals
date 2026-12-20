"""macOS only: what a sandboxed theory imports instead of a library of measured constants.

On Linux the harness hides these libraries behind stubs in a private mount namespace (harness/theory.py:
mask_command).  macOS has no mount namespaces; there the sandbox profile denies reading the real files, and this
module, put on PYTHONPATH by the harness, answers the imports with the same stubs: scipy.constants keeps the
mathematical constants scipy itself needs, the others are empty.  Removing this hook gains nothing: the real files
stay unreadable.
"""
import importlib.abc
import importlib.machinery
import importlib.util
import os
import sys

_STUBS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_FILES = {"scipy.constants": os.path.join(_STUBS, "scipy_constants", "__init__.py")}
_EMPTY = ("astropy", "astropy_iers_data", "sympy.physics", "periodictable", "pint", "iapws", "CoolProp", "xraylib")


class _Empty(importlib.abc.Loader):
    def create_module(self, spec):
        return None

    def exec_module(self, module):
        module.__path__ = []


class _Masked(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name in _FILES:
            return importlib.util.spec_from_file_location(name, _FILES[name])
        if name in _EMPTY:                         # an empty package: its submodules are not found
            return importlib.machinery.ModuleSpec(name, _Empty(), is_package=True)
        return None


sys.meta_path.insert(0, _Masked())
