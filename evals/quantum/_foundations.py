"""Shared by the foundations evals of the quantum pack (bell-*, ghz-*, leggett-*, delayed-choice, quantum-eraser): the typed numbers of data/quantum-foundations and small helpers."""
import math

import yaml

SOURCE_DIR = "quantum-foundations"


def load(ctx, name):
    """data/quantum-foundations/<name>.yaml as a dict."""
    return yaml.safe_load(ctx.data(f"{SOURCE_DIR}/{name}.yaml").read_text(encoding="utf-8"))


def numbers(doc, block):
    """{name: value} of one block of a typed-numbers file."""
    return {name: entry["value"] for name, entry in doc[block]["numbers"].items()}


def quadrature(*terms):
    return math.sqrt(sum(term * term for term in terms))
