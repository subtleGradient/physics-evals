"""Checker shared by the data/hist-* directories: every typed number against the text of its source.

Each data/hist-*/ directory holds YAML files of the form

    source: citation
    file: path of the source under the uploads root
    extract: html | text | pdftotext          (pdftotext takes 'pages: [first, last]')
    numbers:
      - id: saturn_period
        value: 10759.275
        printed: "10759,275"                  the exact string as printed
        parse: decimal-comma                  plain | decimal-comma | none   (default plain)
        near: "periodic times with respect"   optional: must occur within 'window' characters before
        where: Book III, Phaenomenon IV

and a three-line check_typed_numbers.py that calls check_directory().  For every entry the checker
(1) finds the printed string in the extracted text, white space ignored, and, if 'near' is given,
requires one occurrence with the anchor in the 'window' (default 4000) characters before it; and
(2) unless parse is 'none', parses the printed string and requires it to equal 'value'.
It cannot tell whether the right number was read for the right quantity; the reviewer does that.

HTML from Project Gutenberg prints small fractions as images with the TeX in a data-tex attribute;
the extraction turns the image into "{...}" and "\\tfrac{2}{3}" into "+2/3", so "{5+2/3}" is Gutenberg's 5 2/3
(parse: fraction) and "{+7/10}" is 7/10.  parse: ints reads a list of integers ("1d. 18h. 27'. 34''.");
parse: sci reads "7.24 · 10−15", a power of ten whose exponent the text extraction has flattened;
parse: tex-sci and tex-pm read the value and the error of a TeX string "(4.774 ± 0.005) \\times 10^{-10}";
parse: cells reads a table row written "label | cell | cell" ("4.60×1011" is 4.60e11, "8/110" a fraction);
parse: list reads a printed row, one number per token that holds a digit (decimal commas, fractions as above).
"""
import html
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness import paths  # noqa: E402

_CACHE = {}


def squeeze(text):
    """White space removed, and the minus sign and no-break space written one way."""
    return re.sub(r"\s+", "", text.replace("\u2212", "-").replace("\u00a0", " "))


def extract(relative, how, pages=None):
    key = (relative, how, tuple(pages or ()))
    if key in _CACHE:
        return _CACHE[key]
    path = paths.uploads_root() / relative
    if how == "pdftotext":
        command = ["pdftotext", "-layout"]
        if pages:
            command += ["-f", str(pages[0]), "-l", str(pages[1])]
        text = subprocess.run(command + [str(path), "-"], capture_output=True, text=True, check=True).stdout
    else:
        text = path.read_text(encoding="utf-8", errors="replace")
        if how == "html":
            text = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", text, flags=re.S)
            text = re.sub(r'<img[^>]*data-tex="([^"]*)"[^>]*>', r"{\1}", text)
            text = re.sub(r"\\[td]?frac\{(\d+)\}\{(\d+)\}", r"+\1/\2", text)
            text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    _CACHE[key] = squeeze(text)
    return _CACHE[key]


def _token(token):
    token = token.strip("{}").rstrip(".;:,")
    if "/" in token:
        whole, numerator, denominator = re.search(r"(\d*)\+?(\d+)/(\d+)", token).groups() if "+" in token else ("", *re.search(r"(\d+)/(\d+)", token).groups())
        return int(whole or 0) + int(numerator) / int(denominator)
    return float(re.search(r"-?(\d+\.?\d*|\.\d+)", token.replace(",", ".")).group(0))


def _cell(cell):
    """One cell of a printed table: "4.60×1011" (4.60e11, exponent flattened), ".57 ×10-7", "8/110", "230"."""
    cell = squeeze(cell)
    if "×" in cell:
        mantissa, power = cell.split("×")
        if not power.startswith("10"):
            raise ValueError(f"not a power of ten: {cell!r}")
        return float(mantissa) * 10.0 ** int(power[2:])
    if "/" in cell:
        numerator, denominator = cell.split("/")
        return float(numerator) / float(denominator)
    return float(cell)


def parse(printed, rule):
    if rule == "cells":                     # "label | cell | cell ...": the cells after the label
        return [_cell(cell) for cell in str(printed).split("|")[1:]]
    if rule == "list":                      # a printed row: every token that holds a digit, decimal commas, "{5+2/3}" fractions
        return [_token(token) for token in str(printed).split() if re.search(r"\d", token)]
    text = squeeze(printed)
    if rule == "sci":                       # "7.24 · 10−15" (superscripts flattened by the extraction) -> 7.24e-15
        mantissa, exponent = re.search(r"(-?\d+\.?\d*)[×x·]10(-?\d+)", text).groups()
        return float(mantissa) * 10.0 ** int(exponent)
    if rule in ("tex-sci", "tex-pm"):       # "e = (4.774 ± 0.005) \times 10^{-10}": the value, or the error after the ±
        exponent = int(re.search(r"10\^\{(-?\d+)\}", text).group(1))
        pattern = r"(?:±|\\pm)(\d*\.?\d+)" if rule == "tex-pm" else r"(-?\d*\.?\d+)"
        return float(re.search(pattern, text.split("=")[-1]).group(1)) * 10.0 ** exponent
    if rule == "ints":                      # "1d. 18h. 27'. 34''." -> [1, 18, 27, 34]
        return [int(item) for item in re.findall(r"\d+", text)]
    if rule == "fraction":                  # "{5+2/3}" -> 5.6666..., "{+7/10}" -> 0.7
        whole, numerator, denominator = re.search(r"(\d*)\+(\d+)/(\d+)", text).groups()
        return int(whole or 0) + int(numerator) / int(denominator)
    if rule == "decimal-comma":
        text = text.replace(",", ".")
    else:
        text = text.replace(",", "")
    match = re.search(r"-?(\d+\.?\d*|\.\d+)", text)
    if not match:
        raise ValueError(f"no number in {printed!r}")
    return float(match.group(0))


def check_file(path):
    spec = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    failures, checked = [], 0
    sources = spec.get("sources") or [spec]
    for source in sources:
        text = extract(source["file"], source.get("extract", "text"), source.get("pages"))
        for entry in source["numbers"]:
            checked += 1
            printed = squeeze(str(entry["printed"]).replace("|", "") if entry.get("parse") == "cells" or entry.get("row") else str(entry["printed"]))
            rule = entry.get("parse", "plain")
            positions = [match.start() for match in re.finditer(re.escape(printed), text)]
            if not positions:
                failures.append(f"{path.name}:{entry['id']}: printed string not in the source: {entry['printed']!r}")
                continue
            if "near" in entry:
                anchor, window = squeeze(entry["near"]), int(entry.get("window", 4000))
                if not any(anchor in text[max(0, position - window):position] for position in positions):
                    failures.append(f"{path.name}:{entry['id']}: {entry['printed']!r} found, but not within {window} characters after {entry['near']!r}")
                    continue
            if rule in ("ints", "list", "cells"):
                read = parse(str(entry["printed"]), rule)
                if len(read) != len(entry["value"]) or any(abs(a - float(b)) > 1e-9 * max(1.0, abs(a)) for a, b in zip(read, entry["value"])):
                    failures.append(f"{path.name}:{entry['id']}: {entry['value']} is not what {entry['printed']!r} reads as")
            elif rule != "none" and abs(parse(str(entry["printed"]), rule) - float(entry["value"])) > 1e-9 * (abs(float(entry["value"])) if rule in ("sci", "tex-sci", "tex-pm") else max(1.0, abs(float(entry["value"])))):
                failures.append(f"{path.name}:{entry['id']}: value {entry['value']} is not what {entry['printed']!r} reads as")
    return checked, failures


def check_directory(directory):
    directory = Path(directory)
    total, failures = 0, []
    for path in sorted(directory.glob("*.yaml")):
        checked, failed = check_file(path)
        total += checked
        failures += failed
    for line in failures:
        print("FAIL", line)
    print(f"{directory.name}: {total - len(failures)} of {total} typed numbers found in their sources")
    return 1 if failures else 0


def load(path):
    """For build.py: {id: value} and {id: entry} of one YAML (all its sources merged)."""
    spec = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    entries = {}
    for source in spec.get("sources") or [spec]:
        for entry in source["numbers"]:
            if entry["id"] in entries:
                raise ValueError(f"{path}: duplicate id {entry['id']}")
            entries[entry["id"]] = entry
    return {key: entry["value"] for key, entry in entries.items()}, entries
