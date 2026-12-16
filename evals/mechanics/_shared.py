"""Shared by the evals of the mechanics pack: the typed and copied numbers of data/classic-experiments.

Every number an eval of this pack uses is a string as its source prints it, kept in a YAML file with the
page, and read here.  Nothing is typed into a build.py.
"""
import datetime
import re

import yaml

SOURCE = "classic-experiments"


def load(ctx, name):
    return yaml.safe_load(ctx.data(f"{SOURCE}/{name}.yaml").read_text(encoding="utf-8"))


def grouped(text):
    """A number printed in groups of digits: '6.672 6' is 6.6726, '0.000 092' is 0.000092."""
    return float(text.replace(" ", ""))


def decimal_year(date):
    """'MM/DD/YYYY' as a year with a fraction (day of the year over the length of that year)."""
    month, day, year = (int(part) for part in date.split("/"))
    start = datetime.date(year, 1, 1)
    length = (datetime.date(year + 1, 1, 1) - start).days
    return year + (datetime.date(year, month, day) - start).days / length


G_ROW = re.compile(r"^(\S+) (\d\.\d{3}(?: \d+)?) (\d\.\d{3}(?: \d+)?) (\S+) (\S+) (\S+) (\d+) (.*)$")


def g_rows(ctx):
    """Table II of arXiv:1505.01774 as dictionaries."""
    rows = []
    for entry in load(ctx, "g_measurements_2015")["rows"]:
        identifier, value, sigma, start, end, average, span, device = G_ROW.match(entry["printed"]).groups()
        rows.append({"id": identifier, "g": grouped(value), "sigma": grouped(sigma), "start": start, "end": end,
                     "average": average, "span_days": int(span), "device": device})
    return rows
