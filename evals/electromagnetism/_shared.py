"""Shared by the evals of the electromagnetism pack: the typed and copied numbers of data/classic-experiments.

Every number an eval of this pack uses is kept in a YAML file as its source prints it, with the page,
and read here.  Nothing is typed into a build.py.
"""
import yaml

SOURCE = "classic-experiments"


def load(ctx, name):
    return yaml.safe_load(ctx.data(f"{SOURCE}/{name}.yaml").read_text(encoding="utf-8"))
