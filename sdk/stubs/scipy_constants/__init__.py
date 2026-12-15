"""What a sandboxed theory sees instead of scipy.constants.

Measured constants reach a theory only through the harness (ctx.constants, the
names listed in theory.yaml), so that what a theory takes from experiment is
declared and counted.  The mathematical constants that scipy itself needs are
kept.
"""
import math

pi = math.pi
golden = golden_ratio = (1 + math.sqrt(5)) / 2


def __getattr__(name):
    raise AttributeError(f"scipy.constants.{name} is not available to a theory: list the constant under "
                         "'constants' in theory.yaml and read it from ctx.constants")
